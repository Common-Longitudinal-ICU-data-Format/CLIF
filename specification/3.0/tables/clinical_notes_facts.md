---
table: clinical_notes_facts
maturity: alpha
poc: J.C. Rojas, MD
---

## Description

The `clinical_notes_facts` table captures the metadata about clinical notes. It deliberately stores **only metadata** — the note text itself is not held in CLIF.

**Just-in-time note provisioning**:

Clinical note text is **not** stored in CLIF. Instead, notes are provisioned **“just in time”** — that is, **on-demand** — by directly querying each site’s Clinical Data Warehouse (CDW) via SQL or API at the moment the text is needed for a given study. The `clinical_notes_facts` table provides the metadata index used to identify exactly which notes (and which revisions) to pull.

To simplify downstream pipelines, provisioned notes are extracted as **plain text files** using a standardized naming convention:

    [hospitalization_id]__[note_id]_[revision_id].txt

This keeps text-heavy workloads out of the core CLIF tables while preserving a deterministic, revision-aware mapping back to the metadata in `clinical_notes_facts`.

## Notes
- The `revision_id` is rank-ordered per `(hospitalization_id, note_id)` by `revision_dttm` ascending
- The triplet `(hospitalization_id, note_id, revision_id)` matches the `[hospitalization_id]__[note_id]_[revision_id].txt` naming convention used for just-in-time provisioned note text

## Example
| hospitalization_id | author_id | note_id | note_type             | note_type_category  | note_status | cosigner_id | cosigner_specialty | note_author_specialty | revision_id | creation_dttm                 | revision_dttm                 | service_date                  |
|--------------------|-----------|---------|-----------------------|---------------------|-------------|-------------|--------------------|-----------------------|-------------|-------------------------------|-------------------------------|-------------------------------|
| 12345              | PROV001   | N001    | Progress Note         | progress_note       | incomplete  |             |                    | Critical Care         | 1           | 2024-12-01 08:00:00+00:00 UTC | 2024-12-01 08:00:00+00:00 UTC | 2024-12-01 00:00:00+00:00 UTC |
| 12345              | PROV001   | N001    | Progress Note         | progress_note       | signed      | PROV010     | Critical Care      | Critical Care         | 2           | 2024-12-01 08:00:00+00:00 UTC | 2024-12-01 12:45:00+00:00 UTC | 2024-12-01 00:00:00+00:00 UTC |
| 12345              | PROV002   | N002    | Discharge Summary     | discharge_summary   | co-signed   | PROV011     | Pulmonology        | Internal Medicine     | 1           | 2024-12-03 14:00:00+00:00 UTC | 2024-12-03 14:00:00+00:00 UTC | 2024-12-03 00:00:00+00:00 UTC |
| 67890              | PROV003   | N003    | PT Initial Evaluation | therapy_note        | signed      |             |                    | Physical Therapy      | 1           | 2024-11-28 09:30:00+00:00 UTC | 2024-11-28 09:30:00+00:00 UTC | 2024-11-28 00:00:00+00:00 UTC |
| 67890              | PROV004   | N004    | ID Consult            | consult_note        | addendum    |             |                    | Infectious Diseases   | 1           | 2024-11-28 14:00:00+00:00 UTC | 2024-11-28 14:00:00+00:00 UTC | 2024-11-28 00:00:00+00:00 UTC |
| 67890              | PROV005   | N005    | Death Pronouncement   | death_pronouncement | signed      |             |                    | Critical Care         | 1           | 2024-11-29 03:15:00+00:00 UTC | 2024-11-29 03:15:00+00:00 UTC | 2024-11-29 00:00:00+00:00 UTC |
