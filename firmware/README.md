# Prebuilt ZMK firmware

Built from this repository — this folder is the source of truth for flashing.

| File | Board / shield | Flash / RAM | Use |
|---|---|---|---|
| `left-central.uf2` | `cornix_left//zmk` + `cornix_indicator` | 278 K / 81 K | Cornix left half, standard split — **the central** |
| `right-peripheral.uf2` | `cornix_right//zmk` + `cornix_indicator` | 200 K / 44 K | Cornix right half (peripheral) |
| `left-peripheral-dongle.uf2` | `cornix_ph_left//zmk` + `cornix_indicator` | 200 K / 44 K | Cornix left half when a dongle is central |
| `dongle-central.uf2` | `nice_nano//zmk` + `cornix_dongle_adapter` | 264 K / 82 K | USB dongle central (display off) |
| `sweep-left-central.uf2` | `nice_nano//zmk` + `cradio_left` | 261 K / 72 K | Ferris Sweep left half — central, same 34-key map |
| `settings-reset.uf2` | `cornix_right//zmk` + `settings_reset` | 115 K | clears Cornix NVS / BLE bonds |

Contents: ZMK `main` + `zmk-keyboard-cornix` + `zmk-rgbled-widget`, shared
34-key Miryoku layout from `config/includes/miryoku_keys.h`, centered four-thumb
Cornix mapping with no thumb chords, Esc-first layout, `NAV+I` = Tab, timeless
home-row mods, pointing speed overrides and **ZMK Studio**. Cornix images add
rotary encoders (volume / wheel), LED battery/connection indicators
(`cornix_indicator` shield) and outer-column Bluetooth profile keys.

Cornix images have no SoftDevice and link at `0x1000`; the Sweep image uses the
standard nice!nano application offset (`0x26000`) and must only be flashed to a
Sweep/Cradio.

## Provenance

| | |
|---|---|
| repo commit | see `git log -1 -- firmware/` |
| ZMK revision | `main` |
| Zephyr | 4.1.0 |
| Zephyr SDK | 0.16.9 (`arm-zephyr-eabi`) |
| host | macOS arm64, CMake 3.31.6 |
| checksums | `SHA256SUMS` |

## Flashing

See [`../FLASHING.md`](../FLASHING.md). Short version, per half (`cornix` volume
= bootloader, double-tap RESET):

```bash
sudo scripts/flash-uf2-raw.sh firmware/left-central.uf2     # left/central half
sudo scripts/flash-uf2-raw.sh firmware/right-peripheral.uf2 # right half
```

Only the left/central half needs reflashing for keymap changes — the right half
is a peripheral and does not compile the keymap. Build the Sweep right half with
`./scripts/build-local.sh sweep_right` when that hardware is available.

## Rebuilding

```bash
source ~/.venvs/zmk/bin/activate
./scripts/build-local.sh all      # rebuilds and refreshes this folder + SHA256SUMS
```

Never edit a UF2 by hand; change `config/` and rebuild.
