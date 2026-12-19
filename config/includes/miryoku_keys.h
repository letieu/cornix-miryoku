// Miryoku layer contents for the shared 34-key ZMK layout.
// Layer order: 0 BASE, 1 EXTRA, 2 TAP, 3 NAV, 4 MOUSE,
// 5 NUM, 6 SYM, 7 FUN.
#pragma once

#define MIRYOKU_LAYER_BASE \
  &kp Q, &kp W, &kp E, &kp R, &kp T,                                      \
  &kp Y, &kp U, &kp I, &kp O, &kp P,                                      \
  &hml LCTL A, &hml LALT S, &hml LGUI D, &hml LSFT F, &kp G,              \
  &kp H, &hmr LSFT J, &hmr LGUI K, &hmr LALT L, &hmr LCTL SQT,            \
  &kp Z, &hmr RALT X, &kp C, &kp V, &kp B,                              \
  &kp N, &kp M, &kp COMMA, &hmr RALT DOT, &kp SLASH,                    \
  &none, &none, &lt 3 ESC, &lt 4 SPACE, &lt 4 TAB,                        \
  &lt 6 RET, &lt 5 BSPC, &lt 7 DEL, &none, &none,                         \
  &kp LG(LS(N4)), &none, &none, &none, &none,                             \
  &none, &kp C_MUTE, &mkp MB3, &kp LA(Z), &ind_bat,                       \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_EXTRA \
  &kp Q, &kp W, &kp E, &kp R, &kp T,                                      \
  &kp Y, &kp U, &kp I, &kp O, &kp P,                                      \
  &hml LCTL A, &hml LALT S, &hml LGUI D, &hml LSFT F, &kp G,              \
  &kp H, &hmr LSFT J, &hmr LGUI K, &hmr LALT L, &hmr LCTL SQT,            \
  &kp Z, &hmr RALT X, &kp C, &kp V, &kp B,                              \
  &kp N, &kp M, &kp COMMA, &hmr RALT DOT, &kp SLASH,                    \
  &none, &none, &none, &none, &none,                                      \
  &none, &none, &none, &none, &none,                                      \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_TAP \
  &kp Q, &kp W, &kp E, &kp R, &kp T,                                      \
  &kp Y, &kp U, &kp I, &kp O, &kp P,                                      \
  &kp A, &kp S, &kp D, &kp F, &kp G,                                      \
  &kp H, &kp J, &kp K, &kp L, &kp SQT,                                    \
  &kp Z, &kp X, &kp C, &kp V, &kp B,                                      \
  &kp N, &kp M, &kp COMMA, &kp DOT, &kp SLASH,                            \
  &none, &none, &kp ESC, &kp SPACE, &kp TAB,                              \
  &kp RET, &kp BSPC, &kp DEL, &none, &none,                               \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_NAV \
  &bootloader, &to 2, &to 1, &to 0, &none,                            \
  &kp LG(LS(Z)), &kp LG(V), &kp TAB, &kp LG(X), &kp LG(Z),              \
  &kp LCTL, &kp LALT, &kp LGUI, &kp LSFT, &kp LG(LBKT),                   \
  &kp LEFT, &kp DOWN, &kp UP, &kp RIGHT, &lt 7 DEL,                       \
  &none, &kp RALT, &to 5, &to 3, &kp LG(RBKT),                            \
  &kp HOME, &kp PG_DN, &kp PG_UP, &kp END, &kp INS,                       \
  &none, &none, &none, &none, &none,                                      \
  &kp RET, &kp BSPC, &kp DEL, &none, &none,                               \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_MOUSE \
  &bootloader, &to 2, &to 1, &to 0, &none,                                \
  &kp LC(LEFT), &kp LC(DOWN), &kp LC(UP), &kp LC(RIGHT), &kp LG(Z),       \
  &kp LCTL, &kp LALT, &kp LGUI, &kp LSFT, &kp LG(LBKT),                   \
  &mmv MOVE_LEFT, &mmv MOVE_DOWN, &mmv MOVE_UP, &mmv MOVE_RIGHT, &mkp MB3,\
  &none, &kp RALT, &to 6, &to 4, &kp LG(RBKT),                            \
  &msc SCRL_LEFT, &msc SCRL_UP, &msc SCRL_DOWN, &msc SCRL_RIGHT, &none,   \
  &none, &none, &none, &none, &none,                                      \
  &mkp MB2, &mkp MB1, &mkp MB3, &none, &none,                             \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &none, &none, &none, &none                                              

#define MIRYOKU_LAYER_NUM \
  &kp LBKT, &kp N7, &kp N8, &kp N9, &kp RBKT,                             \
  &kp GRAVE, &to 0, &to 1, &to 2, &bootloader,                            \
  &kp SEMI, &kp N4, &kp N5, &kp N6, &kp EQUAL,                            \
  &none, &kp LSFT, &kp LGUI, &kp LALT, &kp LCTL,                          \
  &kp MINUS, &kp N1, &kp N2, &kp N3, &kp BSLH,                            \
  &none, &to 5, &to 3, &kp RALT, &none,                                   \
  &none, &none, &kp DOT, &kp N0, &kp MINUS,                               \
  &none, &none, &none, &none, &none,                                      \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_SYM \
  &kp LBRC, &kp LS(N7), &kp LS(N8), &kp LS(N9), &kp RBRC,                 \
  &kp LS(GRAVE), &to 0, &to 1, &to 2, &bootloader,                        \
  &kp LS(SEMI), &kp LS(N4), &kp LS(N5), &kp LS(N6), &kp LS(EQUAL),        \
  &none, &kp LSFT, &kp LGUI, &kp LALT, &kp LCTL,                          \
  &kp LS(MINUS), &kp LS(N1), &kp LS(N2), &kp LS(N3), &kp LS(BSLH),        \
  &none, &to 6, &to 4, &kp RALT, &none,                                   \
  &none, &none, &kp LS(N9), &kp LS(N0), &kp LS(MINUS),                    \
  &none, &none, &none, &none, &none,                                      \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_FUN \
  &kp F12, &kp F7, &kp F8, &kp F9, &kp PSCRN,                             \
  &none, &to 0, &to 1, &to 2, &bootloader,                                \
  &kp F11, &kp F4, &kp F5, &kp F6, &kp SCROLLLOCK,                        \
  &none, &kp LSFT, &kp LGUI, &kp LALT, &kp LCTL,                          \
  &kp F10, &kp F1, &kp F2, &kp F3, &kp PAUSE_BREAK,                       \
  &none, &to 7, &none, &kp RALT, &none,                                   \
  &none, &none, &kp K_APP, &kp SPACE, &kp TAB,                            \
  &none, &none, &none, &none, &none,                                      \
  &none, &none, &bt BT_SEL 0, &none, &bt BT_SEL 1,                        \
  &none, &kp C_MUTE, &mkp MB3, &bt BT_SEL 2, &ind_bat,                    \
  &ind_con, &none, &none, &none                                           
