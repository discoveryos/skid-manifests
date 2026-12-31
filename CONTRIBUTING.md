# Contributing a package

Thank you for adding something to skid's index. This guide is the whole
of what you need: a manifest is three short text files, and the checks
below tell you what is wrong before a human has to.

If you maintain a CLI or TUI tool yourself — **you are exactly who this
repository is for**. Submitting your own tool takes about five minutes.

## The three steps

1. **Fork** this repository, then clone your fork:

   ```sh
   git clone https://github.com/<you>/skid-manifests.git
   cd skid-manifests
   ```

2. **Copy** a neighbouring package and edit it (ripgrep is a good model
   for a single-binary tool):

   ```sh
   cp -r manifests/r/ripgrep manifests/r/<your-package>
   ```

   The path matters: `manifests/<letter>/<name>/`, where `<letter>` is
   the **lower-case first letter** of the package name. `ripgrep` lives
   in `manifests/r/ripgrep/`, `fd` in `manifests/f/fd/`. Names starting
   with a digit or a symbol go in `manifests/#/`.

3. **Check, then open a pull request**:

   ```sh
   SKID=/path/to/skid/target/debug/skid python3 scripts/check.py all
   git add manifests/<letter>/<name>
   git commit -m "<name>: <version>"
   git push origin <your-branch>
   ```

   CI repeats those checks on the pull request.

## A minimal package

Three files. Every line is English-like: `statement is value`.

### `src.skoml` — what it is and where it comes from

```text
package is ripgrep          # the exact folder name
version is 16.0.0           # the upstream release, no leading v
the source lives at https://github.com/BurntSushi/ripgrep
license is MIT
requires cargo              # build tools: cargo, gcc, make, meson, …
requires make
```

- `package is` may be omitted; the folder name is used.
- `version is` is required. It is what `{version}` expands to, and what
  the solver compares against — `1.12` and `20201206` are both fine.
- `the source lives at` is the **repository**, used for humans and for
  finding the next release. The download goes in `release.skoml`.
- `requires` names programs the recipe invokes: `gcc`, `make`, `cmake`,
  `ninja`, `meson`, `cargo`, `pkg-config`, `python3`, `nasm`. If the
  build runs it, declare it — a missing `requires` is the most common
  reason an install fails on someone else's machine.

### `release.skoml` — the download

```text
release is https://github.com/BurntSushi/ripgrep/archive/refs/tags/16.0.0.tar.gz
sha256 is 9f2e4c1b…64 hex digits…
main executable is bin/rg
```

- `release is` accepts `.tar`, `.tar.gz`, `.tar.bz2`, `.tar.xz` and
  `.skdp`. **`.zip` is not supported** — link a tarball instead.
- Placeholders: `{version}` `{name}` `{arch}` `{libc}` `{prefix}` `{jobs}`.
  Prefer `{version}` over hard-coding the number, so bumping the version
  is a one-line change.
- `sha256 is` is 64 hex digits. **CI requires it for new packages**: it
  downloads the archive and compares, and `skid` refuses an archive that
  does not match. Get it with:

  ```sh
  curl -fsSL <release-url> | sha256sum
  ```

- `main executable is` is the path to the binary inside the package, and
  is what lands on `PATH`. Omit it for a library or a font package.
- An **empty `release is`** marks a metapackage — a group such as
  `base-system` that exists only to pull in its `depends on` list.

### `build.skoml` — how to rebuild it here

```text
build with ./configure --prefix={prefix}
build with make -j{jobs}
build with make install
```

One command per line, run in order from the top of the extracted source.
Common shapes:

| Build system | Recipe |
| --- | --- |
| autotools | `./configure --prefix={prefix}` → `make -j{jobs}` → `make install` |
| meson | `meson setup build --prefix={prefix}` → `ninja -C build` → `ninja -C build install` |
| cmake | `cmake -S . -B build -DCMAKE_INSTALL_PREFIX={prefix}` → `cmake --build build -j{jobs}` → `cmake --install build` |
| cargo | `cargo install --root {prefix} --path . --locked` |

Anything installed under `bin/` or `sbin/` is linked onto `PATH`
automatically; `build produces` is only needed for a binary the recipe
leaves somewhere else.

## The `.skoml` statements

| Statement | Meaning |
| --- | --- |
| `package is <name>` | Package name; defaults to the folder name. |
| `version is <ver>` | Upstream release version. Required. |
| `the source lives at <url>` | Repository URL. |
| `license is <SPDX>` | SPDX identifier. |
| `release is <url-or-path>` | Where to download the archive. |
| `sha256 is <64 hex>` | Checksum of that archive. |
| `main executable is <path>` | Binary to put on `PATH`. |
| `depends on <name> [req]` | Runtime dependency, with an optional requirement (`^1.2`, `~0.4`). |
| `requires <tool>` | Build-time tool: `gcc`, `make`, `meson`, `cargo`, … |
| `build with <command>` | One recipe step; repeat for each. |
| `build produces <path>` | Where a non-`bin/` binary ends up. |

Anything else is a parse error, and CI will show you the file and line.

## Before you open the PR

- [ ] Folder is `manifests/<letter>/<name>/` with the lower-case letter.
- [ ] `version is` matches the release you are downloading.
- [ ] `sha256 is` is present and verified (`scripts/check.py hashes`).
- [ ] `release is` points at a `.tar.gz` / `.tar.xz` / `.tar.bz2` / `.tar`
      (not `.zip`) and answers with HTTP 200.
- [ ] Every program the recipe runs appears in `requires`.
- [ ] `python3 scripts/check.py all` is green.

## Requesting instead of writing

If you would rather not write a manifest, open a
[Package Request](../../issues/new?template=package_request.yml). Two
fields — the project's name and the link to its release tarball — are
enough; someone else fills in the rest. Those issues are labelled
`good first issue` and `help wanted`.

## Updating an existing package

Bump `version is`, point `release is` at the new archive, re-run
`curl -fsSL <url> | sha256sum`, and update `sha256 is`. If the recipe
changed upstream, adjust `build.skoml` in the same pull request.
