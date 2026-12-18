# CLIF specification PDFs

PDF descriptions of the CLIF data model, one document per version and maturity tier.

| Version | Tier | PDF |
|---|---|---|
| 3.0 | Beta (15 tables): the versioned data model, locked at release | [`3.0/CLIF_3.0_beta_tables.pdf`](3.0/CLIF_3.0_beta_tables.pdf) |
| 3.0 | Alpha (16 tables): provisional, not part of the versioned data model | [`3.0/CLIF_3.0_alpha_tables.pdf`](3.0/CLIF_3.0_alpha_tables.pdf) |

Alpha tables exist at one or more sites but are unstable: they can change without a new CLIF version, and the alpha PDF says so on its cover and in its overview. Concept tables get no PDF because they are early drafts that are usually far from implemented; `tables.yaml` marks the tier `pdf: false` and the build script refuses it.

Each table section covers the table's purpose, every column (type, definition, permissible values), usage notes, an example, and the mCIDE vocabularies its standardized columns use. The overview covers maturity levels, versioning, and conventions shared by all tables.

## Where the content comes from

The PDFs are generated. Don't edit them by hand; edit the sources and rebuild.

| Content | Source |
|---|---|
| Columns, data types, definitions, permissible values | `ddl/<version>/CLIF<version>_MYSQL_ddl.sql` |
| Vocabulary values, units, groups | `mCIDE/**/*.csv` (the files linked from the DDL) |
| Maturity tier and point of contact for each table | `specification/<version>/tables.yaml` |
| Introductory text (about CLIF, maturity, conventions) | `specification/<version>/overview.md` |
| Table description, notes, example | `specification/<version>/tables/<table>.md` |

The table description, notes, and example text started as a copy of the [CLIF 3.0 data dictionary](https://clif-icu.com/data-dictionary/data-dictionary-3.0.0). Example values were corrected where they no longer matched the 3.0 mCIDE.

Per-tier cover text (title, subtitle, page header, and a notice call-out) is also set in `tables.yaml`.

### Table content files

Each `tables/<table>.md` file has YAML front matter and up to three kinds of `##` sections:

```markdown
---
table: vitals
maturity: beta
poc: Catherine Gao, MD
---

## Description
One or more paragraphs.

## Notes
- Bullets, `code`, **bold**, *italic*, [links](https://...), ### sub-headings and pipe tables are supported.

## Example
| hospitalization_id | recorded_dttm | ... |
|---|---|---|
| 20010012 | 2024-12-01 08:00:00+00:00 UTC | ... |
```

Any `##` section other than Description and Example is rendered after the column table, under its own heading. Examples wider than 8 columns are transposed so they fit on the page.

## Building

```bash
pip install -r specification/requirements.txt
```

```bash
python specification/build_spec_pdf.py --version 3.0 --tier beta
```

```bash
python specification/build_spec_pdf.py --version 3.0 --tier alpha
```

Validate the inputs without writing a PDF (exits 1 on any problem):

```bash
python specification/build_spec_pdf.py --version 3.0 --tier beta --check
```

```bash
python specification/build_spec_pdf.py --version 3.0 --tier alpha --check
```

`--check` confirms that every table in the tier exists in the DDL, that every linked mCIDE file exists, that example columns match the DDL, and that example values in standardized columns (including per-category units) are permitted by the mCIDE.

Rebuild the PDFs whenever the DDL, an mCIDE CSV, or a file under `specification/` changes, and commit them with that change. Both PDFs share `overview.md`, `tables.yaml` and the build script, so a change to any of those affects both.
