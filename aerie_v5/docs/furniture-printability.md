# Printed furniture audit

All **17 modeled furniture items** were checked, including **11 tables**. Each is a connected, watertight solid with positive-volume attachment to the room floor. Each table has two distinct foot-contact regions; none depends on a floating or edge-only connection.

| Feature | Model size | Printing implication |
|---|---|---|
| Table uprights | 4 × 4 mm | Substantial vertical posts |
| Floor feet | 4 mm wide, 2.5 mm tall | Fused 0.25 mm into the floor |
| Tabletop | 3 mm thick | Local support recommended below spans |
| Rear stretcher | 2 × 2 mm | Smallest table section; handle gently during support removal |
| Span between top bearings | 32–42 mm | Do not assume reliable support-free bridging |
| Under-table tool access | At least 32 mm wide × 28.5 mm high | Access from the designated front, before stacking |
| Quiet partition | 3 mm thick | Continuous floor attachment, upright printing |
| Cabinet envelopes | At least 8 mm in their narrow direction | Floor-supported blocks; slicer infill controls material use |

Use localized support under the tabletops and projecting upper bearing beams. The open top and windows provide access, but the fused walls make removal less convenient than printing furniture separately. Remove supports before assembling the stack. The design keeps all furniture integral to retain the 11-piece assembly count.

Books, worksheets, screens, lamp, portraits, robots, printer, plants, jars, fine handles and floor paint in the photorealistic views are **illustrative image details, not fragile miniature parts in the STLs**. No unsupported tiny electronics or plant stems are included in the print files.

The [machine-readable audit](../model/furnished/printability_audit.json) records the item checks and contact areas. This is a geometric and construction audit, not a slicer simulation or physical print test. Confirm support placement and removal access in your slicer, and print the fit coupon first.
