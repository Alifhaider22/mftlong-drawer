# Mftlong drawer: dimensions from the reference photos

Read from a steel ruler in the 26 photos in `Reference Images/` (2026-12-14).
Ruler zero is the physical end of the ruler (first numbered mark is 1 cm).
Photo readings are good to about **±1–2 mm**. Items marked **(check)** need a caliper before final CAD.

Vendor listing (IMG_0228, Alibaba "F02#"): outside 220 × 145 × 70 mm, inside 210 × 130 × 60 mm.
The measured parts match this: 204 deep housing + drawer front sticking out ≈ 216–220, width 146 with the side rail, height 68.

## 1. Housing (blue)

| Feature | Value (mm) | Source photo |
|---|---|---|
| Depth, side wall body (front post to back) | 195 | IMG_0282 |
| Depth overall, incl. top-plate lip at the front | 204 | IMG_0282 |
| Width, body | 140 | IMG_0285 |
| Width incl. side joining rail (one side only) | 146 | IMG_0285, IMG_0283 |
| Side rail: sticks out | ≈ 5–6 | IMG_0283, IMG_0285 |
| Height overall | 67–68 | IMG_0282, IMG_0284, IMG_0285 |
| Wall / plate thickness | ≈ 2 (check) | IMG_0284 |
| Side windows | 3 per side, ≈ 45 long × 43 high, corner R ≈ 3 | IMG_0279, IMG_0282 |
| Rail above windows / below windows | ≈ 10 / ≈ 12 | IMG_0279, IMG_0280 |
| Posts between windows | ≈ 13 | IMG_0282 |
| Stacking tabs on top | 2 on each end edge, ≈ 11–14 long × 5 wide × 2 high, ≈ 10 in from each side | IMG_0278, IMG_0282, IMG_0283, IMG_0285 |
| Floor | flat, with a shallow raised panel and small slots near the front | IMG_0261, IMG_0277 |
| Outer corners | rounded, R ≈ 3–5 | IMG_0285 |

## 2. Drawer (clear)

| Feature | Value (mm) | Source photo |
|---|---|---|
| Length overall (back to front face) | 216 | IMG_0265 |
| Body width | 134 | IMG_0273, IMG_0264 |
| Front panel width | 139–140 (check) | IMG_0266, IMG_0267, IMG_0270 |
| Height | 64 | IMG_0272 |
| Wall thickness | ≈ 1.5–2 (check) | IMG_0262, IMG_0273 |
| Handle pocket (recessed into the front) | ≈ 77 wide × 30 deep, corner R ≈ 10 | IMG_0270, IMG_0271, IMG_0274, IMG_0275 |
| Divider slots | 3 pairs of ribs on the side walls, centres ≈ 59, 102, 146 from the back face | IMG_0265 |
| Top rim | small outward lip all round, ≈ 1–2 | IMG_0265, IMG_0273 |

## 3. Divider / label plate (clear, loose)

| Feature | Value (mm) | Source photo |
|---|---|---|
| Length | ≈ 135 | IMG_0276 |
| Width | ≥ 30, likely ≈ 55–58 to fit the drawer (check: half is under the ruler) | IMG_0276 |
| Thickness | ≈ 1 | IMG_0276 |

## 4. Second pass on the photos (2026-12-14, for the CAD)

Read from close crops of IMG_0261, 0262, 0276 and 0283:

| Feature | Value (mm) | How |
|---|---|---|
| Right side wall | 2.1 | IMG_0283, end-on at the front |
| Left side wall (holds the joining slot) | 7.7 | IMG_0283 |
| Side rail (right side) | 3.4 proud, about 16 high, runs the full depth | IMG_0283, IMG_0285 |
| Housing inside width | 140 − 2.1 − 7.7 = 130.2 | matches the vendor's 130 |
| Drawer body width | about 129 (rim, IMG_0262) | the 134–139 readings were the wider front panel |
| Divider / label plate | about 135 × ≥ 30 × 1; half of it is under the ruler | IMG_0276 |

The rail is a plain straight guide, not a dovetail (user, 2026-12-14, photos 1.png and 2.png). `DT_ANG` = 0. Its exact shape and whether the other side has a groove are measurement M5.

## 5. Fit check (as modelled)

- Drawer body 129.2 in a 130.2 cavity: 0.5 mm clearance per side (`CLR_SIDE`).
- Drawer 62 high in a 63 cavity: 1 mm at the top (`CLR_TOP`).
- Rail in the slot of the next unit: 0.25 mm per side (`RAIL_CLR`). Tab in the pocket of the unit above: 0.25 mm per side (`TAB_CLR`).
- Divider slot gap: divider + 0.4 mm (`DIV_CLR`).

## 5b. Corrections (2026-12-14, photos 3–9 from the user)
- The housing is open underneath: top plate, back wall, windowed side walls, front crossbar (≈15 × 3), two drawer stops under the top plate.
- Depth: the ruler in photo 4 reads 213 from the inside of the back wall to the top plate's front edge, so 215 overall (side walls 213 + 2 lip). The 204 above was wrong; the drawer (216) now fits.
- Side joint, both sides: a short tab at the top of each front corner (sticks out ≈4, ≈5 wide, ≈6 high; 15 right / 11 left from the front edge) and a plate at each back corner (sticks out ≈5, full height). Left side features sit further forward, so two boxes join side by side. Stacking: boxes just sit on top.
- The "7.7 left wall", side guide, groove and stacking tabs listed above do not exist; the sheet's M1–M6 now cover the real parts.

## 5c. Caliper values and rounds (2026-12-14)
- The user's caliper values (sheet M1–M9, M11) are in the model; see the main sizes in `CLAUDE.md`.
- Rounds and curves read from close-up photos 10–14 (estimates, not measured):

| What | Parameter | Value (mm) |
|---|---|---|
| Blue case outer corners, seen from above | `R_CASE` | 4 |
| Window corners | `R_WIN` | 3 |
| Front bottom bar: middle ahead of its ends | `XB_BOW` | 3 |
| Clear drawer outer corners, seen from above | `R_DR` | 3 |
| Finger pocket ledge and the U cut in the drawer front | `R_HP` | 8 |

- No separate roof lip any more: the roof front is level with the side walls (the sheet's "roof sticks out" was not measured).
- The drawer front rests against the middle of the curved bar: `D_FRONT` = `FP_T + XB_BOW` = 5.

## 5d. Roof top (2026-12-14, photos 15–16 with a ruler)
- Raised centre panel: 9.5 in from the sides, about 13–15 from the front, 6 from the back.
- L-shaped ribs at the 4 panel corners, legs about 12 long, 2 wide.
- Logo plate 76 × 21, 32 from the roof front: MFTLONG letters (about 11 tall, ~54 long), round emblem about 9.5 left of the letters, ® under it. Reads from the front.
- Small round dimple in the middle, about 96 from the front.
- Heights are assumed (panel 0.5, ribs 1.5, logo plate 0.3 + letters 0.4).

## 5e. Front of the case (2026-12-14, photos 17–22)
- The roof and a bottom plate reach about 13 ahead of the side walls; the front of the clear drawer (finger hole) sticks out between them. 13 = left tab measured 13 from the roof edge, which sits at the wall front.
- Both front edges curve forward about 3 in the middle (top photos 15/16; photo 22 from the front).
- Side wall front edges are square; windows start 15.5 behind the wall front.
- Still worth measuring: the roof overhang ahead of the side walls, and the bottom plate depth.

## 5f. Drawer fit at the front (2026-12-14, photos 23–24)
- The drawer front stands on the blue bottom plate; its face is about 3 behind the roof front middle (level with the roof corners).
- The drawer front reaches about 10 ahead of the side wall fronts; the rim is just under the roof (0.5 in the model).
- Stop blocks: the measured 4 is read as from the side wall fronts (from the roof front they would sit inside the drawer front).

## 6. Measure these with a caliper (then change the parameter in Fusion)

| # | Measure | Parameter(s) |
|---|---|---|
| M1 | Housing right wall and back wall thickness | `H_T` |
| M2 | Top plate and bottom plate thickness | `H_TP` |
| M3 | Left wall thickness (the one with the slot) | `H_SLOTWALL` |
| M4 | Window length, height and post width, and the height of the window's bottom edge | `WIN_L`, `WIN_HT`, `WIN_POST`, `WIN_Z0` |
| M5 | Rail: height off the wall, width at the root and at the tip, height of its centre, matching slot on the left wall | `RAIL_D`, `RAIL_H`, `DT_ANG`, `RAIL_ZC` |
| M6 | Top tabs: size, height, distance from the side and front/back faces; the holes underneath | `TAB_L`, `TAB_W`, `TAB_HT`, `TAB_IN_X`, `TAB_IN_Y` |
| M7 | Drawer wall and floor thickness | `D_T` |
| M8 | Drawer front panel: width, height, thickness, gap under it | `FP_W`, `FP_H`, `FP_T`, `FP_Z0` |
| M9 | Finger pocket (open at the bottom of the drawer front, photo 25): height of its top ledge above the drawer floor | `HP_Z0` |
| M10 | Divider: length, height, thickness; slot rib thickness and height off the wall | `DIV_HT`, `DIV_T`, `RIB_T`, `RIB_D` |
| M11 | Overall: housing width, depth, height; drawer length (check the photo values) | `H_W`, `H_D`, `H_H`, `D_FRONT` |


## 5g. Finger pocket orientation (photo 25)
- The pocket in the drawer front opens at the BOTTOM: fingers go in from below. Its rounded top ledge is 36 off the table; above it the front is solid up to the rim.
- Inside the drawer the pocket is a hollow hump on the floor, 71 wide × 32 deep.

## 5h. Back plates swapped (photo 26, user, 2026-12-14)
- Back plate distance from the case back: right (+X) 19, left (−X) 13 (was 13 / 19). Front tabs unchanged (right 18, left 13 from the front).
- So two cases side by side lock: the neighbour's left tab sits in front of our right tab and its left plate behind our right plate.

## 5i. Drawer front rounded (photos 27/28, 2026-12-14)
- The front panel of the clear drawer curves forward like the case front: about 3 in the middle (`FP_BOW` = `XB_BOW`), corners level with the roof corners. Size estimated from the photo, not measured.

## 5j. Back plates from the ruler photos (photos 29/30, 2026-12-14)
- Right (+X): back face about 11 from the case back, about 5 thick (photo 30, and photo 29 right edge).
- Left (−X): almost at the back corner, back face about 5.5 from the case back, about 5 thick (photo 29). Replaces 5h.
- Read from top-view photos, so ±1 mm; a caliper check is still worth doing.

## 5k. Roof centre panel and L ribs (user, 2026-12-14)
- Case back to the back face of the back L ribs (panel back edge): 3 (`RF_INB`, was 6).
- Case back to the front face of the front L ribs: 203.5, so the panel front edge is 16.5 from the roof front (`RF_INF`, was 15.3).

## 5l. Drawer top collar and middle front plate (photos 31–37, user, 2026-12-15)
- Top collar: a lip 2 out from the drawer walls (`COL_OUT`) and 2 thick (`COL_T`), on both sides, the back and the two ends of the front. Collar corners rounded `R_DR + COL_OUT` = 5.
- Front: only the middle, over the finger pocket, is one plate (`FP_W` = `HP_W + 2 D_T` = 75 wide). Its face is level with the collar face and curves forward `FP_BOW` 3; the back face is straight. It runs from the table (`FP_Z0`) to the rim, with no collar on top. The finger pocket U cut leaves a 2 wide leg each side, down to the table: these are the thin "fins" in photos 33/34/37. The front ends beside it are the plain body wall with the collar on top.
- Read as: the measured 141 width and 210 length are over the collar (the drawer has to fit the 141.3 inside of the case). So the body walls are 137 wide and 206 long. Replaces the 140 wide front panel (old `FP_W`, `FP_H`, `FP_T`).
