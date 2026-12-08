# Furnished floor alternatives

`model/furnished/F1_furnished_floor.stl`, `F2_furnished_floor.stl`, and `F3_furnished_floor.stl` replace the three blank floor plates. Do not print both floor options for the same story. Each furnished floor is one connected printable solid; furniture adds **zero separate assembly pieces**.

The floor plate, table legs, table tops, cabinets and quiet alcove partition are fused. Furniture positions and major dimensions come directly from `layout.json`, the same source used for overhead image references. Floors stay removable from the walls. There are no tiny separate chair, tool, tablet or wall-sign parts. Wall graphics, activity materials, lighting, surface finishes and adjustment controls appear only in the illustrative images.

Small desks use a 4 mm thick rear support and a cantilevered top, with **no front legs blocking the approach**. Larger collaborative benches use four 4 mm square legs with at least 32 mm clear width between the paired legs. All table tops are 3 mm thick. Table heights are fixed in the printed model; the photorealistic imagery communicates their proposed full-scale height-adjustable design. The quiet partition is 3 mm thick. The solid cabinet bodies use slicer infill rather than being physically hollow.

Print floor plates flat with furniture upward. Use localized removable supports beneath the table tops where your printer cannot bridge the span cleanly; table spans vary, and this is **not** a support-free furnishing design. Avoid supports on the floor's locating collar and elevator mating surfaces. The blank floor option is available for the lowest-support print, but omits the major furniture shown in the matching images.

All dimensions and tolerances remain in millimetres. Do not shrink the furnished floor to fit: the complete part is within the specified 175 mm envelope, and scaling changes the mating fit. The full model's fit coupon and assembly instructions also apply to these alternatives.

`build_interiors.py` checks each furnished STL for positive volume, watertightness, a single connected component, dimensions below 175 mm, and volumetric clearance from the structural assembly. These are geometric checks, not a physical printing or strength test. A real accessible building would require a separate architectural and operational review.
