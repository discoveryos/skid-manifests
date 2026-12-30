# skid-manifests

The package index for [skid](https://github.com/discoveryos/skid) — a
system package manager for Linux. Arranged A–Z, one folder per package,
like Microsoft's winget repo.

```
manifests/
  A/alpha/
    src.skoml      where the source lives + what it needs to build
    release.skoml  prebuilt download template + the executable for PATH
    build.skoml    how to rebuild for this architecture / libc
  B/beta/
  G/gamma/
artifacts/         the packages themselves (.skdp)
```


## What is in here

17 packages, filed under their own first letter. Sources span GitHub, GitLab, Codeberg and self-hosted servers:

| Ltr | Package | Version | Source | Kind |
| --- | --- | --- | --- | --- |
| A | `alpha` | 1.0.0 | github.com | demo |
| B | `beta` | 1.2.0 | github.com | demo |
| C | `cmake` | 3.31.6 | github.com | toolchain |
| C | `curl` | 8.12.1 | github.com | library |
| F | `forgejo` | 8.0.5 | codeberg.org | application |
| G | `gamma` | 0.4.1 | codeberg.org | demo |
| G | `gcc` | 15.1.0 | github.com | toolchain |
| H | `htop` | 3.3.0 | github.com | application |
| L | `libxml2` | 2.13.6 | gitlab | library |
| M | `make` | 4.4.1 | self-hosted | toolchain |
| N | `ncurses` | 6.5 | self-hosted | library |
| O | `openssl` | 3.5.0 | github.com | library |
| P | `pcre2` | 10.45 | github.com | library |
| P | `pkg-config` | 0.29.2 | gitlab | toolchain |
| S | `sqlite` | 3.49.1 | self-hosted | library |
| W | `wayland` | 1.23.1 | gitlab | library |
| Z | `zlib` | 1.3.1 | github.com | library |

## The `.skoml` dialect

English-like, one statement per line.

**`src.skoml`** — identity, source link, runtime deps and **build
dependencies** (compilers, languages, code generators):

```text
package is beta
version is 1.2.0
the source lives at https://github.com/discoveryos/beta
license is Apache-2.0
depends on gamma ~0.4
requires gcc
requires make
```

**`release.skoml`** — the prebuilt artifact and what belongs on `PATH`:

```text
release is artifacts/beta-{version}.skdp
main executable is bin/beta
```

**`build.skoml`** — the recipe used when no prebuilt fits this machine:

```text
build with ./configure --prefix={prefix}
build with make -j{jobs}
build produces bin/beta
```

Placeholders: `{version}` `{name}` `{arch}` `{libc}` `{prefix}` `{jobs}`.

## Contributing a package

1. Create `manifests/<Letter>/<name>/`.
2. Add the three `.skoml` files (only `src.skoml` is strictly required —
   the package name is inferred from the folder if `package is …` is absent).
3. Put the artifact under `artifacts/` and reference it with a relative
   `release is …` path, or give an absolute `http://` URL.
4. `skid index build manifests/` should succeed, then open a PR.

A letter folder named `#` holds packages whose name starts with a digit or
symbol.
