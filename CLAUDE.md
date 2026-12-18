# CLIF repo rules

## Keep skills in sync with mCIDE CSVs

If any CSV under `mCIDE/` changes (added, removed, or edited categories, examples, or columns), also update the skills in the same change:

1. Run `skills/build_skill.sh` to regenerate the bundled vocabularies and `skills/mcide-mapper.zip`. Use `--check` to confirm the zip is current (exit 1 means stale).
2. If the change affects mapping behavior (new or renamed `med_category`, dose units, disambiguation rules), update the hand-written docs in `skills/mcide-mapper/` (`SKILL.md`, `reference/*.md`) too.
3. Commit the rebuilt zip together with the CSV change.

## Keep specification PDFs in sync

If the DDL, an mCIDE CSV, or anything under `specification/` changes, rebuild the affected PDFs in the same change:

1. For each tier (`beta` and `alpha`), run `python specification/build_spec_pdf.py --version 3.0 --tier <tier> --check` and fix any reported problem (e.g. an example value no longer in the mCIDE).
2. Run `python specification/build_spec_pdf.py --version 3.0 --tier <tier>` for both tiers and commit the rebuilt PDFs with the change.
3. Concept tables intentionally have no PDF.
