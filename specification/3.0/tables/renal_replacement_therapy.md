---
table: renal_replacement_therapy
maturity: alpha
poc: Jay Koyner, MD & Shan Guleria, MD
---

## Description

The renal_replacement_therapy table captures Renal Replacement Therapy (RRT) data across both Continuous Renal Replacement Therapy (CRRT) sub-modes and intermittent hemodialysis (IHD), including the different modalities, operational parameters, and fluid exchange details.

## Notes
- **Distinguishing IHD from IUF:** Intermittent hemodialysis (`ihd`) and isolated ultrafiltration (`iuf`) share the same operational parameters in this table; the distinguishing feature is the dialysate bath. IHD uses a dialysate bath containing potassium and calcium (recorded in `potassium_bath` and `calcium_bath`), whereas IUF does not. These two fields therefore capture the difference between IHD and IUF.
- **Fluid volumes:** This table records RRT machine settings and rates, not fluid volumes. Net ultrafiltration (fluid removed from the patient) is captured in the `output` table under `output_group = ultrafiltration`, and replacement/dialysate fluids delivered during RRT are captured in the `input` table under `input_group = renal_replacement_fluids`.

**RRT Modalities and Parameter Usage**:

| `mode_category`    | **Blood Flow Rate** | **Pre-Filter Replacement Rate** | **Post-Filter Replacement Rate** | **Dialysate Flow Rate** |
|-----------------|---------------------|---------------------------------|----------------------------------|-------------------------|
| `scuf`        | Required            | Not Used                        | Not Used                         | Not Used                |
| `cvvh`        | Required            | Required                        | Required                         | Not Used                |
| `cvvhd`       | Required            | Not Used                        | Not Used                         | Required                |
| `cvvhdf`      | Required            | Required                        | Required                         | Required                |
| `avvh`  | Required            | May Be Used                     | May Be Used                      | Not Used                |
| `avvhd` | Required            | Not Used                        | Not Used                         | May Be Used             |
| `avvhdf` | Required            | May Be Used                     | May Be Used                      | May Be Used             |
| `ihd`         | Required            | Not Used                        | Not Used                         | Required                |
| `iuf`         | Required            | Not Used                        | Not Used                         | Required                |

## Example
| hospitalization_id | device_id | dialysis_machine_name | recorded_dttm                 | mode_name | mode_category | blood_flow_rate | pre_filter_replacement_fluid_rate | post_filter_replacement_fluid_rate | dialysate_flow_rate | potassium_bath | calcium_bath |
|--------------------|-----------|-----------------------|-------------------------------|-----------|---------------|-----------------|-----------------------------------|------------------------------------|---------------------|----------------|--------------|
| 201                | J0        | NxStage by Baxter     | 2024-02-15 07:00:00+00:00 UTC | CVVHDF    | cvvhdf | 200.0           | 1000.0                            | 500.0                              | 800.0               | 2              | 1.5          |
| 202                | J0        | NxStage by Baxter     | 2024-02-16 09:15:00+00:00 UTC | CVVH      | cvvh | 180.0           | 1200.0                            | 300.0                              | NA                  | 4              | 2.5          |
| 203                | J0        | Fresenius 2008T       | 2024-02-17 11:45:00+00:00 UTC | HD        | ihd | 350.0           | NA                                | NA                                 | 50000.0             | 2              | 3.0          |
