# AERIE IV — three-floor learning treehouse

**Superseded by [AERIE V](../aerie_v5/README.md).** Use v5 for the 11-piece stacking trays, supported tables and corrected occupied-elevator clearance. This folder is retained as revision history.

A removable three-story treehouse with one **manual elevator serving every floor**, a hollow bark-textured stump, and no ramps. Floor 1 is entry and independent study, Floor 2 is collaborative learning, and Floor 3 is a makerspace. Floors, wall rings and roof separate for interior viewing. Assembly uses printed pins and locating features, with no screws or required glue.

The model measures **168 × 244 × 393 mm**, within the requested 16-inch cube. The largest individual STL dimension is **174 mm**, strictly below 175 mm. The complete assembly needs **20 printed pieces: 13 main components, six short joint pins and one elevator stop pin**. The optional fit coupon is extra.

## Four presentation images

Use these four assets in your own slides; no deck or separate close-up set is included:

- [Exterior](presentation/exterior.png) — three levels and the all-floor elevator.
- [Floor 1](presentation/floor_1.png) — welcome, independent study, quiet space and support.
- [Floor 2](presentation/floor_2.png) — shared and individual learning, everyday science and demonstrations.
- [Floor 3](presentation/floor_3.png) — making, robotics, adaptable collaboration and organized storage.

All 18 supplied design goals map to these overviews in the [requirements matrix](docs/requirements-matrix.md). Tutoring, transport, outreach, feedback and scheduled activities are proposed **program commitments**, not services proven by the physical model.

## Print and assemble

Start with the [printing and assembly guide](model/ASSEMBLY.md). It lists quantities, orientation, support guidance, tolerances and the removable elevator connections. Print at **100% scale in millimetres**; print the fit coupon and one joint pin first.

Choose either the blank floors in `model/` or their matching [furnished-floor replacements](model/furnished/). **Do not print both versions for the same story.** Furniture is fused into the furnished floors, adding no assembly pieces. Blank floors need fewer supports; furnished floors may need localized support beneath tabletops. The [furnished-floor notes](interiors/PRINTING.md) explain that choice.

The floor layouts and model furnishings share the same [canonical geometry](interiors/layout.json). Large furniture positions, room outlines, windows and elevator access are consistent across the model and presentation views. Tiny props, wall graphics, lighting controls and surface markings are omitted from the printed geometry. Printed tables have **fixed heights**; full-size height adjustment is a design intention communicated by the requirements, not a working printed mechanism. There are no printed people.

Nominal fits include 0.5 mm diametral pin clearance, 0.5 mm guide clearance per side, and 0.35 mm wall-registration clearance per side. Printer calibration and cleanup affect actual fit. The lift moves by hand and rests on a repositionable stop pin; it is not motorized.

## Validation and editable source

The [architecture validation](model/validation.json) checks exported meshes, dimensions, assembled intersections, installed pins and elevator movement through both tower seams. The [furnished-floor validation](model/furnished/validation.json) checks connected watertight geometry, dimensions, structural clearance and the central 32 × 48 mm footprint route. These are **geometric checks, not a physical print, strength, wear or full-building accessibility certification**.

- [CAD generator](cad/build_model.py) and [validator](cad/validate_model.py)
- [Furnished-floor generator](interiors/build_interiors.py) and [layout](interiors/layout.json)
- [Blank assembly GLB](model/AERIE_IV_assembled.glb), [furnished GLB](model/furnished/AERIE_IV_furnished.glb), and [exploded GLB](model/furnished/AERIE_IV_exploded.glb)
- [Source design-goals table](docs/design-goals-source.tsv), [design brief](docs/design-brief.md), and [machine-readable requirement mapping](docs/requirements.json)

The editable model is parametric mesh CAD; individual STLs are the print files and GLBs are assembly references.

To rebuild from this folder, install the packages in [requirements.txt](requirements.txt), then run:

```text
python -m pip install -r requirements.txt
python cad/build_model.py
python cad/validate_model.py
python interiors/build_interiors.py
```

The reference-render script currently uses Windows Segoe UI font files. On another system, change `FONT` and `BOLD` near the top of `interiors/build_interiors.py` to installed TrueType fonts before rendering. The CAD generator itself does not require those fonts.
