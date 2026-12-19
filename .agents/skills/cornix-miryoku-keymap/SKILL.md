---
name: cornix-miryoku-keymap
description: Change, inspect or explain the ZMK Miryoku keymap for the Cornix and 34-key Ferris Sweep/Cradio. Use for remapping keys, moving modifiers, editing layers, tuning home-row mods/mouse keys, adding combos, rebuilding firmware, or regenerating the cheat sheet.
---

# Cornix + Sweep ZMK Miryoku keymap

This checkout at `~/code/personal/cornix-miryoku` contains **ZMK only**. The
Cornix is a 50-key split (3×6 main keys + palms + inner keys + 3 thumbs per
half + 2 encoders); the shared keymap core is the 34-key Miryoku layout also
built for ZMK's Ferris Sweep (`cradio` shield).

Read `references/hardware.md` for the Cornix physical layout and matrix order.

## Where things live

| Request | File |
|---|---|
| Change a key / layer / modifier / combo | `config/includes/miryoku_keys.h` (layers) or `config/includes/miryoku.keymap` (behaviors, combos, mouse tuning) |
| Change physical mapping | `config/includes/miryoku_cornix.h`, `config/includes/miryoku_sweep.h` |
| Board wrapper / encoders / LEDs | `config/cornix.keymap`, `config/cradio.keymap`, `config/cornix.conf`, `config/cradio.conf` |
| Build firmware | `scripts/build-local.sh` (all targets) |
| Refresh pictures | `scripts/render_cheatsheet.py`, `scripts/render_board.py` |

There is no keymap generator: edit `miryoku_keys.h` directly. Do not hand-edit
built `.uf2` files.

## Settled layout (do not silently change)

- Shared 34-key core on both boards: 3×5 columns per hand + 2 thumbs per side.
- **Cornix center four thumbs only**: positions 42/43 = Esc/Space (outer then
  inner of the two active left thumbs), 44/45 = Enter/Backspace; positions 41
  and 46 are `&none`. The two outer thumb keys are disabled.
- Thumb functions: `Esc` tap / `MEDIA` hold; `Space` tap / `NAV` hold;
  `Enter` tap / `SYM` hold; `Bksp` tap / `NUM` hold. **No same-hand thumb chords.**
- **Tab = hold NAV (`Space`) + `I`**. Never map Ctrl+I as Tab (Vim jump list).
- On NAV, the left top-inner key is hold-only `&mo 5` for MOUSE; right home-row
  pinkie is tap Delete / hold FUN.
- Composite/hand edits: BASE `(0,0)=SGUI(KC_4)` screenshot, `(3,0)=LALT(KC_Z)`;
  NAV/MOUSE left inner-index `(1,5)`/`(2,5)` = `LGUI(KC_LBRC/RBRC)` back/forward;
  MOUSE top row right = `LCTL(KC_LEFT/UP/DOWN/RIGHT)` and scroll direction
  flipped; MEDIA RGB slots `&none`; FUN outer-left = `&bt BT_SEL 0/1/2`; left
  palm = `&ind_bat` / `&ind_con`. Relocated thumb functions: NAV `(5,1)` Del/FUN,
  MOUSE `(5,1)` `&mkp MB3`, MEDIA right top-inner `(4,5)` = Mute, NUM/SYM left
  bottom-pinkie `(2,1)` (`Z` spot) = Minus/Underscore (opposite hand from the
  layer thumb;
  `` ` ``/`~` at the Y spot). (No dedicated FUN Tab; Tab is NAV+I.)
- Cornix empty main columns are the **outermost** columns (col 0 each half).
- Cmd/Ctrl swapped on home row: left `LCTL, LALT, LGUI, LSFT`, right mirrored.
- Timeless HRMs (`hml`/`hmr`): balanced, 280 ms, quick-tap 175, prior-idle 150,
  positional opposite-hand+thumbs trigger, hold-on-release.
- Encoder push buttons: left inner `C_MUTE`, right inner `MB3` (all layers).
- Base combos: `J+K = [`, `K+L = ]`; only base layer, 30 ms timeout, 80 ms
  prior-idle.
- Mouse feel: `ZMK_POINTING_DEFAULT_MOVE_VAL 2400`,
  `ZMK_POINTING_DEFAULT_SCRL_VAL 40`; `&mmv` exponent 1 / 200 ms / 8 ms report;
  `&msc` exponent 0 / delay 0 / 16 ms report.

## Workflow for edits

1. Edit the relevant `config/includes/` or wrapper file. Keep layer numbers
   unchanged: `0 BASE, 1 EXTRA, 2 TAP, 3 BUTTON, 4 NAV, 5 MOUSE, 6 MEDIA,
   7 NUM, 8 SYM, 9 FUN`.
2. If the logical 34-key core changed, update both `miryoku_cornix.h` and
   `miryoku_sweep.h` as needed; Cornix active thumb positions are 42–45.
3. Rebuild both central targets:
   `source ~/.venvs/zmk/bin/activate && ./scripts/build-local.sh left sweep_left`
   (use `PRISTINE=1` after snippet/overlay changes).
4. Verify compiled DTS bindings in
   `~/zmk-cornix-ws/build/{left,sweep_left}/zephyr/zephyr.dts`.
5. Regenerate `images/cornix-zmk-cheatsheet.png` with
   `python3 scripts/render_cheatsheet.py` whenever the visible map changes.
6. Commit; flash only via USB (`FLASHING.md`), never over Bluetooth. Only the
   left/central half needs reflashing for keymap changes.

## Pitfalls

- ZMK `LBRC`/`RBRC` = braces `{` `}`; `LBKT`/`RBKT` = brackets `[` `]`. NUM
  row 0 must be `[ 7 8 9 ]`, SYM row 0 `{ & * ( }`.
- ZMK Studio edits live in NVS; **Restore Stock Settings** in Studio re-applies
  the compiled keymap. Combo/HRM/mouse timing is devicetree-only.
- Only the central half carries the keymap; right/peripheral half does not need
  a rebuild for keymap-only changes.
- macOS bootloader volume can mount read-only; use `scripts/flash-uf2-raw.sh`.
- Keep `config/includes/miryoku_keys.h` tokens comma-separated in exact K order;
  a missing `&` or trailing comma breaks the macro expansion at build time.
