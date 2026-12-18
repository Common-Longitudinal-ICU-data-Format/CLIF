---
table: microbiology_culture
maturity: beta
poc: Kevin Buell, MBBS & Aartik Sarma, MD
---

## Description

The microbiology culture table is a longitudinal table in long format that captures the order, collection, and result times of microbiology cultures and gram stains. Positive workups can produce multiple `result_dttm` rows as preliminary, genus-level, and species-level identifications are reported, all sharing the same `order_dttm` and `collect_dttm`. Negative workups are stored as a single row per workup. To filter a positive culture to its latest state, take `max(result_dttm)` per `organism_id`.

## Example
| patient_id | hospitalization_id | order_id | organism_id | order_dttm                | collect_dttm              | result_dttm               | fluid_name               | fluid_category   | method_name    | method_category | organism_name                   | organism_category      | organism_group                                                 | lab_loinc_code |
|------------|--------------------|----------|-------------|---------------------------|---------------------------|---------------------------|--------------------------|------------------|----------------|-----------------|---------------------------------|------------------------|----------------------------------------------------------------|----------------|
| 12345      | HOSP12345          | ORD001   | ORG001      | 2025-06-05 08:15:00+00:00 | 2025-06-05 08:45:00+00:00 | 2025-06-05 14:30:00+00:00 | AFB/FUNGAL BLOOD CULTURE | blood_buffy | Blood culture  | culture         | Gram-negative rods              | gram_negative_rod      | gram_negative_rod                                              |                |
| 12345      | HOSP12345          | ORD001   | ORG001      | 2025-06-05 08:15:00+00:00 | 2025-06-05 08:45:00+00:00 | 2025-06-06 09:15:00+00:00 | AFB/FUNGAL BLOOD CULTURE | blood_buffy | Blood culture  | culture         | Acinetobacter species           | acinetobacter_sp       | acinetobacter |                |
| 12345      | HOSP12345          | ORD001   | ORG001      | 2025-06-05 08:15:00+00:00 | 2025-06-05 08:45:00+00:00 | 2025-06-06 12:00:00+00:00 | AFB/FUNGAL BLOOD CULTURE | blood_buffy | Blood culture  | culture         | Acinetobacter baumannii          | acinetobacter_baumannii | acinetobacter |                |
| 12345      | HOSP12345          | ORD001   | ORG002      | 2025-06-05 08:15:00+00:00 | 2025-06-05 08:45:00+00:00 | 2025-06-06 12:00:00+00:00 | AFB/FUNGAL BLOOD CULTURE | blood_buffy | Blood culture  | culture         | Candida albicans                | candida_albicans       | candida_albicans                                               |                |
| 67890      | HOSP67890          | ORD002   | ORG003      | 2025-06-10 14:10:00+00:00 | 2025-06-10 14:35:00+00:00 | 2025-06-11 09:20:00+00:00 | BRAIN BIOPSY CULTURE     | brain            | Tissue culture | culture         | Aspergillus fumigatus           | aspergillus_fumigatus  | aspergillus_fumigatus                                         |                |
| 24680      | HOSP24680          | ORD003   |             | 2025-06-12 18:00:00+00:00 | 2025-06-12 18:20:00+00:00 | 2025-06-17 18:20:00+00:00 | URINE CULTURE            | genito_urinary_tract            | Urine culture  | culture         | No growth                       | no_growth              | no_growth                                                      |                |
| 24680      | HOSP24680          | ORD004   | ORG005      | 2025-06-12 18:00:00+00:00 | 2025-06-12 18:20:00+00:00 | 2025-06-12 18:35:00+00:00 | SPUTUM GRAM STAIN        | respiratory_tract           | Gram stain     | gram_stain      | Gram-positive cocci in clusters | gram_positive_cocci    | gram_positive_cocci                                            |                |
