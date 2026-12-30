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

131 packages — 31 runtime, 29 base, 16 dev, 14 net, 13 lang, 7 app, 7 service, 5 boot, 3 demo, 3 gui, 3 kernel — each filed under its own first letter. Sources span 100 github.com, 17 gitlab, 2 git.savannah.gnu.org, 2 sourceware.org, 2 codeberg.org, 1 salsa.debian.org, 1 git.kernel.org, 1 www.lua.org, 1 git.musl-libc.org, 1 invisible-mirror.net, 1 code.qt.io, 1 smarden.org, 1 sqlite.org:

| Ltr | Package | Version | Source | Kind |
| --- | --- | --- | --- | --- |
| A | `alpha` | 1.0.0 | github.com | demo |
| A | `autoconf` | 2.72 | github.com | dev |
| A | `automake` | 1.17 | github.com | dev |
| B | `bash` | 5.2.37 | git.savannah.gnu.org | base |
| B | `beta` | 1.2.0 | github.com | demo |
| B | `binutils` | 2.44 | github.com | dev |
| B | `bison` | 3.8.2 | github.com | dev |
| B | `btrfs-progs` | 6.14 | github.com | base |
| B | `busybox` | 1.37.0 | github.com | base |
| B | `bzip2` | 1.0.8 | sourceware.org | base |
| C | `ca-certificates` | 2026.8.16 | salsa.debian.org | net |
| C | `cairo` | 1.18.4 | gitlab | runtime |
| C | `cmake` | 3.31.6 | github.com | dev |
| C | `coreutils` | 9.7 | github.com | base |
| C | `cpio` | 2.15 | github.com | base |
| C | `curl` | 8.12.1 | github.com | app |
| D | `dbus` | 1.16.6 | github.com | service |
| D | `dhcpcd` | 10.2.0 | github.com | net |
| D | `diffutils` | 3.12 | github.com | base |
| D | `dnsmasq` | 2.91 | github.com | net |
| D | `doas` | 6.8.2 | github.com | base |
| D | `dosfstools` | 4.2 | github.com | base |
| D | `dracut` | 059 | github.com | boot |
| E | `e2fsprogs` | 1.47.3 | github.com | base |
| E | `epiphany` | 49.0 | github.com | gui |
| E | `eudev` | 3.3.2 | github.com | service |
| F | `falkon` | 26.12.0 | github.com | gui |
| F | `findutils` | 4.6.0 | github.com | base |
| F | `firefox` | 134.0 | github.com | gui |
| F | `flex` | 2.6.4 | github.com | dev |
| F | `fontconfig` | 2.16.0 | gitlab | runtime |
| F | `forgejo` | 17.0.5 | codeberg.org | app |
| F | `freetype` | 2.13.3 | gitlab | runtime |
| G | `gamma` | 0.4.1 | codeberg.org | demo |
| G | `gawk` | 5.3.2 | github.com | base |
| G | `gcc` | 15.1.0 | github.com | dev |
| G | `gdk-pixbuf` | 2.42.12 | gitlab | runtime |
| G | `ghc` | 9.12.2 | gitlab | lang |
| G | `glib` | 2.84.3 | gitlab | runtime |
| G | `glibc` | 2.41 | sourceware.org | base |
| G | `gnupg` | 2.5.25 | github.com | net |
| G | `go` | 1.24.4 | github.com | lang |
| G | `gperf` | 3.1 | github.com | dev |
| G | `grep` | 3.12 | github.com | base |
| G | `grub` | 2.12 | github.com | boot |
| G | `gtk4` | 4.18.4 | gitlab | runtime |
| G | `gzip` | 1.13 | github.com | base |
| H | `harfbuzz` | 11.0.1 | github.com | runtime |
| H | `htop` | 3.3.0 | github.com | app |
| I | `icu` | 77.1 | github.com | runtime |
| I | `iproute2` | 7.4.0 | github.com | net |
| I | `iptables` | 1.8.11 | github.com | net |
| I | `iwd` | 3.12 | github.com | net |
| L | `less` | 668 | github.com | base |
| L | `libarchive` | 3.8.1 | github.com | runtime |
| L | `libevent` | 2.1.13 | github.com | runtime |
| L | `libffi` | 3.4.8 | github.com | runtime |
| L | `libgit2` | 1.9.8 | github.com | runtime |
| L | `libjpeg-turbo` | 3.1.1 | github.com | runtime |
| L | `libpng` | 1.6.50 | github.com | runtime |
| L | `libsodium` | 1.0.20 | github.com | runtime |
| L | `libtool` | 2.5.4 | github.com | dev |
| L | `libwebp` | 1.5.0 | github.com | runtime |
| L | `libxkbcommon` | 1.13.3 | github.com | runtime |
| L | `libxml2` | 2.13.6 | gitlab | runtime |
| L | `limine` | 9.6.0 | github.com | boot |
| L | `linux` | 6.12.30 | github.com | kernel |
| L | `linux-firmware` | 2026.12.24 | git.kernel.org | kernel |
| L | `linux-headers` | 6.12.30 | github.com | kernel |
| L | `lua` | 5.4.8 | www.lua.org | lang |
| L | `lynx` | 2.9.2 | github.com | app |
| L | `lz4` | 1.10.0 | github.com | runtime |
| M | `m4` | 1.4.20 | github.com | dev |
| M | `make` | 4.4.1 | git.savannah.gnu.org | dev |
| M | `mesa` | 26.3.3 | gitlab | runtime |
| M | `meson` | 1.7.0 | github.com | dev |
| M | `minisign` | 0.11 | github.com | net |
| M | `mkinitcpio` | 39.2 | github.com | boot |
| M | `musl` | 1.2.5 | git.musl-libc.org | base |
| N | `ncurses` | 6.5 | invisible-mirror.net | runtime |
| N | `networkmanager` | 1.52.0 | github.com | net |
| N | `nftables` | 1.1.2 | github.com | net |
| N | `nim` | 2.2.4 | github.com | lang |
| N | `ninja` | 1.13.0 | github.com | dev |
| N | `node` | 24.2.0 | github.com | lang |
| O | `ocaml` | 5.3.0 | github.com | lang |
| O | `openjdk` | 21.0.7 | github.com | lang |
| O | `openrc` | 0.61 | github.com | service |
| O | `openssh` | 10.7 | github.com | net |
| O | `openssl` | 3.5.0 | github.com | runtime |
| P | `pam` | 1.7.0 | github.com | net |
| P | `pango` | 1.56.3 | gitlab | runtime |
| P | `parted` | 3.2 | github.com | base |
| P | `patch` | 2.7.6 | github.com | dev |
| P | `patchelf` | 0.18.0 | github.com | dev |
| P | `pcre2` | 10.45 | github.com | runtime |
| P | `perl` | 5.40.1 | github.com | lang |
| P | `php` | 8.4.8 | github.com | lang |
| P | `pixman` | 0.46.0 | gitlab | runtime |
| P | `pkg-config` | 0.29.2 | gitlab | dev |
| P | `procps-ng` | 4.0.8 | gitlab | base |
| P | `psmisc` | 23.7 | gitlab | base |
| P | `python` | 3.13.5 | github.com | lang |
| Q | `qt6` | 6.9.1 | code.qt.io | app |
| R | `readline` | 8.2 | github.com | runtime |
| R | `ruby` | 4.0.10 | github.com | lang |
| R | `runit` | 2.5.2 | smarden.org | service |
| R | `rust` | 1.88.0 | github.com | lang |
| S | `s6` | 2.15.1 | github.com | service |
| S | `sdl2` | 2.32.10 | github.com | runtime |
| S | `sed` | 4.9 | github.com | base |
| S | `shadow` | 4.17.4 | github.com | base |
| S | `sqlite` | 3.49.1 | sqlite.org | app |
| S | `sudo` | 1.9.16 | github.com | base |
| S | `systemd` | 257 | github.com | service |
| S | `systemd-boot` | 257 | github.com | boot |
| T | `tar` | 1.35 | github.com | base |
| U | `udev` | 257 | github.com | service |
| U | `unbound` | 1.23.1 | github.com | net |
| U | `unzip` | 6.0 | github.com | base |
| U | `util-linux` | 2.41 | github.com | base |
| W | `w3m` | 0.5.3 | github.com | app |
| W | `wayland` | 1.23.1 | gitlab | runtime |
| W | `wpa-supplicant` | 2.11 | github.com | net |
| X | `x11` | 1.8.12 | gitlab | runtime |
| X | `xfsprogs` | 7.3.0 | github.com | base |
| X | `xorgproto` | 2026.1 | gitlab | runtime |
| X | `xz` | 5.6.4 | github.com | base |
| Z | `zig` | 0.14.1 | github.com | lang |
| Z | `zlib` | 1.3.1 | github.com | runtime |
| Z | `zstd` | 1.5.7 | github.com | base |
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
