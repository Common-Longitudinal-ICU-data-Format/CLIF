---
table: hospitalization
maturity: beta
poc: Nicholas Ingraham, MD
---

## Description

The hospitalization table contains information about each hospitalization event. Each row in this table represents a unique hospitalization event for a patient. This table is inspired by the [visit_occurance](https://ohdsi.github.io/CommonDataModel/cdm54.html#visit_occurrence) OMOP table but is specific to inpatient hospitalizations (including those that begin in the emergency room).

## Notes
- If a patient is discharged to Home/Hospice, then `discharge_category == hospice`.
- **Mortality Outcomes**: Mortality is identified by `discharge_category == "expired"`. Some studies also include `discharge_category == "hospice"` (i.e., both “expired” and “hospice”) when defining death outcomes.
- The geographical indicators (`zipcode_nine_digit`, `zipcode_five_digit`, `census_block_code`, `census_block_group_code`, `census_tract`, `state_code`, `county_code`) should be added if they are available in your source dataset. `zipcode_nine_digit` is preferred over `zipcode_five_digit`, and `census_block_code` is ideal for census based indicators. The choice of geographical indicators may differ depending on the project.
- If a patient is transferred between different hospitals within a health system, a new `hospitalization_id` should be created.
- If a patient is initially seen in an ER in hospital A and then admitted to inpatient status in hospital B, one `hospitalization_id` should be created for data from both stays.
- A `hospitalization_joined_id` can also be created from a CLIF table from contiguous `hospitalization_ids`.
- **Geo-based Indices (ADI, SVI):**
  - *ADI*: Calculate the Area Deprivation Index at the census **block-group** level. Provide `census_block_group_code` when possible, or `zipcode_nine_digit` (9-digit ZIP) that can be cross-walked to a block group. Avoid using 5-digit ZIP or census-tract values for ADI—they are not validated and will add error.
  - *SVI*: The Social Vulnerability Index is published at `census_tract` (full 11-digit FIPS).

## Example
| patient_id | hospitalization_id | hospitalization_joined_id | admission_dttm                | discharge_dttm                | age_at_admission | admission_type_name            | admission_type_category | discharge_name                                      | discharge_category | zipcode_nine_digit | zipcode_five_digit | census_block_code | census_block_group_code | census_tract | state_code | county_code | fips_version |
|------------|--------------------|---------------------------|-------------------------------|-------------------------------|------------------|--------------------------------|-------------------------|-----------------------------------------------------|--------------------|--------------------|--------------------|-------------------|-------------------------|--------------|------------|-------------|--------------|
| 101001     | 12345678           | 22334455                  | 2024-11-01 08:15:00+00:00 UTC | 2024-11-04 14:30:00+00:00 UTC | 65               | Direct admission               | direct                  | Discharged to Home or Self Care (Routine Discharge) | home               | 606370000          | 60637              | 170313202001012   | 170313202001            | 17031320200  | 17         | 17031       | 2020         |
| 101002     | 87654321           | 22334455                  | 2024-11-04 15:00:00+00:00 UTC | 2024-11-07 11:00:00+00:00 UTC | 72               | Transfer from another hospital | osh                     | Transferred to Acute Inpatient Rehab Facility       | acute_ip_rehab     | 463110000          | 46311              | 170313301002005   | 170313301002            | 17031330100  | 17         | 17031       | 2020         |
| 101003     | 11223344           | 11223344                  | 2024-10-20 07:45:00+00:00 UTC | 2024-10-22 10:20:00+00:00 UTC | 59               | Pre-op surgical                | elective                | Expired                                             | expired            | 604460000          | 60446              | 170313401003021   | 170313401003            | 17031340100  | 17         | 17031       | 2020         |
