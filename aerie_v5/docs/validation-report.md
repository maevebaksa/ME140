# AERIE V — change and validation record

## What this revision addresses

The model has been rebuilt as three fused, stackable room modules with a separate stump, roof and sectional elevator. The floor, walls and major furnishings of each story belong to one printable part. Gravity-seated locating joints and integral registration pegs replace the six separate floor pins. Desk construction uses visible, continuous tabletop-to-leg-to-foot supports. The exterior receives a consistent futuristic architectural treatment while keeping the bark-textured stump.

## Elevator audit

A successful bare-car sweep does **not** establish that a passenger-sized volume can travel safely. The audit used the actual v4 assembled cap mesh: its underside was z=312 above the top walking surface at z=288, leaving **24 mm**. It intersected the **32 × 48 × 65 mm** occupied-volume gauge by **960 mm³**, even though the bare cab cleared. The old arrangement therefore failed the occupied-volume check.

The v5 cap has been raised to **z=375–380** and its front transverse bar removed. Its underside is **102 mm above the top walking surface**, or **37 mm above the occupied gauge's top at z=338**. This 37 mm value is an elevation margin, not a claim of the minimum distance to every tower component. The cap has **zero solid overlap with the occupied plan extrusion** and zero intersection with the parked top-floor gauge.

Rear structural bands remain visible from outside. They are behind the car, at y=−157 to−154 mm; the tested passenger footprint begins at y=−144 mm. Their presence in the exterior image does not mean a bar spans the passenger route. The collision test uses the solids and occupied envelope, not visual line-of-sight alone.

## Architecture checks completed

The [model validation output](../model/validation.json) records no failures in these checks:

- Twelve STL designs reloaded: eleven required parts plus an optional coupon, each watertight, positive-volume, one connected solid, and strictly below 175 mm on every axis.
- All ten major assembled parts checked pairwise for volumetric interference; the loose stop pin is tested separately.
- Bare cab **and occupied gauge** swept over the full **0–268 mm deck-bottom travel at 1 mm intervals**. Both rail seams, at z=104 and 208, additionally checked at 0.5 mm intervals while the guides straddle them.
- The **32 × 48 × 65 mm** gauge swept from the parked cab through each threshold and south doorway at **2 mm intervals**. This architecture check is separate from furnished-room clearance.
- The sole stop pin checked at all three room stops, with car walking surfaces flush to the thresholds.
- All tower bases are flat printing datums, with their 45-degree support arms above those bases. Nominal section pitches are 104, 104 and 167 mm; pegs and support features are included in the separate STL bounds.

Doorway headroom probes admitted **22.75 mm additional height above the 65 mm gauge** on all three stories; the first collision occurred at an additional 23 mm, using 0.25 mm probe increments. This applies to the tested route and gauge, not every possible occupant or entry trajectory.

The manifest measures **173 × 246.5 × 405.3 mm overall**, with **174 mm** as the largest individual part axis. Required assembly count is **11**, excluding the optional coupon. Nominal rail running clearance is 0.5 mm per side, peg clearance is 0.5 mm diametrally, and tray registration clearance is approximately 0.48 mm minimum per side.

## Furnishing checks

The [furnished validation](../model/furnished/validation.json) records three watertight, connected room trays, each 168 × 174 × 106 mm, with no structural intersections. All seven tables have two floor-supported T frames, connected tops and zero collision with the stated 32 × 20.5 × 28.5 mm knee-space block. The central route was also checked with the recorded footprint gauge.

The final architecture validation was rerun after the furnished assembly existed. It records `furnished_occupied_entry_tested: true`: the full 32 × 48 × 65 mm occupied gauge passes the entrance sweep into each furnished room, in addition to the empty-room and full-lift-travel tests. These sampled checks do not establish every possible furniture approach or wheelchair turning manoeuvre.

## Limits

No physical print, load test, repeated-assembly test or real-building accessibility certification is claimed. Mesh and sampled motion tests do not prove slicer performance, strength, fit on every printer, universal wheelchair access or operation at building scale. The stated occupied-volume gauge is the model's hypothetical test case.

## Rounded-shell revision and furniture audit

The room perimeter and matching stacking registration now use a continuous teardrop profile. The roof is a Whale-inspired curved dome with engraved triangular seams and a flat printable underside. All architecture and furnished-entry checks were rerun after rebuilding these meshes and passed. Part count remains eleven.

The separate [furniture audit](furniture-printability.md) passes for all 13 modeled items, including seven connected T-frame tables. Uprights are 4 mm, tops 3 mm, and the smallest stretcher section is 2 mm. Table spans of 40–48 mm require localized support; front access for removal was checked. This is a geometry audit, not a physical print or slicer test.

The [desk access results](../model/furnished/desk_access_validation.json) record successful arrival, sampled turning, frontal approach and reversible exit checks for all seven desks with the full 32 × 48 × 65 mm occupied gauge. Desk backs and fronts are exact 4 mm and 28 mm inward offsets from the actual wall contour. The separate knee-space test checks the low under-desk envelope.

The final roof is approximately 33.3 mm thick, with its high point biased toward the broad north end and its long taper toward the elevator. Lowering the stump to 60 mm preserves room heights while keeping the assembly below 406.4 mm. Roof STL reload checks pass as one watertight, connected solid.
