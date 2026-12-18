---
table: output
maturity: alpha
poc: Shan Guleria, MD
---

## Description

The output table captures patient fluid output events during hospitalization.

## Notes
- `output_value` must be a positive number. `output_unit` reports its unit: `mL` for quantitative fluid volumes, or `occurrences` for unmeasured/counted events (e.g., number of emesis episodes)
- `lda_id` links an output to a specific line, drain, or airway (LDA) device when attributable to one (e.g., a Foley, JP drain, or chest tube)
- Ultrafiltration output from dialysis should reflect **net** ultrafiltration only (do not include removal of replacement fluid in CVVH or CVVHDF)

## Example
| hospitalization_id | recorded_dttm                 | output_name    | output_category             | output_group | output_value | output_unit | lda_id      |
|--------------------|-------------------------------|----------------|-----------------------------|--------------|--------------|-------------|-------------|
| 40010001           | 2024-04-01 08:00:00+00:00 UTC | Foley catheter | indwelling_urinary_catheter | urine        | 350.0        | mL          | LDA-FOLEY01 |
| 40010001           | 2024-04-01 12:00:00+00:00 UTC | Foley catheter | indwelling_urinary_catheter | urine        | 275.0        | mL          | LDA-FOLEY01 |
| 40010001           | 2024-04-01 14:30:00+00:00 UTC | JP drain       | procedural_drain_other      | drains       | 50.0         | mL          | LDA-JP01    |
| 40010002           | 2024-04-02 06:00:00+00:00 UTC | NG tube output | orogastric_nasogastric_tube | gi           | 120.0        | mL          | LDA-NG01    |
| 40010002           | 2024-04-02 10:00:00+00:00 UTC | Chest tube     | chest_tube_temporary        | drains       | 200.0        | mL          | LDA-CT01    |
| 40010003           | 2024-04-03 09:00:00+00:00 UTC | Emesis         | emesis                      | gi           | 1            | occurrences |             |
