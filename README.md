# 34-key Miryoku for Cornix and Sweep (ZMK)

ZMK firmware that puts a shared **34-key** [Miryoku](https://github.com/manna-harbour/miryoku)
layout on the Cornix (`jzf/cornix_*` boards from
[hitsmaxft/zmk-keyboard-cornix](https://github.com/hitsmaxft/zmk-keyboard-cornix))
and on a 34-key Ferris Sweep (ZMK's `cradio` shield).

![ZMK 34-key Miryoku cheat sheet for the Cornix](images/cornix-zmk-cheatsheet.png)

*Visual cheat sheet generated from [`config/includes/miryoku_keys.h`](config/includes/miryoku_keys.h)
and the Cornix mapping: `python3 scripts/render_cheatsheet.py`.*

## Quick start

### The four active thumbs (center pair on each hand)

| Key | Tap | Hold |
|---|---|---|
| Left center thumb 1 | **Esc** | **MEDIA** |
| Left center thumb 2 | **Space** | **NAV** |
| Right center thumb 1 | **Enter** | **SYM** |
| Right center thumb 2 | **Backspace** | **NUM** |

The two outermost thumb keys are disabled (`&none`). There are **no thumb chords**.

### NAV layer shortcuts

Hold **Space** (`NAV`) and press:

| While holding NAV | Result |
|---|---|
| **I** (right top row) | **Tab** |
| left top-inner key (the `T` spot) | hold for **MOUSE** |
| right home-row pinkie (the `'` spot) | tap **Delete**, hold **FUN** |

`Tab` is intentionally only on `NAV + I` (not `Ctrl+I`, which is a Vim jump).

### Other relocated keys

| Layer | Position | Function |
|---|---|---|
| BASE | top-left outer key | `⌘⇧4` screenshot |
| BASE | outer-left palm | `⌥Z` |
| BASE | `Z` / `/` hold | **BUTTON** layer |
| NAV + MOUSE | left inner-index home/bottom | `⌘[` back / `⌘]` forward |
| MOUSE | right home-row pinkie | middle-click (`M3`) |
| MEDIA | right top-inner key | Mute |
| NUM | left bottom-pinkie key (the `Z` spot) | Minus |
| SYM | left bottom-pinkie key (the `Z` spot) | Underscore |
| NUM / SYM | Y key (top row, innermost right) | `` ` `` / `~` |
| FUN | outer-left column | Bluetooth profiles `BT0` / `BT1` / `BT2` |

Base-layer combos for Neovim: **J+K = `[`** and **K+L = `]`**.

## Files

| Path | Purpose |
|---|---|
| `config/includes/miryoku_keys.h` | The 10 Miryoku layer definitions (direct source of truth) |
| `config/includes/miryoku.keymap` | Shared keymap node: layers, timeless home-row mods, mouse tuning, combos |
| `config/cornix.keymap` | Cornix wrapper: adds encoders and `miryoku_cornix.h` |
| `config/cradio.keymap` | Ferris Sweep/Cradio wrapper: uses `miryoku_sweep.h` |
| `config/includes/miryoku_cornix.h` | Maps the shared 34 keys onto Cornix 50-key geometry |
| `config/includes/miryoku_sweep.h` | Maps the shared 34 keys onto Sweep/Cradio geometry |
| `config/cornix.conf`, `config/cradio.conf` | ZMK pointing + Studio configuration |
| `config/west.yml` | ZMK, Cornix board module and `zmk-rgbled-widget` dependencies |
| `build.yaml` | Artifacts: Cornix left/right/dongle/reset + Sweep left/right |
| `scripts/build-local.sh` | Local west build of all artifacts |
| `scripts/flash-uf2-raw.sh` | Raw UF2 writer for macOS read-only bootloader mounts |
| `scripts/render_cheatsheet.py` | Draws `images/cornix-zmk-cheatsheet.png` from the current keymap |
| `scripts/render_board.py` | Draws the unlabeled Cornix board outline (`images/cornix-board.png`) |
| `scripts/cornix_layout50.json` | Vendored key geometry (Apache-2.0, from the Cornix board module) |
| `images/` | Cheat sheet, board geometry and keyboard photo |
| `firmware/` | Prebuilt UF2s, checksums and provenance (`firmware/README.md`) |
| `FLASHING.md` | Step-by-step USB flashing guide |

## Layout notes

### Shared 34-key core

Both boards use **3×5 columns per hand + 2 thumb keys per side**:

```
left:  Esc / MEDIA    Space / NAV      right:  Enter / SYM    Backspace / NUM
```

- Cornix: the two **center** thumb keys on each hand are active (positions 42–45);
  the two outer thumb keys (positions 41 and 46) are `&none`.
- Sweep/Cradio: its two thumb keys per hand map to the same four functions.
- `EXTRA` is `BASE` with the thumb layer-taps cleared; `TAP` is the flat tappable
  map used by the keymap timings.
- No same-hand thumb chords are used anywhere.

### Cornix hardware mapping

3×6 main columns per hand, plus palms and inner keys. Miryoku uses 5 columns per
hand, so the **outermost** column (col 0 on both halves) is left empty — the same
settled preference on both boards. The two encoder push buttons sit on the
center inner keys and stay `Mute` / `M3` on every layer.

Cornix-only extras (encoders, palm keys, LED indicators, outer-column Bluetooth
keys) are outside the shared 34-key core and therefore do not exist on the Sweep.

### Browser back / forward

On **NAV** and **MOUSE**, the free left inner-index cells are `Cmd+[` = back and
`Cmd+]` = forward. With NAV active (hold Space), use the left inner-index finger;
for MOUSE, hold NAV then hold the left top-inner key first.

## Mouse keys

Miryoku's MOUSE layer uses ZMK pointing behaviors, enabled by
`CONFIG_ZMK_POINTING=y` in `config/cornix.conf` and `config/cradio.conf`.

Speed and ramp are configured in `config/includes/miryoku.keymap`:

| Setting | Shipped |
|---|---|
| `ZMK_POINTING_DEFAULT_MOVE_VAL` | **2400 px/s** (4× ZMK's 600 default) |
| `ZMK_POINTING_DEFAULT_SCRL_VAL` | **40** detents/s (upstream 10 was one notch/100 ms) |
| `&mmv time-to-max-speed-ms` | **200 ms**, `acceleration-exponent = 1` |
| `&mmv trigger-period-ms` | **8 ms** |
| `&msc acceleration-exponent` | **0** (constant; no ramp so short taps scroll) |
| `&msc delay-ms` | **0** |

`MOUSE` is entered by holding **Space/NAV** then holding the left top-inner key
(`&mo 5` on the NAV layer). Mouse buttons: left/right/middle on the center and
right keys as shown in the cheat sheet (`L`, `R`, `M`).

## Home-row mods: timeless configuration

The ZMK keymap uses urob's timeless home-row mods (`hml` / `hmr` in
`config/includes/miryoku.keymap`):

| Property | Value | Effect |
|---|---|---|
| `flavor` | `balanced` | hold fires when another key is pressed and released while mod held |
| `tapping-term-ms` | 280 | lone mod press or same-hand mod+alpha chord |
| `quick-tap-ms` | 175 | repeated taps stay taps |
| `require-prior-idle-ms` | 150 | mod right after typing resolves as tap instantly |
| `hold-trigger-key-positions` | opposite half + thumbs | same-hand roll cannot become a mod |
| `hold-trigger-on-release` | on | same-hand mod+mod chording still works |

Thumb layer-taps use tap-preferred behavior with `tapping-term-ms = 200`,
`quick-tap-ms = 150`, `require-prior-idle-ms = 150`. Home-row modifiers have
Cmd/Ctrl swapped for macOS: left home row is Ctrl, Alt/Option, Cmd, Shift; right
mirrors it.

## Hardware: encoders, LEDs, Bluetooth

**Encoders** — the Cornix wrapper adds `sensor-bindings` to every keymap layer:
left knob = volume (clockwise down), right knob = mouse wheel. The encoder push
buttons are the two center inner keys: left = `C_MUTE`, right = `MB3` (middle
click).

**LEDs** — two WS2812 per half on SPI3 behind `EXT_POWER`, built with
`-DSHIELD=cornix_indicator` and the `zmk-rgbled-widget` module. They are
indicators, not underglow: battery and split/connection state, with the power
rail turning off after the animation. `BAT` (left palm) shows both halves'
battery; `LINK` shows connection/profile state. `CONFIG_ZMK_RGB_UNDERGLOW` stays
off.

**Bluetooth** — `BT0`–`BT2` on the FUN outer-left column emit `&bt BT_SEL 0/1/2`.
These keys are Cornix-only and not part of the Sweep core.

## ZMK Studio

`CONFIG_ZMK_STUDIO=y` and the `studio-rpc-usb-uart` snippet are enabled. Plug the
left/central half in over USB, open <https://zmk.studio/>, connect to `Cornix`,
and edit keys/layers live.

- Studio assigns keycodes/layers only; combos, macros, timings, HRM behavior and
  `&mmv`/`&msc` tuning remain devicetree-only (`config/` + rebuild).
- Studio writes edits to NVS; once edited in Studio, use **Restore Stock
  Settings** in Studio to return to the compiled keymap. The repo is the source
  of truth.

## Build locally (no GitHub Actions)

```bash
source ~/.venvs/zmk/bin/activate
./scripts/build-local.sh                    # Cornix left + right
./scripts/build-local.sh all                # every Cornix + Sweep artifact
./scripts/build-local.sh sweep_left sweep_right
PRISTINE=1 ./scripts/build-local.sh left    # clean rebuild
```

The script syncs `config/` into `$ZMK_WORKSPACE` (default `~/zmk-cornix-ws`),
fetches ZMK/Zephyr/board modules, runs `west build`, and copies UF2s into
`firmware/` with fresh `SHA256SUMS`.

### One-time toolchain setup (macOS, Apple Silicon)

```bash
# host deps for Zephyr 4.1
brew install cmake ninja gperf dtc wget libmagic

# west + CMake v3 (Zephyr 4.1's finder breaks with CMake 4)
python3 -m venv ~/.venvs/zmk && source ~/.venvs/zmk/bin/activate
pip install -U west "cmake==3.31.6"

# Zephyr SDK 0.16.9 (0.17.x breaks Zephyr 4.1's picolibc)
cd ~
for f in zephyr-sdk-0.16.9_macos-aarch64_minimal.tar.xz \
         toolchain_macos-aarch64_arm-zephyr-eabi.tar.xz; do
  curl -sLO "https://github.com/zephyrproject-rtos/sdk-ng/releases/download/v0.16.9/$f"
done
tar xf zephyr-sdk-0.16.9_macos-aarch64_minimal.tar.xz
tar xf toolchain_macos-aarch64_arm-zephyr-eabi.tar.xz -C zephyr-sdk-0.16.9
~/zephyr-sdk-0.16.9/setup.sh -c

./scripts/build-local.sh left sweep_left
```

Notes:
- Activate the venv in every new shell; the script locates `west` and Zephyr SDK
  0.16.x automatically.
- Never run the SDK setup script interactively without `-c`.
- Changing snippets/overlays requires `PRISTINE=1` so Zephyr does not reuse the
  old configuration.
- The GitHub Action is deliberately disabled
  (`.github/workflows/build.yml.disabled`); artifacts come from the local build.

## Flashing

Prebuilt UF2s are in `firmware/`; see [`firmware/README.md`](firmware/README.md)
for the artifact table and [`FLASHING.md`](FLASHING.md) for the full USB walkthrough.
Short version (USB-C only for firmware; double-tap RESET until the `cornix`
volume appears):

```bash
sudo scripts/flash-uf2-raw.sh firmware/left-central.uf2     # Cornix left/central
sudo scripts/flash-uf2-raw.sh firmware/right-peripheral.uf2 # Cornix right
sudo scripts/flash-uf2-raw.sh firmware/sweep-left-central.uf2 # Sweep central
```

Only the central/left half carries the keymap; the Cornix right/Peripheral half
does not need rebuilding for keymap changes. After flashing, remove the old
keyboard entry in macOS Bluetooth settings and re-pair if using BLE.
