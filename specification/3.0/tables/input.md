---
table: input
maturity: alpha
poc: Shan Guleria, MD
---

## Description

The input table captures patient fluid intake events during hospitalization. Each row represents a single recorded input event with the fluid name, a standardized category, and the volume in mL. This table replaces the intake side of the former `intake_output` table; the output side is captured in the separate `output` table.

## Notes
- The `input_category` field maps `input_name` to a controlled vocabulary defined in the input_category mCIDE dictionary
- `input_category` values roll up into `input_group` for higher-level aggregation (e.g., iv_fluids, blood_products, nutrition)

## Example
| hospitalization_id | recorded_dttm                 | input_name        | input_category       | input_group    | input_volume | lda_id   |
|--------------------|-------------------------------|-------------------|----------------------|----------------|--------------|----------|
| 1001               | 2024-01-01 08:00:00+00:00 UTC | Normal Saline     | iv_crystalloid       | iv_fluids      | 500          |          |
| 1001               | 2024-01-01 10:30:00+00:00 UTC | Lactated Ringer’s | iv_crystalloid       | iv_fluids      | 1000         |          |
| 1002               | 2024-01-05 09:15:00+00:00 UTC | PRBC              | blood_products       | blood_products | 350          |          |
| 1002               | 2024-01-05 14:00:00+00:00 UTC | TPN               | parenteral_nutrition | nutrition      | 250          |          |
| 1003               | 2024-01-10 07:45:00+00:00 UTC | Tube Feed         | enteral_nutrition    | nutrition      | 600          | LDA-NG01 |
| 1003               | 2024-01-10 12:00:00+00:00 UTC | Free Water Flush  | enteral_water        | nutrition      | 200          | LDA-NG01 |
