# Mftlong drawer

## What this is
A stacking parts drawer: a blue housing with a clear pull-out drawer (Alibaba type "F02#",
listed as 220 × 145 × 70 mm outside). The goal is an accurate 3D model, made from photos with a ruler in them.

## Status (2026-12-15)
- Drawer top collar and middle front plate added from photos 31–37 (2026-12-15). The user then rounded the front corners of the case's bottom plate in Fusion (`XB_R` 3.139, now also in the script); saved model is version 14, and the f3d/STEP in `CAD/` are version 14.
- The user's caliper values (M1–M9, M11), the rounds and curves (photos 10–14) and the roof top with the MFTLONG logo (photos 15–16) are in the model; all checks pass.
- **Saved** in Fusion (user asked, 2026-12-14): project "MFTLONG box", document **"Mftlong drawer"** (now version 14), next to the user's older "Model V1".
- Front fixed from photos 17–22: the roof and a front bottom plate reach `H_OV` 13 ahead of the side walls (the drawer front sticks out between them); their front edges curve only `XB_BOW` 3; the side wall front edges are square.
- To change the saved model: activate it, run `reset`, `housing`, `drawer`, `divider` (it clears the document and rebuilds it), check, then save a new version. Test changes first in a `new` document.
- Open points: front tabs of two joined cases overlap 1 mm (snap or measuring error); M10 (divider and grooves), bar width, roof overhang and tab slope size not measured yet.

## Files
```
Mftlong drawer/
├── CLAUDE.md            this write-up
├── .gitignore
├── CAD/
│   ├── Mftlong drawer.f3d    Fusion archive of the saved model (version 14)
│   ├── Mftlong drawer.step   STEP of the same model
│   └── scripts/mftlong_drawer_cad.py   generator: builds the whole Fusion model
├── docs/
│   ├── dimensions.md    all measured sizes, with the photo each came from
│   ├── measurement-sheet.html   caliper sheet M1–M11 (published as an artifact)
│   └── img/             labelled pictures of the Fusion model used by the sheet
└── photos/
    ├── 01-reference/    vendor-listing-F02_IMG_0228.png (Alibaba listing)
    └── 02-with-scale/   25 ruler photos (HEIC), named <part>_<what it shows>_IMG_<n>,
                         part = case / drawer / divider / case-and-drawer
```
Photos 1–25 named in the history below were sent in the chat, not saved in the folder. The IMG numbers in docs/dimensions.md match the file names in photos/02-with-scale/.
Links: measurement sheet artifact https://claude.ai/artifact/2kg5XZvsd13GvFCZR2L4Fq (private). Fusion: project "MFTLONG box" → "Mftlong drawer". Repo: https://github.com/Alifhaider22/mftlong-drawer (private).

## Standing rules
- On the measurement sheet, call the housing the **blue case** and the drawer the **clear drawer** (the user found "housing" vs "drawer" confusing); keep the wording plain.
- Follow `~/.claude/CLAUDE.md` (keep this file up to date, `.gitignore`, folder layout, private GitHub repo when asked).
- For printed snap-in or sliding fits, use the `printed-fits` skill.

## The model (Fusion)
- Built by `CAD/scripts/mftlong_drawer_cad.py`, run through the Fusion MCP one stage per call:
  `new` (new document + 89 parameters) or `reset` (clear the active saved model and reload the parameters), `housing`, `drawer`, `divider` (+ joints, colours), `pair` (test neighbour), `look`, `check`.
  Runner: `exec(open(<script>).read(), g); g['build']('<stage>')`.
- Axes, Z up: X = width, Y = depth (housing front at Y=0, drawer pulls out to −Y), Z = height.
- Housing (grounded): top plate, back wall, two windowed side walls, **open underneath and at the front**;
  front crossbar across the bottom (`XB_W`, `XB_T`); two drawer stops under the top plate near the front (`ST_*`);
  side joint on both sides: a short tab at the top of each front corner (`TB_*`, at the top-plate level) and a tall plate at each back corner (`JN_*`).
  The left (−X) tab is further forward than the right tab, and the left plate (`JN_YBL` 5.5, almost at the corner) is further back than the right plate (`JN_YB` 11) (photos 29/30). So on two boxes side by side the neighbour's left tab sits in front of our right tab and its left plate just behind our right plate (0.5 mm gap): our tab and plate are held between them (gap `JN_GAP`). Boxes stack by just sitting on top (user, 2026-12-14).
- Drawer: slider joint "Drawer slide", rides on the crossbar (`D_Z0` = `XB_T`), stopped by the stops; limit 188.5 mm (a plain number, recomputed by the divider stage).
- Divider: rigid to the drawer in slot `DIV_SLOT`.
- "Housing:2" with rigid joint "Side join" is a second housing placed beside the first to test the side joint.
- Front (photos 17–22): roof plate over the full depth `H_D` 220 with a front edge curved `XB_BOW` 3; side walls and back wall start `H_OV` 13 behind the roof front (windows `WIN_Y0` from the wall front);
  front bottom plate under the drawer front: same curved front edge, straight back edge at `XB_W` 15, 2 thick, front corners rounded `XB_R` 3.139 (user's fillet in Fusion, 2026-12-15).
- Drawer fit (photo 23–24): the drawer front stands on the bottom plate (`FP_Z0` = `XB_T`), so the drawer floor is at `D_Z0` = `XB_T + FP_DROP` = 4 and the rim is 0.5 under the roof (`CLR_TOP`);
  its front face is level with the roof corners, 3 behind the roof front middle (`D_FRONT` = `-XB_BOW`); 0.15 each side, 4.8 behind it.
  Stop blocks 4 behind the side wall fronts (`ST_Y` = `H_OV + 4`), just behind the drawer front; slide travel 188.5 (the back wall is `COL_OUT` inside the back collar).
- Finger pocket (photo 25): open at the BOTTOM of the drawer front, 71 wide (`HP_W`), 32 deep (`HP_D`); its rounded top ledge is 36 off the table (`HP_Z0` = 36 − `D_Z0`, measured from the drawer floor); above it the front is solid to the rim. Inside the drawer it is a hollow hump on the floor (cut before the shell). The U cut in the front panel is upside down (open at the bottom), its top corners rounded `R_HP`.
  Top collar (2026-12-15): a lip `COL_OUT` 2 out and `COL_T` 2 thick at the rim, on the sides, the back and both front ends, corners `R_DR + COL_OUT`. `D_W` 141 and `D_LEN` 210 are over the collar, so the walls are 137 × 206 (`D_WI` = inside width).
  Middle front plate: only over the finger pocket (`FP_W` = `HP_W + 2 D_T` = 75). One 2 mm plate whose face is level with the collar face and curves forward `FP_BOW` (= `XB_BOW`) in the middle; back face straight. It runs from the table (`FP_Z0`) to the rim with no collar, and the U cut leaves a 2 mm leg each side down to the table. The front ends beside it are the body wall with the collar.
  Build order: body box, front plate block, corner fillets, pocket cut (also the U cut), scoop fillet, shell, front plate fill (straight back face), collar ring, collar gap over the plate, collar corner fillets, ribs.
  Only the roof plate corners and the back corners are rounded (`R_CASE`); the wall front edges are square.
- Rounds and curves (from photos 10–14, sizes estimated): case outer corners `R_CASE` 4, window corners `R_WIN` 3,
  drawer outer corners `R_DR` 3, finger pocket ledge and the U cut in the drawer front `R_HP` 8 (the U cut top corners are drawn in its sketch). The separate roof lip is gone (`TB_Y`/`TB_YL` measured from the case front).
- Roof top (photos 15/16, sizes from the photo): raised centre panel (`RF_IN` 9.5 sides, `RF_INF` 16.5 front, `RF_INB` 3 back (user, 2026-12-14), `RF_STEP` 0.5),
  4 L ribs at its corners (`LC_L` 12, `LC_W` 2, `LC_H` 1.5; the front ones sit just behind the front bar of a case stacked on top),
  logo plate `LOGO_W` 76 × `LOGO_H` 21 at `LOGO_Y` 32 from the front, raised `LOGO_T` 0.3, with raised (`LOGO_REL` 0.4) MFTLONG letters (Times New Roman bold, `LOGO_TXT` 7), emblem ring `LOGO_EMB` 9.5 and ®, reading from the front;
  dimple `GATE_D` 4 at `GATE_Y` 96. The emblem is a plain ring (the real bird mark is not modelled). Case height over the ribs is 73.
- The `pair` stage (second case + "Side join") is a test only: run it, check, then delete Housing:2/3, the joint and the "Join points" sketch (the joint fails when H_W or JN_OUT change). The saved model has only Housing, Drawer, Divider.
- Sketch dimensions run from a fixed anchor point about 1000 mm away (one per dimension), never from the origin: an origin distance can flip sides when a value passes through zero. `rect()` adds square-corner rules itself (Fusion adds none with deferred compute).
- Checks (2026-12-15, new document): 0 unhealthy; no interference closed or 50/100/150/188.5 mm out; drawer 2 mm past the stops hits them (positive control);
  stacking: a case and drawer on the roof clear the ribs and logo (controls: ribs 2.5 high, or front ribs under the bar, both hit);
  20 flex tests (incl. R_CASE, R_WIN, XB_BOW, R_DR, R_HP, FP_BOW, COL_OUT, COL_T) restore every volume; positive control: drawer front pushed back onto the case front hits the curved bar (464 mm³), then restores; two joined housings do not touch, and `JN_CLR` = −0.5 makes them collide (positive control).

## Main sizes (mm), measured 2026-12-14
- Blue case: 146 wide (156 over the tabs) × 220 deep (+2 roof overhang) × 71.5 high; walls right 2.5, left 2.2, back 2.2; roof 2.
- Front bottom bar 2 thick (15 wide, photo). Windows 47 × 48, strip 14.5, 11.7 off the table, first 15.5 from the front.
- Side joint, both sides, from the table up to 68: front tab 5 out (right 7 wide with a slope, left 6), 18 / 13 from the roof edge; back plate 5 out × 5 thick, 11 (right) / 5.5 (left) from the back (photos 29/30, ruler top view).
- Stop blocks 11 × 3 × 4, centres 38 from the middle, 4 from the front.
- Clear drawer: 210 long × 141 wide over the collar (walls 206 × 137) × 65 high, walls 2; collar 2 out × 2 thick; middle front plate 75 wide × 2, from the table to the rim; finger pocket 71 wide, 32 deep, open at the bottom, its top 36 off the table.
- Rounds (photo estimates): case corners 4, windows 3, drawer corners 3, finger hole 8; front bar bows 3 forward.
- Fit (derived): 0.15 per side (collar to case wall), 0.5 above the drawer, 4.8 behind it when closed; slide travel 188.5.
- Assumed so the measured parts work together: the drawer front rests against the front bar (`D_FRONT` = `FP_T`); the stop blocks catch the drawer's back wall.

## Done
- Read all reference photos and wrote the dimension sheet.
- Built the parametric Fusion model with joints and fits; all checks pass.

## Left / next steps
1. The user measures M1–M11 (`docs/dimensions.md` section 6) and sends the values; put them into the parameters, re-run `check`.
2. Fusion document saved as "Mftlong drawer" (done 2026-12-14).
3. Photos moved to `photos/` with names that say what each shows (done 2026-12-14).
4. Optional detail: window corner fillets, outer edge rounds.
5. STEP and f3d exported to `CAD/` (2026-12-15, version 14); re-export after each saved change.

## History
- 2026-12-15: user added a fillet on the front corners of the case's bottom plate (radius 3.139, Fusion "Fillet3"), saved as version 14. Added to the script as `XB_R` ("Bottom plate corners", 91 parameters); a new-document build gives the same Housing volume (146250.8 mm³). f3d and STEP exported from version 14 and pushed.
- 2026-12-15: user: the drawer has a top collar (2 out, 2 thick) on the sides, the back and the front ends, and the front plate was wrong (photos 31–37 + vendor picture). Added `COL_OUT`, `COL_T`, `D_WI`; the front is now one 2 mm plate only over the finger pocket (`FP_W` = 75), level with the collar face, curved, from the table to the rim; `FP_T`, `FP_H` removed (90 parameters). Assumed 141/210 are over the collar. Drawer volume 173995 → 153473 mm³. New document: all checks pass (20 flex tests, controls collide). Rebuilt into the saved model, saved as version 9.
- 2026-12-14: f3d and STEP exports (version 8) added to `CAD/` and pushed.
- 2026-12-14: user's Fusion measurements (screenshots 31/32): case back to the back L ribs 6 → 3 (`RF_INB`), case back to the front L rib front face 204.7 → 203.5 (`RF_INF` 15.3 → 16.5, a plain number now). Stacking still clean. All checks pass. Saved as version 8.
- 2026-12-14: photos 29/30 ("both backside rails not correct"): back plates read from the ruler photos: right back face 11, left 5.5 from the case back (were 19 / 13), both 5 thick; left still behind right (0.5 gap, the cases lock). At 19 the right plate had overlapped the last window; now clear (Housing 146201.6 → 146143.5). All checks and the side-by-side test pass. Saved as version 7.
- 2026-12-14: photos 27/28: the drawer front panel is rounded like the case front: its front face curves forward `FP_BOW` (= `XB_BOW`, 3) in the middle, corners where they were (level with the roof corners), back face straight; the middle now sits level with the roof front middle. `bowed_outline()` takes the corners and middle as arguments. 89 parameters; Drawer volume 162347 → 173995 mm³. All checks pass (new flex FP_BOW → 5). Saved as version 6.
- 2026-12-14: photo 26 (user's top view): the back plates swapped sides: right 19, left 13 from the back (`JN_YB`/`JN_YBL`); the front tabs stay (right 18, left 13 from the front). Two cases side by side: plates 1 mm apart, only the known 1 mm tab overlap (340 mm³). All checks pass. Saved as version 5.
- 2026-12-14: user: "restructure the directory, create a repo and push": `Reference Images/` → `photos/01-reference/` + `photos/02-with-scale/` with descriptive names; private GitHub repo created and pushed (URL in Links).
- 2026-12-14: photo 25 ("orientation wrong"): the finger pocket was upside down (a U notch from the rim down). Now it opens at the bottom of the drawer front, ledge 36 off the table, hollow hump inside; `HP_TOP` and the wall trim removed (88 parameters). Drawer volume 166245 → 162347 mm³. All checks pass. Saved as version 4.
- 2026-12-14: photos 23–24 (fit): drawer front stands on the bottom plate and sits 3 behind the roof front middle; drawer floor 4 off the table, 0.5 under the roof; stop blocks moved 4 behind the wall fronts (4 from the roof front would cut through the drawer front); finger hole walls tied to the drawer rim. All checks pass (new controls: front 1 mm into the plate, stops at 4 from the roof front). Saved as version 3.
- 2026-12-14: photos 17–22: roof and front bottom plate reach 13 ahead of the side walls, front edges curve only 3 (a first try with a 13 mm bow was "too curved"), wall fronts square, bar ends flush with the walls (fixes the odd corner). Checks, stacking and side-by-side pass. Rebuilt into the saved "Mftlong drawer" with the new `reset` stage and saved as version 2.
- 2026-12-14: photos 15–16 (roof top): raised centre panel, 4 L ribs, MFTLONG logo plate with letters, emblem and ®, dimple; stacking test added to `check`.
  User: close the extra models and save one: saved "Mftlong drawer" in project "MFTLONG box", closed the 19 other documents (incl. "Model V1", unsaved changes discarded; its version 1 stays in the project).
- 2026-12-14: user: "no fillet or curve used" (close-ups 10–14). Added R_CASE, R_WIN, XB_BOW (curved front bar), R_DR, R_HP (scoop + U cut); H_LIP removed; D_FRONT = FP_T + XB_BOW.
  Found and fixed two old sketch bugs while testing: origin dimensions could flip a point through zero (now far anchors), rectangles had no square-corner rules. All checks pass; sheet pictures retaken and the sheet republished.
- 2026-12-14: user's measurements applied (sheet M1–M9, M11). Case width 146 = 156 measured over the tabs; tabs and plates go down to the table (user: "D and K are the same"); separate wall thicknesses (H_TR, H_TL, H_TB); right tab slope as a chamfer; finger hole wall trim. New document, check stage all pass; positive controls: full-height finger hole walls hit the stops, left plate moved onto the right plate collides. Two cases side by side: front tabs overlap 1 mm (340 mm³) = measured values. Sheet pictures retaken from the new model.
- 2026-12-14: sheet: "blue case" / "clear drawer" names everywhere, overview picture of both (drawer half out), case drawn blue in every drawing, card titles start with the part; M3 rewritten (the blue bar under the drawer: width, thickness, does the drawer sit on it, gap only if not).
- 2026-12-14: user asked for simpler words: sheet rewritten in plain language (roof, front bottom bar, stop block, finger hole, groove…), caliper parts explained, "Names of the parts" section with 4 labelled Fusion model pictures (docs/img/).
- 2026-12-14: sheet: every card got a small drawing with lettered dimension arrows (arrow A = box A), face to face.
- 2026-12-14: user: drawer longer than the housing and the box joint wrong. Ruler in photo 4 gave the housing depth 213 + 2 (was 195 + 9).
  Photos 5–9: tabs at the top of the front corners and plates at the back corners on both sides, offset so boxes join side by side; stacking just sits on top.
  Model rebuilt in a new document and checked; measurement sheet republished (M1–M6 and M11 rewritten, new cross-checks).
- 2026-12-14: user: the housing is open underneath (photos 3–4). Rebuilt with crossbar, stops and side features.
- 2026-12-14: project folder set up; dimensions read from the photos.
- 2026-12-14: measurement sheet published as an artifact.
- 2026-12-14: user: the side rail is a plain guide, not a dovetail. `DT_ANG` set to 0 in Fusion and the script; sheet rewritten: every box names the two faces to measure between, readings are cross-checked (fits, clearances), M5 asks for the guide and whether the other side has a groove.
- 2026-12-14: second pass on the photos (walls, rail, drawer body width); parametric Fusion model built and checked.
