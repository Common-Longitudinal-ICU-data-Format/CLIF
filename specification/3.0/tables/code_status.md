---
table: code_status
maturity: beta
poc: Nathan Mesfin, MD
---

## Description

This table should represent what the clinician intends for the patients’ limitations in care, not just what the EHR banner displays. It is **NOT** always equivalent to the code status display name in the EHR.

## Notes
- Sites will need to identify their code status orders. Additionally, sites may have separate orders for “comfort measures only” not found within the code status order that, if available, should be pulled to map it to `and` (Allow Natural Death).

## Example
| patient_id | start_dttm                    | code_status_name   | code_status_category |
|------------|-------------------------------|--------------------|----------------------|
| 123451     | 2024-12-01 08:30:00+00:00 UTC | Do Not Resuscitate | dnr                  |
| 123452     | 2024-12-02 14:00:00+00:00 UTC | Do Not Intubate    | dnr_or_dni           |
| 123451     | 2024-12-03 10:15:00+00:00 UTC | Full Code          | full                 |
