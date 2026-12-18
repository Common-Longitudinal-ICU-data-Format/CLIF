---
table: position
maturity: beta
poc: Chad Hochberg, MD
---

## Description

The position table is a long form (one position per row) longitudinal table that captures all documented position changes of the patient. The table is designed for the explicit purpose of constructing the `position_category` CDE and identifying patients in prone position.

## Example
| hospitalization_id | recorded_dttm                 | position_name                                  | position_category |
|--------------------|-------------------------------|------------------------------------------------|-------------------|
| 84                 | 2123-06-20 00:00:00+00:00 UTC | Supine–turn R                                  | not_prone         |
| 84                 | 2123-06-20 06:00:00+00:00 UTC | Supine–turn L                                  | not_prone         |
| 84                 | 2123-06-20 12:00:00+00:00 UTC | Supine–back                                    | not_prone         |
| 84                 | 2123-06-20 16:00:00+00:00 UTC | Supine–turn R                                  | not_prone         |
| 84                 | 2123-06-20 20:00:00+00:00 UTC | Supine–back;Supine–turn intolerant             | not_prone         |
| 84                 | 2123-06-20 22:00:00+00:00 UTC | Supine–turn intolerant,microturn L             | not_prone         |
| 84                 | 2123-06-20 00:00:00+00:00 UTC | Supine–turn intolerant,microturn L;Supine–back | not_prone         |
| 84                 | 2123-06-20 01:10:00+00:00 UTC | 30 Degrees                                     | not_prone         |
