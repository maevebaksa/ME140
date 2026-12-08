# AERIE 04 — three-floor elevator learning treehouse

## Shared architectural rules

The three floors share one square room envelope with chamfered corners. Main floor plates are 168 × 168 mm (x/y = −84 to +84); their integral south elevator thresholds extend each complete floor part to 168 × 174 mm. Wall shells are 164 × 164 mm outside (±82), with a 158 × 158 mm clear interior (±79). Walking surfaces are z=80, 184 and 288 mm; wall shoulders are 99 mm high, and their 2 mm locating ridges enter the next floor or roof. The roof begins at z=387 mm and the full assembly reaches z=393 mm. Exact geometry and elevations are controlled by the CAD manifest, not by imagery. The elevator is on the **south side**, shown at the bottom of every plan. North stays at the top; east is right and west is left. There are **no ramps or stairs** in this revision. No people are required in the physical model or images.

The south elevator opening is centered at x=0 and 50 mm wide; its upper corners chamfer to an 88 mm opening height. North, east and west walls each have two windows centered at local offsets −40 and +40 mm, each 38 mm wide, with sill 27 mm and top 69 mm above the walking surface. The south facade is solid aside from the elevator doorway. This opening pattern is an invariant for every interior image.

The assembly must fit inside 16 × 16 × 16 inches (406.4 mm per axis). Every separate printed piece must be strictly below 175 mm per axis. Floors and roof separate from wall shells; joints use printable alignment features and removable pins, without screws or required glue. Large furniture is simplified for printing while retaining the same footprint and arrangement as the visual scene. The interior must remain visible when a floor's covering module is lifted away.

## Floor programs

**F1 — arrival, study and support.** The elevator opens onto an uncluttered entry route. A welcome information point carries community transportation and outreach information. An interactive scientist exhibit establishes diverse STEM representation. A study/support table provides a setting for individual feedback and tutoring. A quieter individual alcove has acoustic treatment, adjustable lighting and a partial-height privacy screen that preserves an open approach and a supervision sightline.

**F2 — learning and exploration.** Shared height-adjustable learning stations support inclusive activities, different challenge levels and everyday-life science experiments. A self-paced station supports pausing, repeating, saving and continuing later. A demonstration area supports visiting scientists and engineering presentations. Individual and group learning remain distinct but connected modes, with clear circulation between them.

**F3 — makerspace and work.** An accessible collaborative workbench supports open-ended building and testing. Prepared project and robotics materials, a daily hands-on schedule and interchangeable team-role cards communicate active learning without adding people. Designated storage keeps the yellow-marked route clear. Large work surfaces and storage belong to the CAD layout; handheld tools, prototypes, labels and loose learning materials are imagery details.

## Consistent material and visual language

- Warm oak worktops and study surfaces, with charcoal bases and visibly open knee space where the layout permits.
- Off-white / muted sage structural walls; dark blue roof and restrained charcoal elevator structure.
- Matte light-gray, non-slip-looking floor finish with **yellow route boundaries**. Yellow is reserved for circulation, not gender or ability coding.
- Muted teal acoustic panels and warm, dimmable-looking study lighting in the quiet alcove.
- Clean, neutral activity graphics and consistent display frames. No invented institutional logos or fictitious partnerships presented as established facts.
- Futuristic character comes from the chamfered shells, modular frames and organized interfaces; natural character comes from the large textured stump and warm wood finishes.

## Furniture layout and image consistency

Furniture coordinates are finalized in `../interiors/layout.json`. These descriptions allocate functions, not permission to move large furniture in an image. Each large object has a stable ID, footprint and height. The final presentation overviews retain that same geometry, wall/window pattern, elevator side and furniture arrangement. Small props, wall graphics and operating interfaces may be simplified or communicated by callouts; they are not additional printed parts.

F1 places the quiet alcove in the northwest (`F1-Q`, desk `F1-QD`), tutor table northeast (`F1-T`), scientist exhibit west-center (`F1-H`), self-paced desk southwest (`F1-P`) and welcome counter southeast (`F1-W`). F2 places two independent pods on the west (`F2-I1`, `F2-I2`), the shared table east-center (`F2-C`), demonstration bench north-center (`F2-D`), everyday-science bench northeast (`F2-E`) and kit storage southwest (`F2-S`). F3 places the adjustable maker bench west-center (`F3-W`), robotics bench east-center (`F3-R`), fabrication counter on the north (`F3-F`) and storage in the southwest/southeast (`F3-S1`, `F3-S2`). The central route is the clear rectangle x=−22 to +22, y=−79 to +40 on every floor.

The final presentation image set is **four images only**: [`presentation/exterior.png`](../presentation/exterior.png), [`presentation/floor_1.png`](../presentation/floor_1.png), [`presentation/floor_2.png`](../presentation/floor_2.png), and [`presentation/floor_3.png`](../presentation/floor_3.png). The presentation uses clear, restrained model views. All R01–R18 goals map to these floor overviews and the accompanying requirement matrix. There are no separate close-ups or an image per requirement. The user will place the assets in their own slides; no slide deck is included. Callouts should refer to the stable object IDs and distinguish proposed program services from physical features. **The CAD geometry and shared furniture layout are authoritative; finishes and small program details are illustrative.**

## Image-review checklist

1. Same floor outline, north-up orientation and south elevator opening in all top-down images.
2. Same doors, windows, structural posts and major partitions as the CAD view.
3. Same count, footprint and orientation of all major furnishings; no added islands or cabinets in circulation.
4. Yellow circulation routes remain visibly unobstructed and connect the elevator to the intended stations.
5. The exterior and three floor overviews show the same facade, room structure and elevator connection; no additional detail-image set is required.
6. Every R01–R18 requirement maps to a motif and its primary floor overview; operational promises remain labeled as planned program features.
7. No people, ramps, stairs, extra stories or unsupported compliance claims.

## Practical interpretation

Printed table heights are fixed; height adjustment is a proposed full-scale design feature, not a mechanism in the STL. Acoustic performance, lighting dimming, non-slip performance, program accessibility and elevator operation at building scale likewise cannot be validated from a small printed display model. Preserve their intent in callouts and traceability documentation, distinct from measured model dimensions and actual services. Mesh, interference and movement-clearance checks have been completed, but no physical print, strength or repeated-assembly test has been performed.
