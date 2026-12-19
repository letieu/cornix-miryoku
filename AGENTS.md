# AGENTS.md — Cornix + Sweep ZMK Miryoku workspace

This repo is **ZMK only**. It builds one shared 34-key
[Miryoku](https://github.com/manna-harbour/miryoku) keymap for:

| Path | Target |
|---|---|
| `config/cornix.keymap` + `config/includes/miryoku_cornix.h` | Cornix (`cornix_left` / `cornix_right` / `cornix_ph_left`, 50-key transform) |
| `config/cradio.keymap` + `config/includes/miryoku_sweep.h` | Ferris Sweep / Cradio (`cradio_left` / `cradio_right`, 34-key transform) |

This repo contains only the ZMK build. Firmware changes are made in ZMK
config and require a rebuild + USB flash.

## Settled layout preferences

- **Shared 34-key core both boards**: 3×5 columns per hand + 2 thumbs per side.
- **Cornix uses the four center thumb keys** (positions 42, 43, 44, 45); the two
  outermost thumb keys (41 and 46) are `&none`.
- **Esc is a direct tap** on the left center thumb (Vim user), and there are
  **no same-hand thumb chords**.
  - Left center pair (outer→center): `Esc / NAV`, `Space / MOUSE`
  - Right center pair: `Enter / SYM`, `Backspace / NUM`
- **Tab = hold NAV (`Space`) + `I`**. Do not use `Ctrl+I` (Vim jump list).
  MOUSE is tap Esc / hold on the outer left thumb; on NAV the right
  home-row pinkie is tap Delete / hold FUN.
- The other displaced functions stay on free layer keys: MOUSE right pinkie =
  middle-click, NUM left bottom-pinkie (`Z` spot)
  = Minus, SYM left bottom-pinkie = Underscore (pressed with the opposite hand
  from the layer thumb; `` ` ``/`~` sit at the Y spot).
- **QWERTY** base layer is the default, with the shared 34-key header in
  `config/includes/miryoku_keys.h`. Keep layer numbering:
  `0 BASE, 1 EXTRA, 2 TAP, 3 NAV, 4 MOUSE, 5 NUM, 6 SYM, 7 FUN` (no BUTTON/MEDIA layers; `Z`/`/` plain).
- **Empty main columns on Cornix are the outermost ones** (col 0 each half).
  Do not move the holes toward the center.
- **Cmd and Ctrl are swapped**: left home row Ctrl/Alt/Cmd/Shift, right mirrored.
- **Vim-style NAV and MOUSE** (`--nav vi --mouse vi` shape): arrows/pointer on
  home row, paging/scroll on the row below; both use the same inner columns.
- **Timeless home-row mods** in `config/includes/miryoku.keymap`: `balanced`,
  280 ms tapping term, 175 quick-tap, 150 prior-idle, opposite-hand + thumbs
  hold-trigger list, `hold-trigger-on-release`.
- Thumb layer-taps use `tap-preferred`, 200 ms tapping term, 150 quick-tap,
  150 prior-idle.
- Encoder push buttons stay `Mute` (left inner) and `M3` (right inner).
- Base combos: `J+K = [` and `K+L = ]` (base layer only, no buffering for fast
  typing); keep their board-specific positions in `miryoku.keymap`.
- Keep the hand edits: `SGUI(KC_4)` top-left outer, `LALT(KC_Z)` outer-left palm,
  NAV/MOUSE `LGUI(KC_LBRC/RBRC)` back/forward on left inner-index cells, MOUSE
  top row macOS window keys `LCTL(KC_LEFT/UP/DOWN/RIGHT)`, flipped scroll
  direction, FUN `USER00`–`USER02` → Bluetooth
  profiles, LED indicators `BAT` / `LINK`.

## Files and rules

- `config/includes/miryoku_keys.h` is **hand-maintained ZMK layer data** (no
  generator). Edit it directly when changing bindings; keep the 10 macros and
  token order `0..39` Miryoku K order + 14 Cornix extra cells `A00..A13`.
- `config/includes/miryoku.keymap` owns the shared `keymap` node, behaviors,
  `&mmv`/`&msc` timing and combos. Board wrappers include their mapping header
  before it and add board-only pieces (Cornix encoders/LEDs).
- `config/includes/miryoku_cornix.h` and `miryoku_sweep.h` map K-order to each
  board. Cornix K32/K33/K35/K36 → positions 42/43/44/45 (center four thumbs).
  Update both headers together if the shared logical core changes.
- `config/cornix.conf` / `config/cradio.conf`: `CONFIG_ZMK_POINTING=y` and
  `CONFIG_ZMK_STUDIO=y` are required. Cornix extra LED config stays Cornix-only.
- `scripts/build-local.sh` builds local ZMK firmware with Zephyr SDK 0.16.9 and
  CMake v3 in `~/.venvs/zmk`. Build targets: `left`, `right`, `ph_left`,
  `dongle`, `sweep_left`, `sweep_right`, `reset`, `all`.
- After changing the keymap:
  1. Build both central targets (`scripts/build-local.sh left sweep_left`).
  2. Verify compiled bindings in `~/zmk-cornix-ws/build/{left,sweep_left}/zephyr/zephyr.dts`
     (center thumbs active, outer thumbs `&none`, outer thumb = `&lt 3 ESC`, center = `&lt 4 SPACE`, NAV `I` = TAB).
  3. Regenerate the cheat sheet: `python3 scripts/render_cheatsheet.py` →
     `images/cornix-zmk-cheatsheet.png`. Plain geometry:
     `python3 scripts/render_board.py --title --out images/cornix-board.png`.
  4. Commit and push if the user asked; flashing is always USB-only.
- Never flash over Bluetooth; bootloader is double-tap RESET → `cornix` volume,
  USB-C data cable. Prefer `scripts/flash-uf2-raw.sh` on newer macOS if the
  volume mounts read-only. Only the central/left half needs reflashing for
  keymap changes.
- Do not modify `~/code/personal/zmk-keyboard-cornix` (upstream board module);
  keep edits here.

## Out of scope unless asked

- Flashing/bootloader recovery (handled by `FLASHING.md` and the scripts, not
  an automated agent action).
