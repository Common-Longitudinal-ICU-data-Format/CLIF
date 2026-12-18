---
table: misc_icu_orders
maturity: alpha
poc: William Parker, MD, PhD & Bhakti Patel, MD
---

## Description

The `misc_icu_orders` table captures miscellaneous ICU orders that are not consults/services — operational orders and procedures such as EEG, restraints, wound care, out-of-bed (OOB) activity, Foley placement, and extubation. It shares the same fields as `consult_orders` and differs only in the kinds of orders it contains.

## Notes
- This table, together with `consult_orders`, replaces the former `key_icu_orders` table ([issue \#218](https://github.com/Common-Longitudinal-ICU-data-Format/CLIF/issues/218)).
- `order_status_category` standardizes the order lifecycle to `sent`, `completed`, `resulted`, or `canceled`.

## Example
| hospitalization_id | order_dttm                    | order_name               | order_category | order_status_name | order_status_category |
|--------------------|-------------------------------|--------------------------|----------------|-------------------|-----------------------|
| 12345              | 2024-12-15 10:00:00+00:00 UTC | Continuous EEG           | eeg            | Resulted          | resulted              |
| 67890              | 2024-12-16 14:30:00+00:00 UTC | Restraint Order          | restraints     | Completed         | completed             |
| 54321              | 2024-12-16 08:00:00+00:00 UTC | Foley Catheter Insertion | foley          | Completed         | completed             |
| 98765              | 2024-12-15 11:15:00+00:00 UTC | Out of Bed to Chair      | oob            | Sent              | sent                  |
| 11223              | 2024-12-17 09:45:00+00:00 UTC | Extubation Order         | extubation     | Completed         | completed             |
