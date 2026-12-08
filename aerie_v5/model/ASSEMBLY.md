# AERIE V — print and assemble

The required set contains **11 pieces**, all printed once. The three room trays include their floors, walls and furniture. The overall assembly is **173 × 246.5 × 405.3 mm**; no STL axis exceeds **174 mm**. Import at 100% scale in millimetres.

## Print list

| Part | Quantity |
|---|---:|
| Hollow bark stump | 1 |
| Furnished room trays F1, F2, F3 | 1 each |
| Solar-pattern roof | 1 |
| Elevator tower sections 1, 2, 3 | 1 each |
| Elevator car | 1 |
| Elevator rear cap | 1 |
| Elevator stop pin | 1 |

The optional fit coupon is extra. Plain trays are alternatives, not additional assembly pieces. Do not print both a plain and furnished tray for the same floor.

## Orientation and supports

Use a calibrated FDM printer; 0.2 mm layers and a 0.4 mm nozzle are reasonable starting settings. Confirm wall counts, bridging, cooling and support access in your slicer. No physical print test has been performed.

- **Room trays:** flat floor underside on the bed, open room upward. The 3 mm walls and integral T-frame feet rise from the floor. Use localized supports beneath tabletops, upper support beams and any lintels your printer cannot bridge reliably. Remove supports through the open top and windows before stacking. Combining walls with floors reduces assembly work, but makes support removal less convenient than separate shells.
- **Stump:** broad root end on the bed, pegs upward. Its hollow interior tapers gradually toward the crown.
- **Tower sections:** exported flat lower face on the bed, rails vertical. The section pitches are 104, 104 and 167 mm, keeping the angled support arms above the print bed. Pegs add 5 mm to each section's height. Deburr rail seams and keep support material out of the C-guide running surfaces. The back apertures have short bridges; inspect them in the slicer.
- **Roof and cap:** flat underside on the bed. The roof has a recessed receiver rather than a projecting underside collar.
- **Car:** deck underside on the bed, open top upward. C-guides remain vertical.
- **Stop pin:** D-shaped flat shaft face on the bed, long axis horizontal, as exported. Do not print this thin shaft standing vertically.

Nominal clearances: 0.5 mm diametral clearance for locating pegs, 0.5 mm per side at the lift guides, and approximately 0.48 mm minimum per side for the tray registration ridge. Print the optional coupon first. These are sliding locating fits, not force-fit snap hooks.

## Stack the model

1. Place the stump and lowest elevator tower on a flat surface. The tower sits south of the rooms, with its support arms pointing toward them.
2. Lower room 1 onto the stump's four integral pegs and the two tower-arm pegs. Its south doorway and threshold face the car. The room underside has recessed pockets for the support tongues and blind peg sockets.
3. Seat tower section 2 over section 1's two integral pegs. Lower room 2 onto room 1's top ridge and the next tower support arms. The ridge enters a shallow underside groove; the broader wall shoulder carries the weight.
4. Fit tower section 3, then room 3 in the same way. Add the lift-off roof. Each tray lifts vertically; there are no separate floor screws or six small floor pins.
5. Leave the rear cap off. Lower the car onto the two rails from above, with its open side facing the room thresholds. The C-guide openings face outward toward the rail support stems.
6. Slide the car gently through both seams, removing burrs if needed. Seat the rear cap over the upper tower pegs. Its two separate outer keepers retain the guides while leaving the occupied centre clear.

## Operate and disassemble

Hold the car, withdraw the stop pin, slide to the desired floor, then reinsert the pin through both rails. Walking surfaces are at 65, 169 and 273 mm. At ground level, the 5 mm car deck rests on the display surface; this miniature threshold is not a full-size accessible-entry design.

For disassembly, remove the cap and slide the car off the rails. Lift off the roof, then remove each room and matching tower section from the top down. Hold the lower stack while lifting. Gravity-seated joints intentionally come apart; carry the model by supporting the stump and tower base together, never by the roof or cap.

## What changed at the top landing

The previous cap was only 24 mm above the top-floor surface and intersected the occupied test volume. The new cap is at 375–380 mm, with its underside 102 mm above that floor. The front crossbar is removed. The 32 × 48 × 65 mm occupied envelope passes the recorded lift travel and entry tests, including the furnished rooms. See `validation.json` for the measured scope and results.

The horizontal bands visible on the tower's outer rear face remain structural. They sit behind the car: the rear frame is at y = −157 to −154 mm, while the tested passenger footprint starts at y = −144 mm. They do not cross its travel volume. The removed obstruction was the old cap's transverse bar across the guides, not those rear frame bands.

The cutaway presentation views clip walls only for visibility. The printable trays have full-height walls. Printed desk heights are fixed; full-size adjustment is a design intention.
