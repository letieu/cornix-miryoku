// Miryoku layer contents for the shared 34-key ZMK layout.
// Layer order: 0 BASE, 1 EXTRA, 2 TAP, 3 BUTTON, 4 NAV, 5 MOUSE,
// 6 MEDIA, 7 NUM, 8 SYM, 9 FUN.
#pragma once

#define MIRYOKU_LAYER_BASE \
  &kp Q, &kp W, &kp E, &kp R, &kp T,                                      \
  &kp Y, &kp U, &kp I, &kp O, &kp P,                                      \
  &hml LCTL A, &hml LALT S, &hml LGUI D, &hml LSFT F, &kp G,              \
  &kp H, &hmr LSFT J, &hmr LGUI K, &hmr LALT L, &hmr LCTL SQT,            \
  &lt 3 Z, &hmr RALT X, &kp C, &kp V, &kp B,                              \
  &kp N, &kp M, &kp COMMA, &hmr RALT DOT, &lt 3 SLASH,                    \
  &none, &none, &lt 6 ESC, &lt 4 SPACE, &lt 5 TAB,                        \
  &lt 8 RET, &lt 7 BSPC, &lt 9 DEL, &none, &none,                         \
  &kp LG(LS(N4)), &none, &none, &none, &none,                             \
  &none, &kp C_MUTE, &mkp MB3, &kp LA(Z), &ind_bat,                       \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_EXTRA \
  &kp Q, &kp W, &kp E, &kp R, &kp T,                                      \
  &kp Y, &kp U, &kp I, &kp O, &kp P,                                      \
  &hml LCTL A, &hml LALT S, &hml LGUI D, &hml LSFT F, &kp G,              \
  &kp H, &hmr LSFT J, &hmr LGUI K, &hmr LALT L, &hmr LCTL SQT,            \
  &lt 3 Z, &hmr RALT X, &kp C, &kp V, &kp B,                              \
  &kp N, &kp M, &kp COMMA, &hmr RALT DOT, &lt 3 SLASH,                    \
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

#define MIRYOKU_LAYER_BUTTON \
  &kp LG(Z), &kp LG(X), &kp LG(C), &kp LG(V), &kp LG(LS(Z)),              \
  &kp LG(LS(Z)), &kp LG(V), &kp LG(C), &kp LG(X), &kp LG(Z),              \
  &kp LCTL, &kp LALT, &kp LGUI, &kp LSFT, &none,                          \
  &none, &kp LSFT, &kp LGUI, &kp LALT, &kp LCTL,                          \
  &kp LG(Z), &kp LG(X), &kp LG(C), &kp LG(V), &kp LG(LS(Z)),              \
  &kp LG(LS(Z)), &kp LG(V), &kp LG(C), &kp LG(X), &kp LG(Z),              \
  &none, &none, &mkp MB3, &mkp MB1, &mkp MB2,                             \
  &mkp MB2, &mkp MB1, &mkp MB3, &none, &none,                             \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_NAV \
  &bootloader, &to 2, &to 1, &to 0, &mo 5,                            \
  &kp LG(LS(Z)), &kp LG(V), &kp TAB, &kp LG(X), &kp LG(Z),              \
  &kp LCTL, &kp LALT, &kp LGUI, &kp LSFT, &kp LG(LBKT),                   \
  &kp LEFT, &kp DOWN, &kp UP, &kp RIGHT, &lt 9 DEL,                       \
  &none, &kp RALT, &to 7, &to 4, &kp LG(RBKT),                            \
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
  &none, &kp RALT, &to 8, &to 5, &kp LG(RBKT),                            \
  &msc SCRL_LEFT, &msc SCRL_UP, &msc SCRL_DOWN, &msc SCRL_RIGHT, &none,   \
  &none, &none, &none, &none, &none,                                      \
  &mkp MB2, &mkp MB1, &mkp MB3, &none, &none,                             \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &none, &none, &none, &none                                              

#define MIRYOKU_LAYER_MEDIA \
  &bootloader, &to 2, &to 1, &to 0, &none,                                \
  &kp C_MUTE, &none, &none, &none, &none,                                 \
  &kp LCTL, &kp LALT, &kp LGUI, &kp LSFT, &none,                          \
  &none, &kp C_PREV, &kp C_VOL_DN, &kp C_VOL_UP, &kp C_NEXT,              \
  &none, &kp RALT, &to 9, &to 6, &none,                                   \
  &none, &none, &none, &none, &none,                                      \
  &none, &none, &none, &none, &none,                                      \
  &kp C_STOP, &kp C_PLAY_PAUSE, &kp C_MUTE, &none, &none,                 \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_NUM \
  &kp LBKT, &kp N7, &kp N8, &kp N9, &kp RBKT,                             \
  &kp MINUS, &to 0, &to 1, &to 2, &bootloader,                            \
  &kp SEMI, &kp N4, &kp N5, &kp N6, &kp EQUAL,                            \
  &none, &kp LSFT, &kp LGUI, &kp LALT, &kp LCTL,                          \
  &kp GRAVE, &kp N1, &kp N2, &kp N3, &kp BSLH,                            \
  &none, &to 7, &to 4, &kp RALT, &none,                                   \
  &none, &none, &kp DOT, &kp N0, &kp MINUS,                               \
  &none, &none, &none, &none, &none,                                      \
  &none, &none, &none, &none, &none,                                      \
  &none, &kp C_MUTE, &mkp MB3, &none, &ind_bat,                           \
  &ind_con, &none, &none, &none                                           

#define MIRYOKU_LAYER_SYM \
  &kp LBRC, &kp LS(N7), &kp LS(N8), &kp LS(N9), &kp RBRC,                 \
  &kp LS(MINUS), &to 0, &to 1, &to 2, &bootloader,                        \
  &kp LS(SEMI), &kp LS(N4), &kp LS(N5), &kp LS(N6), &kp LS(EQUAL),        \
  &none, &kp LSFT, &kp LGUI, &kp LALT, &kp LCTL,                          \
  &kp LS(GRAVE), &kp LS(N1), &kp LS(N2), &kp LS(N3), &kp LS(BSLH),        \
  &none, &to 8, &to 5, &kp RALT, &none,                                   \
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
  &none, &to 9, &to 6, &kp RALT, &none,                                   \
  &none, &none, &kp K_APP, &kp SPACE, &kp TAB,                            \
  &none, &none, &none, &none, &none,                                      \
  &none, &none, &bt BT_SEL 0, &none, &bt BT_SEL 1,                        \
  &none, &kp C_MUTE, &mkp MB3, &bt BT_SEL 2, &ind_bat,                    \
  &ind_con, &none, &none, &none                                           
