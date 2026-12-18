---
table: medication_admin_intermittent
maturity: beta
poc: Anna Barker, MD, PhD
---

## Description

This table captures medications administered as fixed doses at discrete time points. Examples include antibiotics, steroids, and other medications given as boluses or scheduled doses. Each row represents ONE observation for each medication administered.

This table has exactly the same schema as [`medication_admin_continuous`](#medication-admin-continuous). The consortium decided to separate the medications that are administered intermittently from the continuously administered medications. In 3.0, the `med_dose_unit` is **standardized per `med_category`** — every `med_category` in the [intermittent mCIDE](https://github.com/Common-Longitudinal-ICU-data-Format/CLIF/blob/main/mCIDE/medication_admin_intermittent/clif_medication_admin_intermittent_med_categories.csv) is tied to a fixed dose unit drawn from a closed set: `mg`, `g`, `mcg`, `mmol`, `ml`, `meq`, `units`, `cells`. Raw EHR doses should be converted into the category-specific unit (e.g. an `ampicillin` row charted as `2000 mg` should be ingested as `2 g`).

## Notes
- Continuous medications are included in this table when given as boluses.
- The `med_dose_unit` constraint is per-category — sites cannot mix units within a single `med_category`.
- `med_group` is a work in progress. `cms_sepsis_qualifying_antibiotics` is a drug list with no route rule, so topical, irrigation, lock and inhaled rows (e.g. mupirocin, bacitracin irrigation, vancomycin lock, inhaled tobramycin) can carry it. Projects that identify sepsis events should count only systemic use: `med_route_category` of `iv`, `enteral` or `im`.

## Example
| hospitalization_id | med_order_id | administering_provider_id | admin_dttm                    | med_name                              | med_category            | med_group                         | med_route_name | med_route_category | med_dose | med_dose_unit | rx_norm_code | mar_action_name | mar_action_category | mar_action_group |
|--------------------|--------------|---------------------------|-------------------------------|---------------------------------------|-------------------------|-----------------------------------|----------------|--------------------|----------|---------------|--------------|-----------------|---------------------|------------------|
| 792391             | ORD1003      | PROV2087                  | 2123-11-13 12:28:00+00:00 UTC | ACETAMINOPHEN 1000 MG IV Q6H          | acetaminophen           | analgesia                         | Intravenous    | iv                 | 1000     | mg            | 161          | Given           | given        | administered     |
| 792391             | ORD1004      | PROV2087                  | 2123-11-13 14:00:00+00:00 UTC | CEFEPIME 2 GM IV Q8H                  | cefepime                | cms_sepsis_qualifying_antibiotics | Intravenous    | iv                 | 2        | g             | 20481        | Given           | given        | administered     |
| 370921             | ORD2002      | PROV3391                  | 2123-02-12 03:07:00+00:00 UTC | POTASSIUM CHLORIDE 40 MEQ IV PRN      | potassium_chloride      | fluids_electrolytes               | Intravenous    | iv                 | 40       | meq           | 8591         | Given           | given        | administered     |
| 702344             | ORD3002      | PROV5502                  | 2123-04-27 04:30:00+00:00 UTC | BLINATUMOMAB 28 MCG IV INFUSION       | blinatumomab            | other                             | Intravenous    | iv                 | 28       | mcg           | 1597258      | Given           | given        | administered     |
| 702344             | ORD3003      | PROV5502                  | 2123-04-27 06:00:00+00:00 UTC | AXICABTAGENE CILOLEUCEL 2X10^6 CAR+ T | axicabtagene_ciloleucel | car_t                             | Intravenous    | iv                 | 2000000  | cells         | 1987398      | Given           | given        | administered     |
