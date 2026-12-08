# AERIE V — three stackable learning rooms

Three furnished room modules form the treehouse: **F1 welcome and independent study, F2 collaborative learning, F3 makerspace/workshop**. Each room is a fused printed part including its floor, walls and major furnishings. A separate roof lifts off, and the room modules separate vertically for viewing and transport. The elevator serves ground and all three floors. There are no ramps, required screws or glued joints.

The requirements remain the user's 18 column-F design solutions, recorded in [the source table](design-goals-source.tsv) and [traceability matrix](requirements-matrix.md). Furniture anchors are controlled by `../interiors/layout.json`. The south elevator remains the bottom of north-up floor overviews. Desks need visible connected tabletop-to-support-to-foot geometry and clear approaches; the printed desks have fixed heights, while adjustable-height full-size furniture remains a proposed design feature.

The desk construction uses two floor-supported T-frames, 4 mm square uprights, 4 mm wide feet, and 3 mm thick birch-look tops. Front widths are at least 44 mm. The completed knee-clearance check uses 32 mm wide × 20.5 mm deep × 28.5 mm high; results are in the validation record. Front orientations are explicit in the layout: west/east learning and maker desks face the central aisle, and the Floor 1 desks face inward and share study/welcome functions. There are no floating or wall-mounted desks. The visual palette is light birch, off-white powder-coated frames and room edges, gray flooring/storage and muted blue-gray acoustic panels.

The exterior should read as one futuristic treehouse: repeat the teardrop perimeter, curved wall openings, continuous floor bands and triangular roof-panel pattern, with the textured stump providing a natural foundation. Images must use the final CAD geometry and not invent extra doors, windows, partitions, furniture or support pieces.

The frozen design envelope is **173 × 246.5 × 405.3 mm**, with walking surfaces at z=65, 169 and 273 mm. Room interior envelope bounds are x/y=±79 mm, with a curved teardrop boundary rather than a square. Furniture footprints fit inside that boundary. Each fused room tray is **168 × 174 × 106 mm**, including its floor, walls and locating ridge. The sectional elevator tower uses flat bed-facing bases and integral pegs; actual section bounds and seams are listed in the model manifest. Its rear/side-only cap occupies z=375–380 without a front transverse crossbar. These are design dimensions; validation outcomes are recorded separately.

## Four presentation assets

Only four final images are included: [exterior](../presentation/exterior.png), [floor 1](../presentation/floor_1.png), [floor 2](../presentation/floor_2.png) and [floor 3](../presentation/floor_3.png). The user will place them into their own slides. There is no separate close-up series or slide deck. Final image style is controlled by the user's current direction; geometry and room layout remain invariant across all four views.

Every floor image must show the relevant **R-number in its callout**, not just a descriptive label. The [callout plan](presentation-callouts.json) uses five callouts on Floor 1 and four each on Floors 2 and 3, covering all 18 requirements exactly once across those views. Leader targets are canonical furniture IDs, so labels remain tied to actual modeled fixtures.

## What belongs to the print and the program

Large furniture, walls, room openings, privacy-partition footprint and elevator connections belong to the model. Small wall graphics, tabletop props, lamp controls and detailed mechanisms may be omitted from the print. Image callouts explain these motifs without requiring fragile tiny parts.

Tutoring, transportation, outreach, inclusive activity delivery, constructive feedback, flexible pacing, visiting professionals and team-role rotation are **proposed operating commitments**. An empty room, a schedule graphic or a printed workbench does not prove those services exist. Acoustic performance, non-slip performance and full-size accessibility also require independent design and testing beyond the display model.

The final [validation record](validation-report.md) distinguishes measured geometry and reported mesh/movement checks from untested physical fit, strength and wear. In particular, the elevator must be checked with a passenger-sized occupied volume, not merely the bare cab.
