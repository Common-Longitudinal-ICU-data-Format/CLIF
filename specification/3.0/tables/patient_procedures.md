---
table: patient_procedures
maturity: beta
poc: J.C. Rojas, MD
---

## Description

A long table of standardized procedural billing codes associated with the hospitalization, using the [Healthcare Common Procedure Coding System (HCPCS)](https://www.cms.gov/medicare/regulations-guidance/physician-self-referral/list-cpt-hcpcs-codes). The `patient_procedures` table includes only procedures that were actually performed or completed (not cancelled), and contains **all CPT codes (HCPCS Level 1)**—both those billed by clinicians (professional billing) and those recorded in hospital billing encounters (e.g., PT/OT codes).

Hospital billing i.e., **Products, supplies, and services that do not have CPT codes (HCPCS Level 2)** are not included in this table.

Additionally, this table contains [ICD-10-PCS](https://www.cms.gov/medicare/coding-billing/icd-10-codes) procedure codes which are not used for clinician billing but can contribute to the calculation of DRGs for hospital reimbursement and can also appear in the `hospital_diagnosis` table.

## Example
| hospitalization_id | billing_provider_id | performing_provider_id | procedure_code | procedure_code_format | procedure_billed_dttm         |
|--------------------|---------------------|------------------------|----------------|-----------------------|-------------------------------|
| HOSP1001           | BP123               | PP456                  | 36556          | cpt                   | 2024-01-01 08:00:00+00:00 UTC |
| HOSP1001           | BP123               | PP789                  | 32551          | cpt                   | 2024-01-01 10:00:00+00:00 UTC |
| HOSP1002           | BP234               | PP890                  | G0009          | hcpcs                 | 2024-01-05 09:30:00+00:00 UTC |
| HOSP1002           | BP234               | PP890                  | G0008          | hcpcs                 | 2024-01-05 11:00:00+00:00 UTC |
| HOSP1003           | BP345               | PP901                  | 36620          | cpt                   | 2024-01-10 07:00:00+00:00 UTC |
