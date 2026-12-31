#!/usr/bin/env python3
"""The checks CI runs, runnable locally before you open a PR.

    python3 scripts/check.py syntax      # needs skid on PATH (or $SKID)
    python3 scripts/check.py hashes      # verify every `sha256 is` line
    python3 scripts/check.py urls        # every release URL must resolve
    python3 scripts/check.py urls --changed   # …only the packages you touched
    python3 scripts/check.py new-need-hash    # new packages must ship a hash

`urls` and `hashes` only ever fetch the first byte of an archive unless a
checksum has to be verified, so the run stays cheap.
"""

import concurrent.futures
import hashlib
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFESTS = ROOT / "manifests"
UA = "skid-manifests-ci/1.0"


def packages():
    """Every package directory that holds a `src.skoml`."""
    for src in sorted(MANIFESTS.rglob("src.skoml")):
        yield src.parent


def field(pkg, key):
    """The first `key is value` across src/release, placeholders expanded."""
    for name in ("src.skoml", "release.skoml"):
        f = pkg / name
        if not f.is_file():
            continue
        m = re.search(rf"^{re.escape(key)} is (.+)$", f.read_text(), re.M)
        if m:
            return m.group(1).strip()
    return None


def release_url(pkg):
    url = field(pkg, "release")
    if not url:
        return None
    for k, v in (
        ("{version}", field(pkg, "version") or "0"),
        ("{name}", pkg.name),
        ("{arch}", "x86_64"),
        ("{libc}", "glibc"),
        ("{prefix}", "/opt/skid"),
        ("{jobs}", "1"),
    ):
        url = url.replace(k, v)
    # Relative artifacts ship inside this repository.
    if "://" not in url:
        return None
    return url


def sha256_of(pkg):
    v = field(pkg, "sha256")
    if v is None:
        return None
    v = v.lower()
    if len(v) != 64 or not re.fullmatch(r"[0-9a-f]{64}", v):
        sys.exit(f"{pkg.name}: `sha256 is {v}` is not 64 hex digits")
    return v


def _once(url, timeout):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status
    except urllib.error.HTTPError as e:
        # A few hosts refuse HEAD; a1-byte GET is the honest fallback.
        if e.code in (403, 405, 501):
            req = urllib.request.Request(
                url, headers={"User-Agent": UA, "Range": "bytes=0-0"}
            )
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    return r.status
            except urllib.error.HTTPError as e2:
                return e2.code
            except Exception:
                return 0
        return e.code
    except Exception:
        return 0


def head(url, timeout=30, tries=3):
    """HTTP status for `url`, asking for one byte rather than the file.

    Retried: mirrors and hosting CDNs drop connections often enough that a
    single attempt would turn a flaky network into a red build.
    """
    import time

    status = 0
    for attempt in range(tries):
        status = _once(url, timeout)
        if status in (200, 206, 302):
            return status
        time.sleep(2 * (attempt + 1))
    return status


def cmd_syntax():
    skid = __import__("os").environ.get("SKID")
    if not skid:
        for cand in ("skid", str(ROOT.parent / "skid/target/debug/skid")):
            if subprocess.run(["sh", "-c", f"command -v {cand}"],
                              capture_output=True).returncode == 0:
                skid = cand
                break
    if not skid:
        sys.exit(
            "skid not found. Build it first:\n"
            "  git clone https://github.com/discoveryos/skid && cd skid && cargo build\n"
            "  SKID=$PWD/target/debug/skid python3 scripts/check.py syntax"
        )
    r = subprocess.run([skid, "update-index", "--manifests", str(ROOT)],
                       capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    if r.returncode != 0:
        sys.stderr.write(r.stderr)
        sys.exit(r.returncode or 1)
    print("syntax: every manifest parses")


def cmd_hashes():
    """Verify each declared checksum against the real archive."""
    jobs = [(p, release_url(p), sha256_of(p)) for p in packages()]
    jobs = [(p, u, s) for p, u, s in jobs if u and s]
    if not jobs:
        print("hashes: no manifest declares `sha256 is` yet")
        return
    bad, checked = [], 0

    def check(job):
        pkg, url, want = job
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                got = hashlib.sha256(r.read()).hexdigest()
            return pkg, url, None if got == want else f"{got} != {want}"
        except Exception as e:
            return pkg, url, str(e)

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for pkg, url, err in ex.map(check, jobs):
            checked += 1
            if err:
                bad.append(f"{pkg.name}: {err} ({url})")
    for b in bad:
        print(f"FAIL {b}")
    if bad:
        sys.exit(f"hashes: {len(bad)} of {checked} checksums wrong")
    print(f"hashes: {checked} verified")


def cmd_urls(which="all"):
    targets = changed_packages() if which == "changed" else list(packages())
    urls = [(p, release_url(p)) for p in targets]
    urls = [(p, u) for p, u in urls if u]  # groups and local artifacts have none
    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for (pkg, url), status in zip(urls, ex.map(lambda t: head(t[1]), urls)):
            if status not in (200, 206, 302):
                bad.append(f"{pkg.name}: HTTP {status} ({url})")
    for b in bad:
        print(f"FAIL {b}")
    if bad:
        sys.exit(f"urls: {len(bad)} of {len(urls)} unreachable")
    print(f"urls: {len(urls)} reachable")


def baseline_files():
    """`manifests/…/src.skoml` as of the branch point, best effort.

    Falls back through origin/main, HEAD~1 and finally an empty set, so the
    script still does something useful in a fresh clone with no remote.
    """
    for ref in ("origin/main", "HEAD~1"):
        r = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref,
                            "--", "manifests"],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return {l for l in r.stdout.splitlines() if l.endswith("src.skoml")}
    return set()


def working_files():
    return {str(p.relative_to(ROOT)) for p in MANIFESTS.rglob("src.skoml")}


def changed_packages():
    """Package directories this branch adds or touches."""
    before, now = baseline_files(), working_files()
    touched = now ^ before
    # …plus anything written since the last commit but not yet staged.
    r = subprocess.run(["git", "diff", "--name-only", "HEAD"],
                       cwd=ROOT, capture_output=True, text=True)
    touched |= {l for l in r.stdout.splitlines() if l.endswith("src.skoml")}
    r = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"],
                       cwd=ROOT, capture_output=True, text=True)
    touched |= {l for l in r.stdout.splitlines() if l.endswith("src.skoml")}

    seen = []
    for line in sorted(touched):
        parts = pathlib.Path(line).parts
        if len(parts) >= 4 and parts[0] == "manifests":
            d = MANIFESTS / parts[1] / parts[2]
            if d not in seen and (d / "src.skoml").is_file():
                seen.append(d)
    return seen


def new_packages():
    """Package directories that do not exist on the branch point."""
    before = baseline_files()
    out = []
    for rel in sorted(working_files() - before):
        parts = pathlib.Path(rel).parts
        d = MANIFESTS / parts[1] / parts[2]
        if d not in out:
            out.append(d)
    return out


def cmd_new_need_hash():
    """A package opened in this PR has to declare its checksum."""
    added = new_packages()
    missing = [p.name for p in added if sha256_of(p) is None]
    if missing:
        sys.exit(
            "new packages must declare a checksum:\n"
            + "\n".join(f"  {m}: add `sha256 is <64 hex>` to release.skoml"
                        for m in missing)
        )
    print(f"new-need-hash: {len(added)} new package(s), all hashed")


def main():
    args = sys.argv[1:] or ["urls"]
    cmd, rest = args[0], args[1:]
    if cmd == "syntax":
        cmd_syntax()
    elif cmd == "hashes":
        cmd_hashes()
    elif cmd == "urls":
        cmd_urls("changed" if "--changed" in rest else "all")
    elif cmd == "new-need-hash":
        cmd_new_need_hash()
    elif cmd == "all":
        cmd_syntax()
        cmd_urls("changed")
        cmd_hashes()
        cmd_new_need_hash()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
