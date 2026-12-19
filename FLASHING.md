# Flashing ZMK + Miryoku onto the Cornix

USB-C only for firmware. The UF2s are prebuilt in `firmware/`; see
[`firmware/README.md`](firmware/README.md) for the artifact table.

No SoftDevice restore is needed: this board's ZMK image is a no-SoftDevice
build that links at `0x1000` (verify with `INFO_UF2.TXT` on the bootloader
volume). Do not flash an s140 SoftDevice image.

## If macOS mounts the bootloader volume read-only

On newer macOS the `cornix` volume can mount, pass `fsck`, and still reject
writes with `Read-only file system`. The bootloader parses every 512-byte write
as a UF2 block, so raw-write the file directly to the block device:

```bash
sudo scripts/flash-uf2-raw.sh firmware/settings-reset.uf2
sudo scripts/flash-uf2-raw.sh firmware/left-central.uf2
```

`flash-uf2-raw.sh` validates the UF2 block chain, unmounts the volume, writes
the blocks, and waits for the half to reboot. `--dry-run` prints the block count
and flash range without writing.

---

## Before you start

- USB-C **data** cable (charge-only cables never show the volume).
- Flash one half at a time; keep the other unplugged.
- Reset button = small button near the nice!nano controller. **Double-tap =
  two quick presses (< 0.5 s apart).**
- A volume named **`cornix`** means you are in the bootloader (not `NICENANO`).
  It contains `INFO_UF2.TXT` and unmounts after each flash.
- Never put `left-central` on the right half: two centrals break the split.

## Left half (central)

1. Plug USB-C into the **left half** and switch it on.
2. **Double-tap RESET** → volume `cornix` appears.
3. Drag **`firmware/left-central.uf2`** onto `cornix` (or use
   `sudo scripts/flash-uf2-raw.sh firmware/left-central.uf2`). The half reboots.
4. If switching from a different firmware family, flash
   `firmware/settings-reset.uf2` first, then `left-central.uf2`.

## Right half (peripheral)

5. Plug USB-C into the **right half**.
6. **Double-tap RESET** → `cornix` → drag `firmware/right-peripheral.uf2`
   (flash `settings-reset.uf2` first if switching firmware families).
7. Unplug, then power-cycle both halves together so the split reconnects.

## Ferris Sweep / Cradio

`firmware/sweep-left-central.uf2` is the shared 34-key ZMK build for
`nice_nano//zmk` + `cradio_left` (`studio-rpc-usb-uart`). Flash it to a Sweep's
left/central half the same way. Build the right half with
`./scripts/build-local.sh sweep_right` if needed.

## Remapping later (ZMK Studio)

The keymap is compiled from `config/includes/miryoku_keys.h` and
`config/includes/miryoku.keymap`. For live changes over USB, plug the left half
in, open <https://zmk.studio/>, connect to `Cornix`, and edit keys/layers.
Studio edits are stored in NVS; combos, macros, HRM timings and mouse/scroll
settings are devicetree-only (edit `config/` and rebuild). Use **Restore Stock
Settings** in Studio to return to the compiled keymap.

## First-run check

- BASE: QWERTY letters; home-row mods; center-left thumbs = Esc / Space;
  center-right thumbs = Enter / Backspace; outer thumb keys off.
- Hold **Space (NAV)** + **I** → Tab.
- Hold **Space (NAV)** + left top-inner key → MOUSE layer.
- Hold **Space (NAV)** + right home-row pinkie → Delete (hold → FUN).
- Hold **Esc** → MEDIA; hold **Enter** → SYM; hold **Backspace** → NUM.

## If something goes wrong

| Symptom | Fix |
|---|---|
| No `cornix` volume | data cable, different port, double-tap faster |
| Read-only volume | eject + double-tap RESET for a clean mount, or use `flash-uf2-raw.sh` |
| Drag does nothing | re-drag and wait for unmount; or use raw flash script |
| Nothing types after flashing | wrong half/file or split not synced → re-flash correct files, power-cycle both halves |
| Types on USB, dead on BLE | delete old keyboard entry in host Bluetooth settings and re-pair |
| Half completely dead | double-tap RESET still enters the protected bootloader; re-flash |

## Rebuilding after changing the keymap

```bash
source ~/.venvs/zmk/bin/activate
cd ~/code/personal/cornix-miryoku
./scripts/build-local.sh left right      # or: all
```

Then re-flash the left/central UF2 (and optional settings reset if switching
firmware family).
