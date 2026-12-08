# AERIE V — stackable learning treehouse

Three furnished rooms stack like bento boxes above a bark-textured stump. Each room's floor, walls and major furnishings form **one printed part**. A continuous teardrop plan narrows toward the elevator; a thicker airfoil-profile, triangular-panel canopy takes its cue from Budapest’s Bálna. Lift off the roof and room modules to see the interiors. A manual elevator serves ground and all three floors; there are no ramps, screws or required glued joints.

The assembly is **173 × 246.5 × 405.3 mm**, within the 406.4 mm (16-inch) cube. Every individual STL axis is below 175 mm; the maximum is **174 mm**. Print **11 pieces**: stump, three room trays, roof, three elevator tower sections, elevator car, rear cap and one removable stop pin. The fit coupon is optional and extra. Alignment pegs and tray sockets are integral, so no separate floor-joint pins are needed.

## Four presentation views

**Dimensioned design sheet:** [PNG for slides](presentation/dimensioned_design.png) · [scalable SVG](presentation/dimensioned_design.svg). This single supplemental sheet shows the proposed full-size building, all three floor plans, and proposed materials. Its dimensions use whole feet and inches, converted at the established 1:24 model scale. The overall concept is **13 ft 7 in wide × 19 ft 5 in deep × 31 ft 11 in high**, rounded to the nearest inch. See [scale and material notes](docs/full-size-design.md). The four photoreal views and their R-number callouts are retained.

- [Exterior](presentation/exterior.png): the futuristic three-story structure and elevator.
- [Floor 1](presentation/floor_1.png): welcome, independent study, feedback and quiet space.
- [Floor 2](presentation/floor_2.png): individual and collaborative learning, science and demonstrations.
- [Floor 3](presentation/floor_3.png): making, robotics, teamwork and storage.

All **R01–R18 numbers appear in the floor-image callouts**, with five callouts on Floor 1 and four each on Floors 2 and 3. The [requirements matrix](docs/requirements-matrix.md) ties them to the supplied table. These are four assets for the user's own slides; no deck or separate close-up series is included.

## Model and image agreement

The [canonical layout](interiors/layout.json) controls furniture positions and the room geometry. The four final images are photorealistic ImageGen edits guided by CAD references and the canonical furniture layout. Major furnishings, room outlines and supports were visually reviewed against the model. The CAD files remain authoritative for exact geometry; generated imagery can contain small visual deviations. The floor views clip walls for visibility; the printed rooms have full-height walls. The images retain the modeled table positions and T-frame support arrangement. Small props and route markings are rendering details omitted from the printed geometry. No people are printed.

Desks have connected tabletop-to-leg-to-foot supports, not floating tops or disconnected mounts. Their printed heights are fixed. Full-size height adjustment, acoustic treatment, lighting controls and non-slip performance are design intentions, not working miniature mechanisms or certified material properties. Tutoring, transport, outreach, feedback and activity schedules are proposed **program commitments**, not services established by the model.

## Printing and assembly

Use the [assembly guide](model/ASSEMBLY.md) for quantities, orientations, fit clearances and removable joints. Import at **100% scale in millimetres**. Print the fit coupon before the complete set and inspect the slicer preview for localized tabletop or opening supports. Fused furniture reduces assembly count but does not make the rooms support-free. The [furniture printability audit](docs/furniture-printability.md) checked all 13 furnishings, including 7 tables. Their 40–48 mm underside spans need localized removable supports. Clean and deburr locating pegs, sockets and elevator guides; do not force a tight fit.

The elevator is manually slid and supported by the removable stop pin. Its rear/side cap avoids a front crossbar through the occupied path. The tower and room modules locate through integral pegs and gravity-seated joints. Support the base components when handling the assembly; the stack is deliberately separable.

## Validation and source

The [change and validation report](docs/validation-report.md) records the completed architecture checks and the status of furnishing checks. The old elevator cap failed a **32 × 48 × 65 mm occupied-volume test**; v5 raises the cap and removes its front bar. Both the bare cab and occupied gauge pass the recorded full-travel architecture sweep, including rail seams, and the gauge passes the three room-entry checks. No physical print, strength, wear or full-building accessibility certification is claimed.

- [CAD generator](cad/build_model.py) and [model manifest](model/manifest.json)
- [Interior layout](interiors/layout.json)
- [Original design-goals table](docs/design-goals-source.tsv), [machine-readable requirements](docs/requirements.json), and [R-number callout plan](docs/presentation-callouts.json)

The editable source generates mesh CAD. Individual STLs are for printing; assembly GLBs are viewing references.

Download the [11-piece print pack](AERIE_V_print_pack.zip) and [presentation images plus dimensioned sheet](AERIE_V_presentation_images.zip).

To rebuild: install `requirements.txt`, run `cad/build_model.py`, then `interiors/build_interiors.py`, then `cad/validate_model.py`, `cad/audit_furniture_printability.py` and `cad/package_print.py`. Render with Blender 4.5 using `render/render_scene.py` once per asset (`floor_1`, `floor_2`, `floor_3`, `exterior`), then run `render/add_callouts.py`. The label script uses Windows Segoe UI; adjust its font paths on other systems. See [rendering notes](render/README.md).

See the [teardrop revision notes](docs/teardrop-revision.md) for the sketch, Bálna reference, changed furniture layout and printable roof treatment.

The seven desks follow true offsets of the wall contour, with four former stations combined into shared functions to free the central approach. See [desk entry/exit checks](docs/desk-access.md). The thicker canopy is approximately 33.3 mm high; the stump is lowered to 60 mm so all three room heights stay unchanged within the 16-inch limit.
