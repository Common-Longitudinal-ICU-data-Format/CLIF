---
table: scores
maturity: alpha
poc: J.C. Rojas, MD
---

## Description

The `scores` table is a long-form (one score event per row) longitudinal table that captures predictive-score outputs emitted by clinical scoring models defined in `model_registry`. Models such as the Epic Deterioration Index typically emit a value every ~15 minutes per active hospitalization, so this table can grow to hundreds of millions of rows per site; keeping it normalized to `model_registry` for metadata is intentional.

## Notes
- Join `scores` to `model_registry` on `model_id` to resolve the model name, category, version, and live status.
- A row does not imply that an alert was triggered. Threshold-derived alert categories are project-specific and resolved in code, not stored here.
- All `recorded_dttm` values must be timezone-aware UTC.
- Sites with very large score volumes are encouraged to partition the on-disk parquet by `model_id` (or `model_id` and date) to keep query costs manageable.

## Example
| model_id | hospitalization_id | recorded_dttm                 | score_value |
|----------|--------------------|-------------------------------|-------------|
| SYS-001  | 90210              | 2023-07-12 08:15:00+00:00 UTC | 34.7        |
| SYS-001  | 90210              | 2023-07-12 08:30:00+00:00 UTC | 36.2        |
| SYS-002  | 55443              | 2023-07-12 06:00:00+00:00 UTC | 18.0        |
| SYS-003  | 55443              | 2023-07-12 06:00:00+00:00 UTC | 0.275       |
