---
table: microbiology_susceptibility
maturity: beta
poc: Kevin Buell, MBBS & Aartik Sarma, MD
---

## Description

This table is used to store the susceptibility results of the organisms identified in the `Microbiology Culture`.

## Example
| organism_id | antimicrobial_name             | antimicrobial_category  | sensitivity_name           | susceptibility_name      | susceptibility_category |
|-------------|--------------------------------|-------------------------|----------------------------|--------------------------|-------------------------|
| 1           | avycex (ceftazidime/avibactam) | ceftazidime_avibactam   | 8 MIC                      | susceptible              | susceptible             |
| 1           | amoxicillin clavulanic acid    | amoxicillin_clavulanate | \< 0.1 ug/mL               | susceptible              | susceptible             |
| 1           | meropenem                      | meropenem               | indeterminate              | indeterminate            | indeterminate           |
| 1           | ampicillin 500mg               | ampicillin              | \> 0.5 ug/mL               | resistant                | non_susceptible         |
| 2           | unasyn                         | ampicillin_sulbactam    | susceptible dose dependent | susceptible              | susceptible             |
| 2           | Ertapenem                      | ertapenem               | not reported               | NA                       | na                      |
| 2           | Vancomycin (non-Cdiff)         | vancomycin              | \> 0.25 ug/mL              | non susceptible, caution | non_susceptible         |
