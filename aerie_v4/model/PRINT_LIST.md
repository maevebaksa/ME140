# AERIE IV — print exactly 20 pieces

Use the **required/** folder for the furnished model. Print every required STL once, except **19_flush_joint_pin_PRINT_6.stl**, which needs **six copies**.

| Required file | Copies | Size (mm) |
|---|---:|---|
| `01_hollow_bark_stump.stl` | **1** | 161.706 × 161.415 × 80 |
| `03_wall_1.stl` | **1** | 166 × 166 × 101 |
| `05_wall_2.stl` | **1** | 166 × 166 × 101 |
| `07_wall_3.stl` | **1** | 166 × 166 × 101 |
| `08_solar_roof.stl` | **1** | 168 × 168 × 6 |
| `09_elevator_tower_1.stl` | **1** | 100 × 86 × 109 |
| `10_elevator_tower_2.stl` | **1** | 100 × 83 × 109 |
| `11_elevator_tower_3.stl` | **1** | 100 × 83 × 109 |
| `12_elevator_car.stl` | **1** | 81 × 61 × 24 |
| `13_elevator_top_cap.stl` | **1** | 98 × 41 × 5 |
| `19_flush_joint_pin_PRINT_6.stl` | **6** | 6 × 6 × 5 |
| `20_elevator_stop_pin.stl` | **1** | 104 × 10 × 5.2 |
| `F1_furnished_floor.stl` | **1** | 168 × 174 × 45 |
| `F2_furnished_floor.stl` | **1** | 168 × 174 × 37 |
| `F3_furnished_floor.stl` | **1** | 168 × 174 × 37 |

**Total: 13 architectural pieces + 6 flush pins + 1 elevator stop pin = 20 pieces.**

Do not print the plain and furnished versions of the same floor. `alternatives/blank_floors/` contains one-for-one substitutes if you prefer lower-support empty rooms. `optional/21_fit_coupon.stl` is useful for checking tolerances but is not mandatory.

All required parts are strictly below 175 mm on every axis. Overall assembly: 168 × 244 × 393 mm. Import at 100% in millimetres. See `ASSEMBLY.md` for orientation, supports, tolerances and assembly. Furnished desktops may need localized supports; plain floors and roof have flat bed faces.

`print_manifest.json` is the authoritative file/quantity list and includes SHA-256 hashes. `reference/AERIE_IV_furnished.glb` is a viewing reference, not a single-piece print. Geometry was checked; the model has not been physically printed.