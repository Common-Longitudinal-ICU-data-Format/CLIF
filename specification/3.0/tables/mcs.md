---
table: mcs
maturity: alpha
poc: Shan Guleria, MD
---

## Description

The MCS table is a long-form (one setting/measurement per row) longitudinal table that captures mechanical circulatory support (MCS) and ECMO device configuration and operational settings over time. Each row represents a single recorded setting or measurement at a point in time, identified by `setting_category` (e.g., `rpm`, `flow`, `sweep`, `fdo2`).

## Notes
- The table covers ECMO, LVAD, and RVAD support, distinguished by `support_category`.
- The `setting_name` / `setting_category` / `setting_value` tuple replaces the prior wide-format columns (`flow`, `sweep_set`, `fdO2_set`, `control_parameter_*`). To represent multiple settings recorded at the same `recorded_dttm`, emit one row per setting.
- `config_category` permissible values are conditional on `support_category` (e.g., `cp`, `2_5`, `5`, `5_5`, `rp`, `rp_flex` apply to `lvad` & `device_category == impella`; `heartware`, `heartmate2`, `heartmate3` apply to `lvad`; `central` applies to `lvad` or `rvad`).

## Example
| hospitalization_id | recorded_dttm                 | support_name | support_category | device_name | device_category | config_name | config_category | setting_name | setting_category | setting_value |
|--------------------|-------------------------------|--------------|------------------|-------------|-----------------|-------------|-----------------|--------------|------------------|---------------|
| 123456             | 2026-01-01 12:00:00+00:00 UTC | ECMO         | ecmo             | CARDIOHELP  | cardiohelp      | VA ECMO     | v_a             | RPM          | rpm              | 2700          |
| 123456             | 2026-01-01 12:00:00+00:00 UTC | ECMO         | ecmo             | CARDIOHELP  | cardiohelp      | VA ECMO     | v_a             | Flow         | flow             | 4.2           |
| 123456             | 2026-01-01 12:00:00+00:00 UTC | ECMO         | ecmo             | CARDIOHELP  | cardiohelp      | VA ECMO     | v_a             | Sweep        | sweep            | 4             |
| 123456             | 2026-01-01 12:00:00+00:00 UTC | ECMO         | ecmo             | CARDIOHELP  | cardiohelp      | VA ECMO     | v_a             | FDO2         | fdo2             | 1             |
| 123456             | 2026-01-01 12:00:00+00:00 UTC | LVAD         | lvad             | Impella     | impella         | Impella 5.5 | 5_5             | P            | performance      | 4             |
| 123456             | 2026-01-01 12:00:00+00:00 UTC | LVAD         | lvad             | Impella     | impella         | Impella 5.5 | 5_5             | Flow         | flow             | 3.2           |
| 654321             | 2026-01-02 12:00:00+00:00 UTC | ECMO         | ecmo             | CentriMag   | centrimag       | V-PA ECMO   | v_pa_single     | RPM          | rpm              | 2800          |
| 555555             | 2026-01-03 12:00:00+00:00 UTC | RVAD         | rvad             | CentriMag   | centrimag       | RVAD        | v_pa_single     | RPM          | rpm              | 2800          |
