---
table: respiratory_support
maturity: beta
poc: Nicholas Ingraham, MD
---

## Description

The respiratory support table is a wider longitudinal table that captures simultaneously recorded ventilator settings and observed ventilator parameters. The table is designed to capture the most common respiratory support devices and modes used in the ICU. It will be sparse for patients who are not on mechanical ventilation.

## Notes

Expected setting values for each `device_category` and `mode_category`:

### device_category = imv

| ventilator_setting            | acvc | ps_or_cpap | pressure_control | prvc | simv | volume_support | aprv |
|-------------------------------|------|------------|------------------|------|------|----------------|------|
| fio2_set                      | E    | E          | E                | E    | E    | E              | E    |
| tidal_volume_set              | E    |            |                  | E    | P    | E              |      |
| resp_rate_set                 | E    |            | E                | E    | E    |                |      |
| pressure_control_set          |      |            | E                |      | P    |                |      |
| pressure_support_set          |      | E          |                  |      | E    |                |      |
| flow_rate_set                 | P    |            |                  |      | P    |                |      |
| peak_inspiratory_pressure_set |      |            |                  |      |      |                | E    |
| inspiratory_time_set          | P    |            | E                |      | P    |                | E    |
| expiratory_time_set           |      |            |                  |      |      |                | E    |
| peep_set                      | E    | E          | E                | E    | E    | E              | E    |

E = expected ventilator setting for the mode, P = possible ventilator setting for the mode.

**APRV** settings map as follows: P-high → `peak_inspiratory_pressure_set`, P-low → `peep_set`, T-high → `inspiratory_time_set`, T-low → `expiratory_time_set`.

### device_category = nippv

`mode_category` is `ps_or_cpap`. `fio2_set`, `peep_set`, and either `pressure_support_set` OR `peak_inspiratory_pressure_set` (IPAP) are required.

### device_category = cpap

`mode_category` is `ps_or_cpap`. `fio2_set` and `peep_set` are required.

### device_category = hfnc

`mode_category` is NA. `fio2_set` and `lpm_set` are required.

### device_category = face_mask

`mode_category` is NA. `lpm_set` is required; `fio2_set` is possible.

### device_category = trach_collar or nasal_cannula

`mode_category` is NA. `lpm_set` is required.

## Example
| hospitalization_id | recorded_dttm                 | device_name | device_id | device_category | vent_brand_name | mode_name       | mode_category | tracheostomy | fio2_set | lpm_set | tidal_volume_set | resp_rate_set | pressure_control_set | pressure_support_set | flow_rate_set | peak_inspiratory_pressure_set | inspiratory_time_set | expiratory_time_set | peep_set | tidal_volume_obs | resp_rate_obs | plateau_pressure_obs | peak_inspiratory_pressure_obs | peep_obs | minute_vent_obs | mean_airway_pressure_obs |
|--------------------|-------------------------------|-------------|-----------|-----------------|-----------------|-----------------|---------------|--------------|----------|---------|------------------|---------------|----------------------|----------------------|---------------|-------------------------------|----------------------|---------------------|----------|------------------|---------------|----------------------|-------------------------------|----------|-----------------|--------------------------|
| 12345              | 2024-12-01 08:00:00+00:00 UTC | Ventilator  | DEV001    | imv             | Vent A          | CMV Volume Ctrl | acvc          | 1            | 0.50     | 40      | 500              | 18            | 15                   | 5                    | 50            | NA                            | 0.9                  | NA                  | 5        | 450              | 18            | 20                   | 25                            | 5        | 9.0             | 12.0                     |
| 12345              | 2024-12-01 09:00:00+00:00 UTC | Ventilator  | DEV001    | imv             | Vent A          | SIMV            | simv          | 1            | 0.45     | 35      | 480              | 20            | 18                   | 8                    | 55            | NA                            | 1.0                  | NA                  | 6        | 470              | 20            | 21                   | 28                            | 6        | 10.5            | 14.0                     |
| 67890              | 2024-12-01 10:30:00+00:00 UTC | HFNC        | DEV002    | hfnc            | N/A             | N/A             | NA            | 0            | 0.30     | 60      | NA               | NA            | NA                   | NA                   | 60            | NA                            | NA                   | NA                  | NA       | NA               | NA            | NA                   | NA                            | NA       | NA              | NA                       |
| 67890              | 2024-12-01 11:00:00+00:00 UTC | CPAP        | DEV003    | cpap            | CPAP X          | CPAP            | ps_or_cpap    | 0            | 0.40     | 50      | NA               | NA            | NA                   | 10                   | NA            | NA                            | NA                   | NA                  | 8        | NA               | NA            | NA                   | NA                            | 8        | NA              | NA                       |
