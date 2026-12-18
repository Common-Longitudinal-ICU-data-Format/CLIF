---
table: medication_admin_continuous
maturity: beta
poc: Chad Hochberg, MD
---

## Description

This table captures medications administered at a rate over time, with NO set dose to be given. Examples include vasopressors, sedation, and paralysis drips. Multiple observations capture how the medication rate varies over time.

The medication admin continuous table is a long-form (one medication administration record per) longitudinal table designed for continuous infusions of common ICU medications such as vasopressors and sedation (Boluses of these drugs should be recorded in `med_admin_intermittent`). Note that it only reflects dose changes of the continuous medication and does not have a specific “end_time” variable to indicate the medication being stopped. The end of a continuous infusion should be recorded as a new row with med_dose = 0 and an appropriate mar_action_name (e.g. “stopped” or “paused”).

## Notes
- Include combination medications when mapping medication names to respective categories. Eg. `ACETAMIN-CALCIUM-MAG-CAFFEINE ORAL` -\> `acetaminophen`
- Include trial drugs when mapping medication names to respective categories… Eg. `ACETAMINOPHEN (IRB 140122) 325 MG ORAL TAB` -\> `acetaminophen`
- In 3.0, the `med_dose_unit` is **standardized per `med_category`** — every `med_category` in the [continuous mCIDE](https://github.com/Common-Longitudinal-ICU-data-Format/CLIF/blob/main/mCIDE/medication_admin_continuous/clif_medication_admin_continuous_med_categories.csv) is tied to one dose unit (e.g. `mcg/hr` for `fentanyl`). Raw EHR rates should be converted into the category-specific unit.
- The kg-adjusted or weight-naive alternative of that unit is also accepted, so sites using it do not need to force a conversion (e.g. `mcg/kg/min` where the category lists `mcg/min`).
- A per-pound (or any other non-kg) weight basis is not accepted: for `epinephrine`, whose listed unit is `mcg/min`, the only alternative is `mcg/kg/min`, and `mcg/lb/min` must be converted.

## Example
| hospitalization_id | med_order_id | administering_provider_id | admin_dttm                    | med_name                                                       | med_category  | med_group       | med_route_name | med_route_category | med_dose | med_dose_unit | rx_norm_code | volume_infusion_rate | volume_infusion_rate_unit | mar_action_name | mar_action_category | mar_action_group |
|--------------------|--------------|---------------------------|-------------------------------|----------------------------------------------------------------|---------------|-----------------|----------------|--------------------|----------|---------------|--------------|----------------------|---------------------------|-----------------|---------------------|------------------|
| 792391             | ORD1001      | PROV2087                  | 2123-11-13 12:28:00+00:00 UTC | PROPOFOL 10 MG/ML INTRAVENOUS EMULSION                         | propofol      | sedation        | Intravenous    | NA                 | 75.0000  | mcg/kg/min    | 8782         | 45.0                 | ml/hr                     | New Bag         | going               | administered     |
| 792391             | ORD1002      | PROV2087                  | 2123-11-13 13:49:00+00:00 UTC | REMIFENTANIL CONTINUOUS IV (ANESTHESIA)                        | remifentanil  | sedation        | NA             | NA                 | 0.0500   | mcg/kg/min    | 73032        | 12.5                 | ml/hr                     | New Bag         | going               | administered     |
| 792391             | ORD1001      | PROV2087                  | 2123-11-13 14:03:00+00:00 UTC | PROPOFOL 10 MG/ML INTRAVENOUS EMULSION                         | propofol      | sedation        | Intravenous    | NA                 | 0.0000   | mcg/kg/min    | 8782         | 0.0                  | ml/hr                     | Stopped         | stop                | not_administered |
| 370921             | ORD2001      | PROV3391                  | 2123-02-12 03:07:00+00:00 UTC | PHENYLEPHRINE 5 MG/50 ML (100 MCG/ML) IN 0.9 % SODIUM CHLORIDE | phenylephrine | vasoactive     | Intravenous    | NA                 | 20.0000  | mcg/min       | 8163         | 10.0                 | ml/hr                     | New Bag         | going               | administered     |
| 370921             | ORD2001      | PROV3391                  | 2123-02-12 03:14:00+00:00 UTC | PHENYLEPHRINE 5 MG/50 ML (100 MCG/ML) IN 0.9 % SODIUM CHLORIDE | phenylephrine | vasoactive     | Intravenous    | NA                 | 50.0000  | mcg/min       | 8163         | 25.0                 | ml/hr                     | Rate Change     | dose_change         | administered     |
| 702344             | ORD3001      | PROV5502                  | 2123-04-27 04:30:00+00:00 UTC | HEPARIN (PORCINE) 25,000 UNIT/250 ML IN 0.45 % SODIUM CHLORIDE | heparin       | anticoagulation | Intravenous    | NA                 | 18.0000  | units/kg/hr   | 5224         | 18.0                 | ml/hr                     | New Bag         | going               | administered     |
