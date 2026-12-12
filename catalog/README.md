# Catalogue

## `evaluations.csv` (one row per assessment-year)

| column | meaning |
|---|---|
| `eval_id` | e.g. `ECE2015`, `ENLA2024` |
| `family` | `national_sample`, `ece_census`, `longitudinal_panel`, `virtual_study`, `enla` |
| `objective` | main purpose of the assessment, as stated by UMC/MINEDU |
| `period` | `historic_pre2007`, `ece_2007_2019`, `pandemic`, `post_pandemic` |
| `status` | `applied`, `suspended`, `cancelled` |
| `grades` | grades assessed; `P` primaria, `S` secundaria, `-EIB` intercultural bilingual schools |
| `n_students_evaluated_total`, `n_schools_total` | totals as reported (`~` = approximate) |
| `main_sources` | `;`-separated URLs |

## `components.csv` (one row per assessment x grade x modality)

| column | meaning |
|---|---|
| `component_id` | `<eval_id>_<grade>`, e.g. `ECE2016_2P`, `ECE2018_4P-EIB` |
| `grade_seq` | years of schooling: primaria 1–6, secundaria 1–5 → 7–11 |
| `modality` | `EBR` (regular) or `EIB` (intercultural bilingual) |
| `scope` | `census`, `sample`, `sample_virtual` |
| `areas` | areas or competencies assessed, as named by UMC |
| `target_population` | who the assessment was meant to cover |
| `representativeness` | levels at which results are representative: national, regional, UGEL, strata, school |
| `n_students`, `n_schools` | number assessed |
| `coverage_students_pct`, `coverage_schools_pct` | share of the target population actually assessed |
| `reporting` | `norm-referenced` or `criterion-referenced` |
| `measurement_model` | `classical test theory` or `IRT (Rasch)` |
| `comparability_group` | see `docs/comparability.md` |
| `source` | main source for the row |

## `cohorts.csv` (generated)

Pairs of components a student progressing on time would sit. `linkage` is `census-census`, `census-sample` or `sample-sample`; `documented_link` gives the source where MINEDU has reported a link between the two. See `docs/cohorts.md`.

## `variables.csv`

One row per assessment and instrument: grades, informant, main sociodemographic variables, school-level variables, derived indices (scores, weights, SES indices) and the documentation they come from.
