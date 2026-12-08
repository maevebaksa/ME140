# Photorealistic presentation images and CAD references

The four final PNGs in `presentation/` are ImageGen edits guided by CAD references and the canonical furniture layout. They retain the approved natural daylight, wood surfaces, restrained colors and R-number callouts. The latest revision follows the teardrop CAD shell, repositions furniture inside its curved boundary, and shows the Whale-inspired triangular-panel dome. Prompts are recorded in `final_contour_airfoil_prompts.json`.

Major furniture counts, positions, supports, entrances and callout text were visually reviewed. CAD remains authoritative for exact geometry; generated presentation views are not metrology images. Fine equipment, books, plants, finishes, drawer seams, scientist portraits and route markings are illustrative and omitted from the printable meshes.

The final floor images contain two, three and two curved desks respectively. All follow the modeled wall-offset contours and preserve a clear central approach. The makerspace's yellow route marking edit is recorded separately in `route_marking_prompt.txt`. Final assets were produced with the built-in ImageGen tool.

The interior scenes are cutaways: north wall clipped to 75 mm, side walls to 30 mm and south wall to 5 mm above the floor. Actual printed walls remain full height. A 0.01 mm display-only material split prevents coincident surfaces between the floor and wall meshes.

The exterior shows the complete assembled design. The lift's rear structural bands are outside the occupied path; the former bar crossing that path is removed. Its movable car is shown parked at floor 1.

## Rebuild native geometry references

Use Blender 4.5 or a compatible version. The renderer was obtained from the [official Blender release archive](https://download.blender.org/release/Blender4.5/). A portable executable is sufficient; the Blender distribution is not included in the repository.

Run each command with your Blender executable:

```text
blender --background --factory-startup --python aerie_v5/render/render_scene.py -- floor_1
blender --background --factory-startup --python aerie_v5/render/render_scene.py -- floor_2
blender --background --factory-startup --python aerie_v5/render/render_scene.py -- floor_3
blender --background --factory-startup --python aerie_v5/render/render_scene.py -- exterior
python aerie_v5/render/add_callouts.py
```

The scene script writes reproducible `.blend` scenes, rendered PNGs and projected label anchors under `render/raw/`. The label script produces native reference PNGs in `references/native_presentation/`, preserving the approved photorealistic presentation assets. Each callout carries its own R number(s); titles identify only the floor or space. The exact text and requirement mapping are in `docs/presentation-callouts.json`.

`--preview` halves native rendering resolution for inspection. Do not run the label script against preview renders. Native output is 2400 × 1800 pixels; generated presentation PNG dimensions may differ.
