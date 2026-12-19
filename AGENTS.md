# AGENTS.md — Cornix + Sweep Miryoku keymap workspace

This repo holds the user's **Miryoku layout for Cornix and Sweep keyboards** in two forms:

| Path | What |
|---|---|
| `vial/` | Three-thumb `.vil` layout files for the stock **RMK + Vial** firmware. **No flashing** to change an RMK keymap (see below). |
| `config/`, `build.yaml`, `.github/` | Shared 34-key ZMK build for Cornix and Ferris Sweep/Cradio (alternative path, needs a one-time UF2 flash). |

The Cornix's stock firmware is RMK with Vial enabled (`vendorId 0x4C4B`,
`productId 0x4643`, 8×7 matrix grid, **10 layers**). Vial talks to it **over USB
only** — Bluetooth can never write a keymap or receive a firmware flash. Never
suggest flashing as a way to change a keymap.

Detailed knowledge lives in the skill
`.agents/skills/cornix-miryoku-keymap/SKILL.md` (read it before making keymap
changes) and the human docs in `README.md`, `vial/README.md`.

## User's settled preferences (do not silently change)

- QWERTY base layer (a Colemak-DH copy is also shipped).
- **Empty keys go on the outer columns** (leftmost/rightmost of the board).
  The user explicitly rejected holes next to the centre: `--drop outer` is the
  default and must stay so.
- **Cmd and Ctrl swapped** on the home row (macOS: Command under the middle
  finger, Control on the pinkie): `--swap gui,ctrl`.
- **Vim-style nav *and* mouse layers** (`MIRYOKU_NAV_VI` / `MIRYOKU_MOUSE_VI`):
  `--nav vi --mouse vi`. Both must use the same flavour, otherwise the mouse keys
  sit one column outward from the arrows and the hjkl muscle memory breaks.
- Home-row-mod tuning (.vil side): tapping term 200 ms, flow tap 150 ms,
  permissive hold on, hold-on-other-key-press off, chordal hold on (`--hrm-tune`,
  on by default). The **ZMK** side deliberately does not use a timer-first setup:
  it uses urob's "timeless" HRMs (`hml`/`hmr`: balanced flavor, 280 ms,
  quick-tap 175, require-prior-idle 150, positional lists per hand,
  `hold-trigger-on-release`). RMK cannot do positional hold-taps, so the two
  firmwares differ here by design.
- **ZMK uses two thumbs per side with no thumb chords**: Esc/MEDIA +
  Space/NAV on the left, Enter/SYM + Backspace/NUM on the right. Esc must stay
  a direct physical tap because the user is a Vim user; Ctrl+I is the usual Tab.
  The removed Tab/MOUSE and Delete/FUN thumbs move to NAV `(0,5)` and `(5,1)`.
  The `.vil` base keeps the original three Miryoku thumbs as the RMK fallback,
  while the relocated layer keys are duplicated there as the generator source.
- Encoder push buttons stay `KC_MUTE` / `KC_BTN3`.
- The user's own hand edits live in `USER_PATCHES` in the generator: screenshot
  `SGUI(KC_4)` and `LALT(KC_Z)` on the left outer column/palm, the MEDIA
  `RGB_*` keys blanked, `LCTL(KC_LEFT/UP/DOWN/RIGHT)` on the MOUSE layer's
  top row (macOS window keys instead of clipboard), scroll direction flipped on
  the MOUSE home row, `LGUI(KC_LBRC)`/`LGUI(KC_RBRC)` (browser back/forward) on
  the free left inner-index cells `(1,5)`/`(2,5)` of NAV and MOUSE, and
  `USER00`–`USER02` on the FUN outer column. The NAV caps-word cell is now
  `LT9(KC_DELETE)`. Two-thumb ZMK relocations live here too: NAV `(0,5)` =
  `LT5(KC_TAB)`, MOUSE `(5,1)` = middle-click, and right inner-top `(4,5)` =
  Mute/Minus/Underscore/Tab on MEDIA/NUM/SYM/FUN respectively.
  `vial/current.vil` is the export they came from — keep it in sync when the user
  hands over a new one instead of hand-editing a generated `.vil`.
- **Mouse keys**: RMK's Vial implementation has **no mouse-key settings** (its
  `SettingKey` enum stops at combo/morse/tap ids), so ids 9–17 in the `.vil` are
  inert — the generator still writes them for a future build. The only working
  lever is `KC_ACL0/1/2` (0.25x / 0.5x / **2x**, highest held wins) and placement
  matters: the 2x key must **not** be the outer left thumb, because that is the
  `LT5(KC_TAB)` key held to activate the MOUSE layer and never emits its own
  keycode. Shipped: middle thumb `KC_ACL2` (hold to fly), inner thumb `KC_ACL1`,
  inner palm `KC_ACL0`. RMK's fixed timing (5 px / 20 ms, 3x ramp over ~1 s,
  25 px cap) can only be changed by rebuilding and flashing the firmware.
- Shortcut combos stay `LGUI(...)` (Cmd+C/X/V/Z) even though the mod positions
  are swapped.

## Rules for changes

1. Regenerate with `vial/make_miryoku_vil.py`, never by hand-editing the grid,
   unless you are only patching a couple of cells.
2. **Always keep the user's real Vial export as `--template`** so `uid`,
   `settings`, encoder rotation, tap-dance/combo slots survive. Regenerating
   without a template injects a placeholder uid and Vial may refuse the file.
   Ask the user for `File → Save current layout` output if none exists.
3. After generating: run `python3 vial/preview.py <file>` and show the user the
   resulting picture, then tell them to load the `.vil` in Vial over USB and
   what to verify.
4. Loading a `.vil` overwrites manual edits made in Vial — warn about that and
   remind them to export first if they tuned something by hand.
5. Verify every generated keycode is a real Vial keycode (the generator does this
   against `vial/vial_names.txt`; do not bypass it).
6. Keep the shipped filenames: `vial/cornix-miryoku-qwerty.vil` and
   `vial/cornix-miryoku-colemakdh.vil`. Commit changes to this repo.
7. README pictures come from `scripts/render_board.py` (geometry vendored in
   `scripts/cornix_layout50.json` from the board module's `LAYOUT_50`). After a
   keymap change run `python3 scripts/render_board.py --vil
   vial/cornix-miryoku-qwerty.vil --out images/cornix-base-layer.png` so the
   picture in the README keeps matching the `.vil`.
8. Sanity-check the symbol layers by eye: NUM row 0 must read `[ 7 8 9 ]` and SYM
   row 0 `{ & * ( }`. ZMK's `LBRC`/`RBRC` mean **braces**, `LBKT`/`RBKT` mean
   brackets; mapping Miryoku's `LBRC` to QMK `KC_LBRC` (instead of `KC_LCBR`)
   duplicated the brackets on SYM and left `{`/`}` untypeable.

## ZMK path (alternative firmware)

- The ZMK layers are **generated from the Vial export**: `python3
  scripts/gen_zmk_keys.py` writes `config/includes/miryoku_keys_generated.h`
  (10 `MIRYOKU_LAYER_*` macros) from `vial/cornix-miryoku-qwerty.vil`, so the
  Cmd/Ctrl swap, hand edits and mouse tweaks stay identical on both sides. Never
  hand-edit the generated header; edit the `.vil` (or `USER_PATCHES`) and
  regenerate. `--vil <file> -o <header>` switches alphas.
- ZMK has no equivalent for RMK's `KC_ACL*` and `USERnn`, so those become
  `&none`; mouse speed is `ZMK_POINTING_DEFAULT_MOVE_VAL` (**2400 px/s**, defined
  at the top of `config/includes/miryoku.keymap` - ZMK's default 600 was what made the
  pointer feel sluggish) plus the `&mmv` override in the same file (exponent 1,
  200 ms ramp, 8 ms reports). Scroll is `ZMK_POINTING_DEFAULT_SCRL_VAL` (**40**).
  Both macros are **rates**, not steps: `&msc` emits `SCRL_VAL * 16 / 1000`
  detents per tick, so upstream's 10 meant one notch every 100 ms (and nothing
  at all for a short tap) - that is the "scroll works but is slow and laggy"
  complaint. `&msc` also gets `acceleration-exponent = 0` + `delay-ms = 0` so the
  first tick already carries a notch; do not put a ramp on the wheel, it
  swallows taps.
- `config/includes/miryoku.keymap` owns the shared `keymap` node itself (no
  `miryoku.dtsi`): layers come from `scripts/gen_zmk_keys.py`.
  `config/cornix.keymap` and `config/cradio.keymap` are thin board wrappers;
  the Cornix wrapper adds `sensor-bindings` to every layer (left = volume,
  right = `&msc` wheel). `miryoku_cornix.h` and `miryoku_sweep.h` select the
  same K32/K33/K35/K36 thumbs on their respective physical transforms.
- Do not reintroduce same-hand thumb chords: the user explicitly rejected them.
  Keep Esc as a direct physical thumb. Tab/MOUSE and Delete/FUN belong on the
  free NAV keys `(0,5)` and `(5,1)`; keep the other displaced layer functions
  on their documented free cells so the 34-key core loses no useful binding.
- LEDs: two WS2812 per half on SPI3 behind `EXT_POWER`. They are **indicators**,
  not underglow: the halves are built with `-DSHIELD=cornix_indicator` and the
  `zmk-rgbled-widget` module (battery + split connection, power rail switches off
  after 1 s). `CONFIG_ZMK_RGB_UNDERGLOW` stays off on purpose - turning it on
  just paints all LEDs red, which means nothing. Earlier hand-rolled
  `config/cornix_*.conf`/`.overlay` LED files were removed for this reason.
- Bluetooth: the `.vil`'s `USER00`-`USER02` are RMK custom keycodes; the generator
  maps them to `&bt BT_SEL 0/1/2` so profile switching works on Cornix ZMK;
  those outer-column keys are outside the shared 34-key Sweep core.
- Combos: `J+K` = `[`, `K+L` = `]` for neovim, base layer only, in the
  `combos` node of `config/includes/miryoku.keymap` (Cornix positions 19/20/21,
  Sweep 16/17/18, 30 ms `timeout-ms`, `require-prior-idle-ms` 80 so fast typing
  bypasses the combo with no added latency instead of buffering j/k/l). **ZMK only** - RMK does not
  implement Vial combo get/set, so there is nothing to put in the `.vil`.
- Split roles: the **left half is the central** and holds keymap + transform, so
  a mapping change only needs the left half reflashed. The dongle build is the
  central in a dongle setup.
- Bootloader facts (learned the hard way): the volume is named `cornix`, not
  `NICENANO`; the firmware is **no-SoftDevice** (`FLASH_LOAD_OFFSET=0x1000`, the
  stock RMK image is at 0x1000 too) so the s140 restore in the board module's
  `bootloader/README.md` is *not* needed; on newer macOS the volume mounts
  read-only (`fsck` says clean, `mount -o rw` refuses) so flash with
  `scripts/flash-uf2-raw.sh`, which exploits the bootloader parsing every
  512-byte write as a UF2 block.
- The GitHub Action is deliberately disabled (`.github/workflows/build.yml.disabled`);
  artifacts come from `scripts/build-local.sh` and live in `firmware/`.
- Build locally with `scripts/build-local.sh` (Zephyr SDK **0.16.9** and a CMake
  v3 in `~/.venvs/zmk`; SDK 0.17.x breaks Zephyr 4.1's picolibc glue).

## Out of scope unless asked

- `~/code/personal/zmk-keyboard-cornix` (the upstream board module) — read-only
  reference; keep edits here.
- Flashing, bootloader recovery, RMK/ZMK firmware builds.
