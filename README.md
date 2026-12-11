# National learning assessments in Peru

A descriptive catalogue of the national standardized learning assessments run in Peru by the Ministry of Education (UMC-MINEDU), from the historic assessments of 1996–2006 to the ECE (2007–2019) and the ENLA (2023–). For each assessment it records:

- its objective, and which grades and curricular areas or competencies were assessed;
- the target population, whether it was a census or a sample, and how much of the target population was actually reached;
- the main sociodemographic variables collected;
- whether results can be compared with other years (comparability groups);
- which cohorts can be followed across assessments in different grades.

The repository does not contain microdata.

**Scope:** national assessments designed and run in Peru, and their antecedents. International studies with Peruvian samples (PISA, LLECE/ERCE) are out of scope.

## Contents

```
catalog/
  evaluations.csv   one row per assessment-year (29): objective, status, grades, totals, sources
  components.csv    one row per assessment x grade x modality (63): areas, target population,
                    census/sample, coverage, comparability group, source
  variables.csv     instruments and main sociodemographic variables by assessment
  cohorts.csv       pairs of components that follow the same cohort (generated)
  README.md         column definitions
docs/
  timeline.md       grade x year grid of all assessments (generated)
  comparability.md  which results can be compared, and the main breaks
  cohorts.md        cohorts that can be tracked across assessments
  evaluations/      notes on individual assessments (EN 2001, EN 2004)
  content.md        objective, population, competencies and variables of each assessment
scripts/
  build_cohorts.py  components.csv -> cohorts.csv
  build_timeline.py components.csv -> docs/timeline.md
```

## Access to the microdata

The ECE, EM and ENLA databases are not published openly. They can be requested from MINEDU through its digital document desk: [enlinea.minedu.gob.pe](https://enlinea.minedu.gob.pe/) → *Mesa de Partes digital* → *Ingresa por primera vez* → *Nuevo trámite*.

## Periods

| Period | Assessments | Design |
|---|---|---|
| Historic (1996–2006) | CRECER 1996, CRECER 1998, EN 2001, EN 2004, ECE 2006 | National samples with different grades and frameworks each time; ECE 2006 a first census attempt that reached 44% of students |
| ECE era (2007–2019) | ECE 2007–2016, 2018, 2019; EM 2013, 2018, 2019; Estudio Longitudinal de Primaria | Census of 2P (2007–2016), 2S (2015–2019) and 4P (2016, 2018), plus sample assessments |
| Pandemic (2020–2021) | EVA 2021 | No in-person assessment; virtual study on a connected sample |
| ENLA era (2022–) | EM 2022, ENLA 2023–2025 | Mostly samples; 4P census in 2024 |

See [docs/timeline.md](docs/timeline.md) for the full grid.

## Status

Fields marked "to confirm" in the catalogue still need checking against each assessment's technical report. Coverage figures (share of the target population actually assessed) are filled in only where a source was found; completing them is the next step.

## Updating

Edit `catalog/components.csv` or `catalog/evaluations.csv`, then run:

```bash
python scripts/build_cohorts.py
python scripts/build_timeline.py
```
