---
table: hospital_diagnosis
maturity: beta
poc: J.C. Rojas, MD
---

## Description

Finalized billing diagnosis codes for hospital reimbursement, e.g. calculation of a Diagnosis Related Group (DRG). These diagnoses also do not have timestamps, as they are often finalized after discharge. The `hospital_diagnosis` table is appropriate for calculation of comorbidity scores but should not be used as input features into a prediction model for an inpatient event.

All other diagnosis codes for a patient are included under alpha table `patient_diagnosis` which has start and end timestamps.

## Example
| hospitalization_id | diagnosis_code | diagnosis_code_format | diagnosis_primary | poa_present |
|--------------------|----------------|-----------------------|-------------------|-------------|
| 20010012           | I10            | icd10cm               | 1                 | 1           |
| 20010012           | E11.9          | icd10cm               | 0                 | 0           |
| 20010015           | 250.00         | icd9cm                | 1                 | 1           |
| 20010015           | 401.9          | icd9cm                | 0                 | 0           |
| 20010020           | J45.909        | icd10cm               | 1                 | 1           |
| 20010020           | 530.81         | icd9cm                | 0                 | 1           |
