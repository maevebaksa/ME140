# Native CAD presentation renders

The four final images use the actual mesh geometry with neutral studio lighting, restrained materials and separately typeset callouts. They do not use AI image generation. The table tops, T frames, feet, walls and lift are the same shapes used to build the print files; small props and floor markings are visual-only.

The interior scenes are cutaways: north wall clipped to 75 mm, side walls to 30 mm and south wall to 5 mm above the floor. Actual printed walls remain full height. A 0.01 mm display-only material split prevents coincident surfaces between the floor and wall meshes.

The exterior shows the complete assembled design. The lift's rear structural bands are outside the occupied path; the former bar crossing that path is removed. Its movable car is shown parked at floor 1.

## Rebuild

Use Blender 4.5 or a compatible version. The renderer was obtained from the [official Blender release archive](https://download.blender.org/release/Blender4.5/). A portable executable is sufficient; the Blender distribution is not included in the repository.

Run each command with your Blender executable:

```text
blender --background --factory-startup --python aerie_v5/render/render_scene.py -- floor_1
blender --background --factory-startup --python aerie_v5/render/render_scene.py -- floor_2
blender --background --factory-startup --python aerie_v5/render/render_scene.py -- floor_3
blender --background --factory-startup --python aerie_v5/render/render_scene.py -- exterior
python aerie_v5/render/add_callouts.py
```

The scene script writes reproducible `.blend` scenes, rendered PNGs and projected label anchors under `render/raw/`. The label script produces the four final PNGs in `presentation/`. Each callout carries its own R number(s); titles identify only the floor or space. The exact text and requirement mapping are in `docs/presentation-callouts.json`.

`--preview` halves rendering resolution for inspection. Do not run the final label script against preview renders. Final output is 2400 × 1800 pixels.
