---
table: microbiology_nonculture
maturity: alpha
poc: Kevin Buell, MBBS & Aartik Sarma, MD
---

## Description

The microbiology non-culture table captures the order and result times of non-culture microbiology tests, the type of fluid collected, the component of the test, and the result of the test. Positive results can produce multiple `result_dttm` rows as interim and final values are reported; negative results are stored as a single row per order.

## Example
| patient_id | hospitalization_id | result_dttm | collect_dttm | order_dttm | fluid_name | fluid_category | method_name | method_category | micro_order_name | organism_category | organism_group | result_name | result_category | reference_low | reference_high | result_unit | lab_loinc_code |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12121 | 2025-06-15 13:45:00+00:00 | 2025-06-15 09:30:00+00:00 | 2025-06-15 09:05:00+00:00 | NASOPHARYNGEAL SWAB | nasopharynx_upperairway | PCR | pcr | SARS-COV-2 (COVID-19) QUALITATIVE PCR (NAAT) | sars_cov2 | viral_other | Detected | detected | | | | |
| 2 | 32332 | 2025-06-16 15:25:00+00:00 | 2025-06-16 11:40:00+00:00 | 2025-06-16 11:15:00+00:00 | NASOPHARYNGEAL SWAB | nasopharynx_upperairway | PCR | pcr | INFLUENZA & RSV PCR (NAAT) | influenza_a | influenza | Not detected | not_detected | | | | |
| 2 | 32332 | 2025-06-17 14:05:00+00:00 | 2025-06-17 10:20:00+00:00 | 2025-06-17 10:00:00+00:00 | feces | feces_stool | PCR | pcr | stool c. diff toxin | clostridium_difficile | clostridium_difficile | default in test for C. difficile toxin analysis | indeterminate | | | | 34712-0 |
| 3 | 45454 | 2025-06-18 14:30:00+00:00 | 2025-06-18 10:20:00+00:00 | 2025-06-18 10:00:00+00:00 | NASOPHARYNGEAL SWAB | nasopharynx_upperairway | PCR | pcr | INFLUENZA & RSV PCR (NAAT) | respiratory_syncytial_virus | respiratory_syncytial_virus | Positive | detected | | | | |
