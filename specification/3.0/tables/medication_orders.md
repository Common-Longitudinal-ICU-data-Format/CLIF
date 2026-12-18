---
table: medication_orders
maturity: alpha
poc: Anna Barker, MD, PhD
---

## Description

This table records the ordering (not administration) of medications. The table is in long form (one medication order per row) longitudinal table. Linkage to the `medication_admin_continuous` and `medication_admin_intermittent` tables is through the `med_order_id` field.

## Example
| hospitalization_id | med_order_id | ordering_provider_id | order_start_dttm              | order_end_dttm                | ordered_dttm                  | med_name                        | med_category   | med_group     | med_order_status_name | med_order_status_category | med_route_name | med_dose | med_dose_unit | rx_norm_code | med_frequency  | prn |
|--------------------|--------------|----------------------|-------------------------------|-------------------------------|-------------------------------|---------------------------------|----------------|---------------|-----------------------|---------------------------|----------------|----------|---------------|--------------|----------------|-----|
| 12345              | 456789       | PROV001              | 2023-10-01 14:00:00+00:00 UTC | 2023-10-02 14:00:00+00:00 UTC | 2023-10-01 13:30:00+00:00 UTC | Norepinephrine 8 mg/250 mL      | norepinephrine | vasoactive | active                | ongoing                   | Intravenous    | 8.0      | mg/mL         | 7512         | Continuous     | 0   |
| 12346              | 456790       | PROV002              | 2023-10-01 16:00:00+00:00 UTC | 2023-10-02 10:00:00+00:00 UTC | 2023-10-01 15:30:00+00:00 UTC | Vancomycin 1 g IV               | vancomycin     | cms_sepsis_qualifying_antibiotics | active                | ongoing                   | Intravenous    | 1.0      | g             | 11124        | Every 12 hours | 0   |
| 12347              | 456791       | PROV003              | 2023-10-02 08:00:00+00:00 UTC | 2023-10-03 08:00:00+00:00 UTC | 2023-10-02 07:30:00+00:00 UTC | Furosemide 40 mg IV             | furosemide     | diuretic | discontinued          | discontinued              | Intravenous    | 40.0     | mg            | 4603         | Once Daily     | 0   |
| 12348              | 456792       | PROV004              | 2023-10-02 12:00:00+00:00 UTC | 2023-10-02 18:00:00+00:00 UTC | 2023-10-02 11:45:00+00:00 UTC | Insulin Regular 100 units/mL SC | insulin_regular | endocrine | held                  | held                      | Subcutaneous   | 100.0    | units/mL      | 253182       | As Needed      | 1   |
| 12349              | 456793       | PROV005              | 2023-10-03 08:00:00+00:00 UTC | 2023-10-03 20:00:00+00:00 UTC | 2023-10-03 07:30:00+00:00 UTC | Acetaminophen 1 g PO            | acetaminophen  | analgesia | active                | ongoing                   | Oral           | 1.0      | g             | 161          | Every 6 hours  | 0   |
| 12350              | 456794       | PROV006              | 2023-10-03 10:00:00+00:00 UTC | 2023-10-03 18:00:00+00:00 UTC | 2023-10-03 09:45:00+00:00 UTC | Heparin 5,000 units SC          | heparin        | anticoagulation | active                | ongoing                   | Subcutaneous   | 5000.0   | units         | 5224         | Every 8 hours  | 0   |
| 12351              | 456795       | PROV007              | 2023-10-03 14:00:00+00:00 UTC | 2023-10-03 22:00:00+00:00 UTC | 2023-10-03 13:30:00+00:00 UTC | Morphine Sulfate 2 mg IV        | morphine       | analgesia | active                | ongoing                   | Intravenous    | 2.0      | mg            | 7052         | As Needed      | 1   |
| 12352              | 456796       | PROV008              | 2023-10-03 20:00:00+00:00 UTC | 2023-10-04 08:00:00+00:00 UTC | 2023-10-03 19:45:00+00:00 UTC | Dexamethasone 10 mg IV          | dexamethasone  | steroid | active                | ongoing                   | Intravenous    | 10.0     | mg            | 3264         | Once Daily     | 0   |
