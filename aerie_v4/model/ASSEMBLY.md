# AERIE IV — printing and removable assembly

All dimensions are millimetres. Import at **100% scale in mm**. The model has three hollow, removable rooms and one manually operated elevator serving every floor. There are no ramps, screws, or required glued joints.

## Exactly what to print

| Parts | Quantity | Purpose |
|---|---:|---|
| 01 hollow bark stump | 1 | Integral lower-floor alignment pegs |
| 02, 04, 06 floor plates | 1 each | Floors 1, 2 and 3, including elevator thresholds |
| 03, 05, 07 wall rings | 1 each | Three identical removable room shells |
| 08 solar roof | 1 | Removable top roof |
| 09, 10, 11 elevator tower sections | 1 each | Lower, middle and upper guide structure |
| 12 elevator car | 1 | Manually sliding platform |
| 13 elevator cap | 1 | Removable top retention cap |
| 19 flush joint pin | **6** | Two tower-to-floor pins on each story |
| 20 elevator stop pin | **1** | Repositionable horizontal support pin |

**Total: 20 printed pieces: 13 main parts plus 7 pins.** File 21 is an optional fit coupon and is not included in that count. Integral stump and tower alignment pegs do not add pieces.

Choose either the blank floor plate or its matching `furnished/F1_furnished_floor.stl`, `F2_furnished_floor.stl`, or `F3_furnished_floor.stl` replacement. **Do not print both versions for the same story.** Furnishings are fused to their replacement floors, so they add no assembly pieces. They retain the canonical positions used in the interior images. Wall graphics, instruments and small decorative objects are intentionally omitted from the print.

## Verified dimensions and fits

- Assembled envelope: **168 × 244 × 393 mm**, inside the requested 406.4 mm (16 inch) cube.
- Largest STL axis: **174 mm**, strictly below the 175 mm limit. Floors include a short integral elevator threshold, making them 168 × 174 mm in plan.
- Walking surfaces: z=80, 184 and 288 mm. Room wall shoulders are 99 mm above each floor; their 2 mm top ridges enter the next floor or roof without increasing story pitch.
- Flush pins: 3.8 mm shafts in 4.3 mm holes; 6 mm heads in 6.5 mm recesses. Total pin length 5 mm.
- Integral tower pegs: 4.8 mm diameter in 5.3 mm sockets. Stump pegs: 3.8 mm diameter in 4.3 mm floor holes.
- Wall-to-floor upper lips: nominal 0.35 mm clearance per side. Wall-top ridges are 1.8 mm thick inside 2.5 mm-wide grooves, also nominally 0.35 mm per side. Ridges are 2 mm tall; receiver depth is 2.25 mm.
- Elevator rail-to-guide running clearance: nominally **0.5 mm per side**. Open-sided C guides let the car pass the tower's fixed rail-support stems and both tower seams.

Clearances are starting values for a calibrated FDM printer, not a guarantee of fit on every machine. Print the optional coupon and one removable pin first. Clean mating surfaces and lightly deburr or sand as needed. Do not force a tight pin or cab guide.

## Print orientation and supports

Suggested starting point: PLA, 0.4 mm nozzle, 0.16–0.20 mm layers, three perimeters, and 15–20% infill. The hollow trunk and open wall interiors are already modeled; do not fill them as solid objects. Check the slicer's bridge and support preview before printing.

| Part family | Orientation | Support guidance |
|---|---|---|
| Stump | Broad base on bed, pegs upward | Gradually tapered interior avoids an abrupt unsupported crown. No internal support is intended. |
| Blank floors | **Flat underside on bed**, upper registration lip upward | Floors 2 and 3 use recessed underside grooves, not downward collars. Their narrow 2.5 mm groove ceilings and small lap pockets are short bridges; broad support beneath the floor center is unnecessary. |
| Furnished floors | Same flat underside on bed; furniture upright | Use localized removable supports beneath cantilevered or wide desktops if your printer cannot bridge them. Small desks use rear supports; larger benches have legs. Blank floors avoid these furniture overhangs. |
| Wall rings | Upright, door opening at bed | Chamfered window heads reduce top bridges to 16 mm; doorway top bridge is 34 mm. Use localized lintel support if your bridge test requires it. The 1 mm cornice projection is small. |
| Roof | **Flat underside on bed**, solar detail upward | Underside receiving groove is recessed and only 2.5 mm wide. No projecting bottom collar or large floating central panel. |
| Tower sections | Upright, integral pegs upward | Floor support arms have 45-degree undersides. Back openings have angled upper corners and a short top bridge; use localized support only if needed. A brim can help tall sections, subject to bed clearance. |
| Elevator car | Deck underside on bed, C guides upward | Guide slots and open car are vertical; no roof bridge. Keep support material out of the sliding guide surfaces. |
| Elevator cap | Flat underside on bed | Single shallow part; peg sockets are vertical. |
| Flush pins | Shaft end on bed, head upward | Print all six together; 1.1 mm radial head overhang is small. A tiny brim is optional if adhesion is poor. |
| Long elevator stop pin | **D-shaped flat shaft face on bed**, long axis horizontal | Exported orientation is already appropriate. Do not stand the long thin shaft vertically. |

No physical print or repeated-assembly test has been performed. The geometric checks in `validation.json` are not a slicer or strength certification.

## Assembly

1. Place the stump and bottom tower section on a level surface, with the tower on the **south/elevator side** of the house. The tower's integral support arms point toward the room.
2. Lower floor 1 onto the stump's four integral pegs and the tower's two support-arm tongues. The broad underside rests on the stump; the tongues enter shallow pockets near the floor's south edge. The short center threshold faces the elevator car opening.
3. Insert two flush pins from above at the floor's south edge, one on either side of the doorway. These pins join the floor to the support arms. Their heads sit flush. Install the wall **after** the pins because the wall partly covers their access area.
4. Seat wall 1 around the floor's upper lip, with its single doorway facing south. The wall lifts off; it is not a snap lock.
5. Fit the middle tower section over the bottom section's two integral registration pegs. Align and deburr the rail seams. Lower floor 2 over wall 1's narrow top ridge and onto the middle tower arms, then insert its two flush pins. The floor's underside groove receives the ridge; the wall's wider shoulder carries the vertical load. Add wall 2.
6. Repeat with the upper tower section, floor 3, its two pins, and wall 3. Add the lift-off roof: its underside groove receives wall 3's top ridge.
7. Leave the elevator cap off. Lower the car onto both guide rails from above, with its open side facing the room thresholds. The openings in its C guides face outward toward the rail-support stems. Slide the car carefully across each seam, cleaning any print burrs if necessary.
8. Fit the top cap over the upper tower's integral pegs. Hold the car at the chosen floor and insert the long horizontal stop pin through the aligned rail holes. The car deck should meet the room threshold at the same elevation.

The tower is deliberately supported by the three pinned floors. Assemble the complete structure before moving the car repeatedly or handling the model.

## Operating and taking apart the elevator

The lift is **manual**, not motorized. Hold the cab, withdraw the stop pin, slide the cab to the desired level, and reinsert the pin through both rails. The stop-pin center elevations are 73.55, 177.55 and 281.55 mm; these support car deck bottoms at 75, 179 and 283 mm and walking surfaces at 80, 184 and 288 mm. At ground level the car rests on the level display surface; its 5 mm deck thickness is a model threshold, not a designed real-building accessible entrance.

Remove the cap to slide the cab off the top. Do not pull the car sideways off the guides or lift the assembled treehouse by the elevator cap.

## Disassembly

Work from the top down and support the floor being released. Remove the roof and wall ring to expose the two floor-pin heads. Push each pin upward through its underside hole using a narrow blunt tool, then lift the floor off its tower arms and the lower wall's ridge. Remove that tower section vertically off its integral pegs. Repeat for lower stories. Floor 1 lifts off the stump's pegs.

The broad floor faces and keyed ridges provide alignment without bend-to-release snap hooks. Pins are sliding fits, so no glue or screws should be added. Support the stump and tower base when carrying the model; gravity-seated walls and roof are meant to lift off.

## Validation and editable source

`manifest.json` records every blank part's dimensions, quantity, local STL origin and assembly placement. `validation.json` records independent STL reload checks, pairwise assembly interference checks, cab travel at 1 mm increments over its full range including both tower seams, all six installed floor pins, and all three stop-pin positions. Furnished-floor validation is under `furnished/validation.json`.

`../cad/build_model.py` regenerates the blank architecture. `../cad/validate_model.py` rechecks it. The model is parametric mesh CAD; the GLB is a visual assembly reference, and the separate STLs are for printing. Keep all files at the same scale.
