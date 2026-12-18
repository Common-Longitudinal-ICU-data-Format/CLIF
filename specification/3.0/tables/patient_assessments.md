---
table: patient_assessments
maturity: beta
poc: Snigdha Jain, MD
---

## Description

The patient_assessments table captures various assessments performed on patients across different domains, including neurological status, sedation levels, pain, and withdrawal. The table is designed to provide detailed information about the assessments, such as the name of the assessment, the category, and the recorded values.

## Example
| hospitalization_id | documenting_provider_id | recorded_dttm                 | assessment_name                          | assessment_category    | assessment_group | numerical_value | categorical_value | text_value |
|--------------------|-------------------------|-------------------------------|------------------------------------------|------------------------|------------------|-----------------|-------------------|------------|
| 12345              | PROV2087                | 2024-12-01 08:15:00+00:00 UTC | NUR RA GLASGOW ADULT EYE OPENING         | gcs_eye                | neurological     | 4               | NA                | NA         |
| 12345              | PROV2087                | 2024-12-01 08:15:00+00:00 UTC | NUR RA GLASGOW ADULT VERBAL RESPONSE     | gcs_verbal             | neurological     | 5               | NA                | NA         |
| 12345              | PROV2087                | 2024-12-01 08:15:00+00:00 UTC | NUR RA GLASGOW ADULT BEST MOTOR RESPONSE | gcs_motor              | neurological     | 6               | NA                | NA         |
| 12345              | PROV2087                | 2024-12-01 08:15:00+00:00 UTC | NUR RA GLASGOW ADULT SCORING             | gcs_total              | neurological     | 15              | NA                | NA         |
| 67890              | PROV3391                | 2024-12-01 10:30:00+00:00 UTC | BRADEN ASSESSMENT                        | braden_total           | nursing_risk     | 18              | NA                | NA         |
| 67890              | PROV3391                | 2024-12-01 10:30:00+00:00 UTC | SAT SCREEN                               | sat_delivery_pass_fail | sat_delivery_pass_or_fail         | NA              | Pass              | NA         |
