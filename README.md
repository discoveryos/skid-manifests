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

47 packages — 16 gui, 14 language, 7 library, 4 toolchain, 3 demo, 3 application — each filed under its own first letter. Sources span 24 github.com, 15 gitlab, 6 self-hosted, 2 codeberg.org:

| Ltr | Package | Version | Source | Kind |
| --- | --- | --- | --- | --- |
| A | `alpha` | 1.0.0 | github.com | demo |
| B | `bash` | 5.2.37 | self-hosted | language |
| B | `beta` | 1.2.0 | github.com | demo |
| C | `cairo` | 1.18.4 | gitlab | gui |
| C | `cmake` | 3.31.6 | github.com | toolchain |
| C | `curl` | 8.12.1 | github.com | application |
| F | `fontconfig` | 2.16.0 | gitlab | gui |
| F | `forgejo` | 8.0.5 | codeberg.org | application |
| F | `freetype` | 2.13.3 | gitlab | gui |
| G | `gamma` | 0.4.1 | codeberg.org | demo |
| G | `gcc` | 15.1.0 | github.com | toolchain |
| G | `gdk-pixbuf` | 2.42.12 | gitlab | gui |
| G | `ghc` | 9.12.2 | gitlab | language |
| G | `glib` | 2.84.3 | gitlab | gui |
| G | `go` | 1.24.4 | github.com | language |
| G | `gtk4` | 4.18.4 | gitlab | gui |
| H | `harfbuzz` | 11.0.1 | github.com | gui |
| H | `htop` | 3.3.0 | github.com | application |
| L | `libpng` | 1.6.50 | github.com | library |
| L | `libxkbcommon` | 1.8.1 | github.com | gui |
| L | `libxml2` | 2.13.6 | gitlab | library |
| L | `lua` | 5.4.8 | self-hosted | language |
| M | `make` | 4.4.1 | self-hosted | toolchain |
| M | `mesa` | 25.1.4 | gitlab | gui |
| N | `ncurses` | 6.5 | self-hosted | library |
| N | `nim` | 2.2.4 | github.com | language |
| N | `node` | 24.2.0 | github.com | language |
| O | `ocaml` | 5.3.0 | github.com | language |
| O | `openjdk` | 21.0.7 | github.com | language |
| O | `openssl` | 3.5.0 | github.com | library |
| P | `pango` | 1.56.3 | gitlab | gui |
| P | `pcre2` | 10.45 | github.com | library |
| P | `perl` | 5.40.1 | github.com | language |
| P | `php` | 8.4.8 | github.com | language |
| P | `pixman` | 0.46.0 | gitlab | gui |
| P | `pkg-config` | 0.29.2 | gitlab | toolchain |
| P | `python` | 3.13.5 | github.com | language |
| Q | `qt6` | 6.9.1 | self-hosted | gui |
| R | `ruby` | 3.4.3 | github.com | language |
| R | `rust` | 1.88.0 | github.com | language |
| S | `sdl2` | 2.32.10 | github.com | gui |
| S | `sqlite` | 3.49.1 | self-hosted | library |
| W | `wayland` | 1.23.1 | gitlab | gui |
| X | `x11` | 1.8.12 | gitlab | gui |
| X | `xorgproto` | 2024.1 | gitlab | gui |
| Z | `zig` | 0.14.1 | github.com | language |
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
