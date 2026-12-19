# Cornix hardware and ZMK physical layout

50 keys: per half 3 main rows × 6 columns (36), a bottom row of 3 palm keys
+ 3 thumb keys (12), plus 2 center inner keys, and 2 encoders.

## ZMK `layout_50` transform order (50 positions)

ZMK binding order runs left to right, top to bottom on the physical desk layout:

```
left  row0 outer→inner (0..5)       right row0 inner→outer (6..11)
left  row1 outer→inner (12..17)     right row1 inner→outer (18..23)
left  row2 outer→inner (24..29)     center inner keys (30,31)   right row2 inner→outer (32..37)
left  palms (38..40)  left thumbs (41..43)  right thumbs (44..46)  right palms (47..49)
```

Cornix row,col shorthand used in issue notes:

```
row0 (0,0..5)   row4 right (4,0..5)
row1 (1,0..5)   row5 right (5,0..5) + (5,6) inner key
row2 (2,0..5) + (2,6) inner key   row6 right (6,0..5)
row3 palms (3,0..2) + thumbs (3,3..5)   row7 thumbs (7,3..5) + palms (7,0..2)
```

- Thumb fan physical left→right: left `(3,3)` outermost, `(3,4)` middle,
  `(3,5)` innermost; right `(7,5)` innermost, `(7,4)` middle, `(7,3)` outermost.
- The two center inner keys `(2,6)` and `(5,6)` are the encoder push buttons.
- Columns 0 on each half are the outermost pinkie columns; the Miryoku 34-key
  core leaves **both outer columns empty** and uses columns 1–5 per hand.

## Current thumb selection

Shared 34-key core uses two thumb keys per side (K-order `K32,K33` left;
`K35,K36` right). On Cornix they map to the **center four**:

- left thumbs active: `(3,4)` = K32 Esc/MEDIA, `(3,5)` = K33 Space/NAV
- right thumbs active: `(7,5)` = K35 Enter/SYM, `(7,4)` = K36 Backspace/NUM
- disabled (`&none`): `(3,3)` and `(7,3)` — the two outermost thumb keys

On Sweep/Cradio, the same K32/K33/K35/K36 bind to its two thumb keys per side.

## Fingers

Left col1 pinkie, 2 ring, 3 middle, 4 index, 5 inner-index.
Right mirrored: col1 pinkie (outermost active), 2 ring, 3 middle, 4 index,
5 inner-index. Col0 outer pinkie column is unused on both halves.

## Physical sanity picture (base layer)

```
    ·  Q  W  E  R  T     Y  U  I  O  P  ·
    · ⌃A ⌥S ⌘D ⇧F G     H ⇧J ⌘K ⌥L ⌃' ·
    · LT3(Z) ⌥X C V B    N M , ⌥(.) LT3(/) ·
      ⌥Z BAT LINK  Esc  Spc  off    Enter Bksp off    · · ·
```

(Left thumb `Esc` is `(3,4)` and `Space` `(3,5)`; `(3,3)` off. Right `Enter`
`(7,5)`, `Bksp` `(7,4)`, `(7,3)` off. `Space/NAV + I` = Tab; `Space/NAV` +
left top-inner = hold MOUSE; `Space/NAV` + right pinkie = Del tap / FUN hold.)
