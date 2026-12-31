# skid-manifests

The package index for [skid](https://github.com/discoveryos/skid) — a
system package manager for Linux. Arranged A–Z, one folder per package,
like Microsoft's winget repo.

```
manifests/
  A/alpha/
    src.skoml      where the source lives + what it needs to build
    release.skoml  prebuilt download template + checksum + PATH entry
    build.skoml    how to rebuild for this architecture / libc
  B/beta/
  G/gamma/
artifacts/         the packages themselves (.skdp)
scripts/check.py   the checks CI runs — run it before you push
```

New here? Start at [CONTRIBUTING.md](CONTRIBUTING.md): one annotated
manifest, the exact folder path, and a three-step fork → copy → PR guide.


## What is in here

187 packages — 53 runtime, 29 base, 22 dev, 17 app, 14 net, 13 lang, 9 service, 8 group, 5 media, 5 boot, 3 font, 3 demo, 3 gui, 3 kernel — each filed under its own first letter. Sources span 117 github.com, 23 gitlab.freedesktop.org, 17 gitlab, 5 codeberg.org, 2 git.savannah.gnu.org, 2 sourceware.org, 1 gitlab.gnome.org, 1 salsa.debian.org, 1 ffmpeg.org, 1 git.kernel.org, 1 www.lua.org, 1 bitmath.org, 1 git.musl-libc.org, 1 www.nasm.us, 1 invisible-mirror.net, 1 code.qt.io, 1 smarden.org, 1 sqlite.org, 1 www.tortall.net:

| Ltr | Package | Version | Source | Kind |
| --- | --- | --- | --- | --- |
| A | `adwaita-icon-theme` | 51.0 | gitlab.gnome.org | font |
| A | `alacritty` | 0.17.0 | github.com | app |
| A | `alpha` | 1.0.0 | github.com | demo |
| A | `alsa-lib` | 1.2.16.1 | github.com | media |
| A | `autoconf` | 2.72 | github.com | dev |
| A | `automake` | 1.17 | github.com | dev |
| B | `base-devel` | 1.0.0 |  | group |
| B | `base-system` | 1.0.0 |  | group |
| B | `bash` | 5.2.37 | git.savannah.gnu.org | base |
| B | `beta` | 1.2.0 | github.com | demo |
| B | `binutils` | 2.44 | github.com | dev |
| B | `bison` | 3.8.2 | github.com | dev |
| B | `btrfs-progs` | 6.14 | github.com | base |
| B | `busybox` | 1.37.0 | github.com | base |
| B | `bzip2` | 1.0.8 | sourceware.org | base |
| C | `ca-certificates` | 2026.8.16 | salsa.debian.org | net |
| C | `cairo` | 1.18.4 | gitlab | runtime |
| C | `clang` | 23.1.8 | github.com | dev |
| C | `cmake` | 3.31.6 | github.com | dev |
| C | `coreutils` | 9.7 | github.com | base |
| C | `cpio` | 2.15 | github.com | base |
| C | `curl` | 8.12.1 | github.com | app |
| D | `dbus` | 1.16.6 | github.com | service |
| D | `dejavu-fonts` | 2.37 | github.com | font |
| D | `desktop` | 1.0.0 |  | group |
| D | `dev-tools` | 1.0.0 |  | group |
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
| F | `fcft` | 3.4.1 | codeberg.org | runtime |
| F | `fd` | 10.5.2 | github.com | dev |
| F | `ffmpeg` | 9.1 | ffmpeg.org | media |
| F | `findutils` | 4.6.0 | github.com | base |
| F | `firefox` | 134.0 | github.com | gui |
| F | `flex` | 2.6.4 | github.com | dev |
| F | `fontconfig` | 2.16.0 | gitlab | runtime |
| F | `fonts` | 1.0.0 |  | group |
| F | `foot` | 1.29.0 | codeberg.org | app |
| F | `forgejo` | 17.0.5 | codeberg.org | app |
| F | `freetype` | 2.13.3 | gitlab | runtime |
| G | `gamma` | 0.4.1 | codeberg.org | demo |
| G | `gawk` | 5.3.2 | github.com | base |
| G | `gcc` | 15.1.0 | github.com | dev |
| G | `gdk-pixbuf` | 2.42.12 | gitlab | runtime |
| G | `ghc` | 9.12.2 | gitlab | lang |
| G | `git` | 2.98.0 | github.com | app |
| G | `glib` | 2.84.3 | gitlab | runtime |
| G | `glibc` | 2.41 | sourceware.org | base |
| G | `gnupg` | 2.5.25 | github.com | net |
| G | `go` | 1.24.4 | github.com | lang |
| G | `gperf` | 3.1 | github.com | dev |
| G | `grep` | 3.12 | github.com | base |
| G | `grub` | 2.12 | github.com | boot |
| G | `gstreamer` | 1.29.2 | gitlab.freedesktop.org | media |
| G | `gtk4` | 4.18.4 | gitlab | runtime |
| G | `gzip` | 1.13 | github.com | base |
| H | `harfbuzz` | 11.0.1 | github.com | runtime |
| H | `htop` | 3.3.0 | github.com | app |
| I | `i3` | 4.25.1 | github.com | app |
| I | `icu` | 77.1 | github.com | runtime |
| I | `iproute2` | 7.4.0 | github.com | net |
| I | `iptables` | 1.8.11 | github.com | net |
| I | `iwd` | 3.12 | github.com | net |
| J | `json-c` | 0.19 | github.com | runtime |
| K | `kitty` | 0.51.1 | github.com | app |
| L | `labwc` | 0.20.4 | github.com | app |
| L | `less` | 668 | github.com | base |
| L | `libarchive` | 3.8.1 | github.com | runtime |
| L | `libdrm` | 2.4.134 | gitlab.freedesktop.org | runtime |
| L | `libevdev` | 1.14.0 | gitlab.freedesktop.org | runtime |
| L | `libevent` | 2.1.13 | github.com | runtime |
| L | `libffi` | 3.4.8 | github.com | runtime |
| L | `libgit2` | 1.9.8 | github.com | runtime |
| L | `libinput` | 1.33.1 | gitlab.freedesktop.org | runtime |
| L | `libjpeg-turbo` | 3.1.1 | github.com | runtime |
| L | `libpng` | 1.6.50 | github.com | runtime |
| L | `libsodium` | 1.0.20 | github.com | runtime |
| L | `libtool` | 2.5.4 | github.com | dev |
| L | `libwebp` | 1.5.0 | github.com | runtime |
| L | `libxau` | 1.0.12 | gitlab.freedesktop.org | runtime |
| L | `libxcb` | 1.13.1 | gitlab.freedesktop.org | runtime |
| L | `libxcvt` | 0.1.3 | gitlab.freedesktop.org | runtime |
| L | `libxdmcp` | 1.1.5 | gitlab.freedesktop.org | runtime |
| L | `libxkbcommon` | 1.13.3 | github.com | runtime |
| L | `libxkbfile` | 1.2.0 | gitlab.freedesktop.org | runtime |
| L | `libxml2` | 2.13.6 | gitlab | runtime |
| L | `libxshmfence` | 1.3.3 | gitlab.freedesktop.org | runtime |
| L | `libxtrans` | 1.6.0 | gitlab.freedesktop.org | runtime |
| L | `limine` | 9.6.0 | github.com | boot |
| L | `linux` | 6.12.30 | github.com | kernel |
| L | `linux-firmware` | 2026.12.24 | git.kernel.org | kernel |
| L | `linux-headers` | 6.12.30 | github.com | kernel |
| L | `llvm` | 23.1.8 | github.com | dev |
| L | `lua` | 5.4.8 | www.lua.org | lang |
| L | `lynx` | 2.9.2 | github.com | app |
| L | `lz4` | 1.10.0 | github.com | runtime |
| M | `m4` | 1.4.20 | github.com | dev |
| M | `make` | 4.4.1 | git.savannah.gnu.org | dev |
| M | `media-stack` | 1.0.0 |  | group |
| M | `mesa` | 26.3.3 | gitlab | runtime |
| M | `meson` | 1.7.0 | github.com | dev |
| M | `minisign` | 0.11 | github.com | net |
| M | `mkinitcpio` | 39.2 | github.com | boot |
| M | `mtdev` | 1.1.7 | bitmath.org | runtime |
| M | `musl` | 1.2.5 | git.musl-libc.org | base |
| N | `nasm` | 3.02 | www.nasm.us | dev |
| N | `ncurses` | 6.5 | invisible-mirror.net | runtime |
| N | `neovim` | 0.13.0 | github.com | app |
| N | `networkmanager` | 1.52.0 | github.com | net |
| N | `nftables` | 1.1.2 | github.com | net |
| N | `nim` | 2.2.4 | github.com | lang |
| N | `ninja` | 1.13.0 | github.com | dev |
| N | `node` | 24.2.0 | github.com | lang |
| N | `noto-fonts` | 20201206 | github.com | font |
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
| P | `pipewire` | 1.6.12 | gitlab.freedesktop.org | media |
| P | `pixman` | 0.46.0 | gitlab | runtime |
| P | `pkg-config` | 0.29.2 | gitlab | dev |
| P | `procps-ng` | 4.0.8 | gitlab | base |
| P | `psmisc` | 23.7 | gitlab | base |
| P | `pulseaudio` | 17.0 | gitlab.freedesktop.org | media |
| P | `python` | 3.13.5 | github.com | lang |
| Q | `qt6` | 6.9.1 | code.qt.io | app |
| R | `readline` | 8.2 | github.com | runtime |
| R | `ripgrep` | 16.0.0 | github.com | dev |
| R | `ruby` | 4.0.10 | github.com | lang |
| R | `runit` | 2.5.2 | smarden.org | service |
| R | `rust` | 1.88.0 | github.com | lang |
| S | `s6` | 2.15.1 | github.com | service |
| S | `sdl2` | 2.32.10 | github.com | runtime |
| S | `seatd` | 0.9.3 | github.com | service |
| S | `sed` | 4.9 | github.com | base |
| S | `shadow` | 4.17.4 | github.com | base |
| S | `sqlite` | 3.49.1 | sqlite.org | app |
| S | `sudo` | 1.9.16 | github.com | base |
| S | `sway` | 1.12 | github.com | app |
| S | `systemd` | 257 | github.com | service |
| S | `systemd-boot` | 257 | github.com | boot |
| T | `tar` | 1.35 | github.com | base |
| T | `tllist` | 1.1.0 | codeberg.org | runtime |
| T | `tmux` | 3.8 | github.com | app |
| U | `udev` | 257 | github.com | service |
| U | `unbound` | 1.23.1 | github.com | net |
| U | `unzip` | 6.0 | github.com | base |
| U | `util-linux` | 2.41 | github.com | base |
| W | `w3m` | 0.5.3 | github.com | app |
| W | `wayland` | 1.23.1 | gitlab | runtime |
| W | `wayland-desktop` | 1.0.0 |  | group |
| W | `wayland-protocols` | 1.50 | gitlab.freedesktop.org | runtime |
| W | `weston` | 16.0.93 | gitlab.freedesktop.org | app |
| W | `wlroots` | 0.20.3 | gitlab.freedesktop.org | runtime |
| W | `wpa-supplicant` | 2.11 | github.com | net |
| X | `x11` | 1.8.12 | gitlab | runtime |
| X | `x11-desktop` | 1.0.0 |  | group |
| X | `xcb-proto` | 1.17.0 | gitlab.freedesktop.org | runtime |
| X | `xcb-util` | 0.4.1 | gitlab.freedesktop.org | runtime |
| X | `xcb-util-image` | 0.4.0 | gitlab.freedesktop.org | runtime |
| X | `xcb-util-keysyms` | 0.4.1 | gitlab.freedesktop.org | runtime |
| X | `xcb-util-wm` | 0.4.2 | gitlab.freedesktop.org | runtime |
| X | `xcb-util-xrm` | 1.3 | gitlab.freedesktop.org | runtime |
| X | `xfsprogs` | 7.3.0 | github.com | base |
| X | `xorg-server` | 26.1.0 | gitlab.freedesktop.org | service |
| X | `xorgproto` | 2026.1 | gitlab | runtime |
| X | `xz` | 5.6.4 | github.com | base |
| Y | `yasm` | 1.3.0 | www.tortall.net | dev |
| Z | `zig` | 0.14.1 | github.com | lang |
| Z | `zlib` | 1.3.1 | github.com | runtime |
| Z | `zstd` | 1.5.7 | github.com | base |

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

**`release.skoml`** — the prebuilt artifact, its checksum, and what
belongs on `PATH`:

```text
release is https://example.com/beta-{version}.tar.gz
sha256 is 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef
main executable is bin/beta
```

`sha256 is` is optional but wanted: CI downloads the archive and checks
it, and `skid` refuses an archive that does not match.

**`build.skoml`** — the recipe used when no prebuilt fits this machine:

```text
build with ./configure --prefix={prefix}
build with make -j{jobs}
build produces bin/beta
```

Placeholders: `{version}` `{name}` `{arch}` `{libc}` `{prefix}` `{jobs}`.

## Contributing a package

**If you maintain a CLI or TUI tool, this is an invitation.** skid is a
system package manager, and an index is only as good as the people who
ship their own tools into it. A manifest is three short text files — no
code, no build system to learn, and CI tells you what is wrong before a
reviewer has to.

Three steps:

1. **Fork** this repository and clone your fork.
2. **Copy** a neighbouring package into `manifests/<letter>/<name>/` and
   edit it. `<letter>` is the lower-case first letter of the package name
   (`ripgrep` → `manifests/r/ripgrep/`), or `#` when it starts with a
   digit or symbol.
3. **Open a pull request.** The checks below run automatically.

Only `src.skoml` is strictly required — the package name is inferred
from the folder when `package is …` is absent — but a package with no
`release is` and no `build with` installs nothing, so ship all three.

### What CI checks

| Check | What it means |
| --- | --- |
| **Syntax** | `skid update-index` parses every `.skoml`; a typo fails the build with file and line. |
| **Checksum** | Every `sha256 is` line is checked against the real archive; a newly added package must declare one. |
| **Reachability** | The `release is` URL of every package you touched must answer. |

Run the same checks locally before pushing:

```sh
SKID=/path/to/skid/target/debug/skid python3 scripts/check.py all
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for an annotated minimal manifest
and the full statement reference.

### Requesting a package

Don't want to write a manifest? Open a
[Package Request](../../issues/new?template=package_request.yml) with the
project's name and the link to its release tarball — that is all a
maintainer needs to fill the rest in. Requests are labelled
`good first issue` and `help wanted`.

A letter folder named `#` holds packages whose name starts with a digit or
symbol.
