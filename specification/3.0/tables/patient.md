---
table: patient
maturity: beta
poc: Pat Lyons, MD
---

## Description

This table contains demographic information about the patient that does not vary between hospitalizations. It is inspired by the OMOP [Person](https://ohdsi.github.io/CommonDataModel/cdm54.html#person) table

## Example
| patient_id | race_name                 | race_category             | ethnicity_name                            | ethnicity_category | sex_name | sex_category | birth_date | death_dttm | language_name | language_category | language_interpreter |
|------------|---------------------------|---------------------------|-------------------------------------------|--------------------|----------|--------------|------------|------------|---------------|-------------------|----------------------|
| 132424     | Black or African-American | black_or_african_american | Not Hispanic, Latino/a, or Spanish origin | non_hispanic       | Male     | male         | 2145-05-09 | NA         | English       | english           | 0                    |
| 132384     | White                     | white                     | Not Hispanic, Latino/a, or Spanish origin | non_hispanic       | Female   | female       | 2145-03-30 | NA         | English       | english           | 0                    |
| 542367     | Black or African-American | black_or_african_american | Not Hispanic, Latino/a, or Spanish origin | non_hispanic       | Male     | male         | 2145-01-29 | NA         | Spanish       | spanish           | 1                    |
| 989862     | White                     | white                     | Not Hispanic, Latino/a, or Spanish origin | non_hispanic       | Female   | female       | 2145-11-06 | NA         | English       | english           | 0                    |
| 428035     | More than one Race        | other                     | Not Hispanic, Latino/a, or Spanish origin | non_hispanic       | Male     | male         | 2145-10-13 | NA         | Mandarin      | chinese           | 1                    |
