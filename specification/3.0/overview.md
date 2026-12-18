## About CLIF

The Common Longitudinal ICU data Format (CLIF) is a common data model for observational research on critically ill patients across multiple health systems. CLIF is an encounter-centric relational format with a limited, clinically determined vocabulary, the minimum Common ICU Data Elements (mCIDE), for vitals, labs, medications, patient locations, respiratory support and other care processes. It prioritizes completeness of routine clinical data, temporal granularity, and consistently measured clinical outcomes.

This document describes the tables of the CLIF 3.0 data model at one maturity level. For each table it gives the table's purpose, every column with its data type, definition and permissible values, usage notes, an example, and the mCIDE vocabularies its standardized columns draw from.

## Maturity and versioning

Every CLIF table carries a maturity level: **concept**, **alpha**, **beta**, **stable** or **mature**. CLIF follows semantic versioning (Major.Minor.Patch):

- **Major**: breaking changes to existing table schemas (requires unanimous Steering Committee consensus).
- **Minor**: any addition, such as new tables, alpha tables promoted to beta, new fields, or new mCIDE values.
- **Patch**: documentation error corrections only, with no change to the tables.

Once a version is released, its beta tables are locked: nothing existing is renamed, removed or redefined. Adding to a released beta table (new mCIDE values, new columns, or anything else that extends the table without changing what already exists) requires a new minor version. Alpha and concept tables are never locked; changes to them do not require a new version and are not covered by the version's stability guarantee.

CLIF 3.0 was released for its beta tables. The 3.0 table model as a whole is currently alpha and will move to beta once sites start running Table One.

## Conventions used in every table

- **`_name` and `_category` columns.** A `*_name` column stores the original string from the source EHR and is not used for analysis. Its paired `*_category` column maps that string to the standardized mCIDE vocabulary. `*_group` columns roll categories up into broader classes.
- **mCIDE values** are lowercase `snake_case` (for example `imv`, `non_hispanic`, `l_and_d`, `dnr_or_dni`). Only the values listed in the mCIDE files are permissible in standardized columns.
- **Datetimes.** All `*_dttm` columns must be timezone-aware and set to UTC, formatted `YYYY-MM-DD HH:MM:SS+00:00`.
- **Units.** Numeric results are stored in the unit the specification defines for their category (for example, a lab's reference unit or a medication's dose unit). Values recorded in other units must be converted during ETL.
- **Missing values.** Empty or whitespace-only strings should be converted to null, the native null of your language or package.
- **Scope.** CLIF tables are restricted to inpatient hospitalizations, including those that begin in the emergency department.
- **Raw values.** Load values as recorded in the source EHR. Outlier handling and reference ranges are not part of the CLIF ETL specification; they are applied downstream.
