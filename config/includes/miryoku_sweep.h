// 34-key Ferris/Sweep transform with the comfortable Esc-first thumb variant:
// Esc/Space on the left, Enter/Backspace on the right, and no thumb chords.
// The Axx arguments are Cornix-only cells in the shared generated layer macros.

#pragma once

#if !defined(MIRYOKU_LAYOUTMAPPING_SWEEP)

#define MIRYOKU_LAYOUTMAPPING_SWEEP( \
     K00, K01, K02, K03, K04,      K05, K06, K07, K08, K09, \
     K10, K11, K12, K13, K14,      K15, K16, K17, K18, K19, \
     K20, K21, K22, K23, K24,      K25, K26, K27, K28, K29, \
     N30, N31, K32, K33, K34,      K35, K36, K37, N38, N39, \
     A00, A01, A02, A03, A04,      A05, A06, A07, A08, A09, \
     A10, A11, A12, A13 \
) \
K00 K01 K02 K03 K04    K05 K06 K07 K08 K09 \
K10 K11 K12 K13 K14    K15 K16 K17 K18 K19 \
K20 K21 K22 K23 K24    K25 K26 K27 K28 K29 \
               K32 K33    K35 K36

#endif

#define MIRYOKU_MAPPING MIRYOKU_LAYOUTMAPPING_SWEEP
