# CLIF repo rules

## Keep skills in sync with mCIDE CSVs

If any CSV under `mCIDE/` changes (added, removed, or edited categories, examples, or columns), also update the skills in the same change:

1. Run `skills/build_skill.sh` to regenerate the bundled vocabularies and `skills/mcide-mapper.zip`. Use `--check` to confirm the zip is current (exit 1 means stale).
2. If the change affects mapping behavior (new or renamed `med_category`, dose units, disambiguation rules), update the hand-written docs in `skills/mcide-mapper/` (`SKILL.md`, `reference/*.md`) too.
3. Commit the rebuilt zip together with the CSV change.
