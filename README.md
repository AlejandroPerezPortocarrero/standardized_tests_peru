# standardized_tests_peru: National Learning Assessments in Peru, 1996–2025

A descriptive catalogue of the national standardized learning assessments run by Peru's Ministry of Education (Oficina de Medición de la Calidad de los Aprendizajes, UMC-MINEDU), from the first national sample in 1996 to the ENLA 2025: what each assessment set out to measure, which grades and competencies it covered, its target population and how much of it was reached, the main sociodemographic variables it collected, whether its results can be compared with other years, and which cohorts of students can be followed across assessments.

![National learning assessments in Peru, by grade and year](man/figures/timeline.png)

The repository contains no microdata.

## Motivation

Peru has assessed student learning at scale for three decades, but the assessments changed grades, curricular frameworks, scales and designs several times: four national samples between 1996 and 2004, a census of 2nd grade of primary from 2007, censuses of 2nd grade of secondary and 4th grade of primary from 2015–2016, a curricular break after 2016, the 2017 suspension and the pandemic gap, and a return to mostly sample designs with the ENLA. Using these data over time, or linking students across them, therefore requires knowing which assessment covered whom, on what, and on which scale.

For each assessment the catalogue records:

- **Objective**: the purpose stated by UMC/MINEDU.
- **Grades and competencies**: the curricular areas or competencies assessed in each grade, and for intercultural bilingual (EIB) schools the languages assessed.
- **Population and coverage**: target population, census or sample design, the levels at which results are representative (national, regional, UGEL, strata, school), and the number of students and schools assessed or the share of the target population reached.
- **Instruments and variables**: the associated-factors questionnaires (students, parents, teachers, principals, opportunity to learn, school guides) and the main sociodemographic variables they contain.
- **Comparability**: a comparability group for every grade and year; results in different groups should not be compared directly.
- **Cohorts**: pairs of assessments that the same cohort would sit when progressing on time, and the links MINEDU has itself reported.

## Coverage and known limitations

- **Scope**: national assessments designed and run in Peru, and their antecedents. International studies with Peruvian samples (PISA, LLECE/ERCE) are out of scope.
- **Assessments**: 29 assessment-years, 1996–2025, split into 63 grade-level components: CRECER 1996 and 1998, the Evaluaciones Nacionales 2001 and 2004, the ECE 2006–2019, the sample evaluations (EM) 2013, 2018, 2019 and 2022, the Estudio Virtual de Aprendizajes 2021, the Estudio Longitudinal de Primaria, and the ENLA 2023–2025. The suspended (2017) and cancelled (2020, EM 2021) operations are recorded too.
- **Historic assessments (before 2007)**: national samples with different grades and frameworks each time. CRECER 1996 and 1998 covered only urban polidocente completo schools and were norm-referenced tests built on classical test theory; EN 2001 and 2004 were national samples of public and private, urban and rural schools, including EIB schools, and moved to criterion-referenced tests scaled with Rasch models, as the ECE did from 2007. ECE 2006, the first census, reached 44% of students and is not nationally representative.
- **Coverage figures**: the share of the target population actually assessed is filled in only where a source reports it; for most years this still needs to be taken from the technical reports.
- **Sociodemographic variables**: documented in detail for the historic assessments from their codebooks; for the ECE, EM and ENLA they are still to be documented.
- **To confirm**: fields marked "to confirm" (e.g. scale linking across the 2016 curricular change, the 5S areas in 2025, the ELP round years) need checking against each technical report.

## Data structure

### Assessments (`catalog/evaluations.csv`)

| Field | Description |
|---|---|
| `eval_id` | Identifier, e.g. `CRECER1998`, `ECE2015`, `ENLA2024` |
| `year` | Year of application |
| `name_original` | Official name |
| `family` | `national_sample`, `ece_census`, `longitudinal_panel`, `virtual_study`, `enla` |
| `period` | `historic_pre2007`, `ece_2007_2019`, `pandemic`, `post_pandemic` |
| `status` | `applied`, `suspended`, `cancelled` |
| `administration` | `paper` or `virtual` |
| `objective` | Purpose stated by UMC/MINEDU |
| `grades` | Grades assessed (`P` primaria, `S` secundaria, `-EIB` intercultural bilingual) |
| `n_students_evaluated_total`, `n_schools_total` | Students and schools assessed, as reported |
| `main_sources`, `notes` | Sources and warnings |

### Grade-level components (`catalog/components.csv`)

One row per assessment, grade and modality.

| Field | Description |
|---|---|
| `component_id` | `<eval_id>_<grade>`, e.g. `ECE2016_2P`, `ECE2018_4P-EIB` |
| `level`, `grade`, `grade_seq` | Level, grade, and years of schooling (primaria 1–6, secundaria 7–11) |
| `modality` | `EBR` (regular) or `EIB` (intercultural bilingual) |
| `scope` | `census`, `sample` or `sample_virtual` |
| `areas` | Areas or competencies assessed, as named by UMC |
| `target_population` | Who the assessment was meant to cover |
| `representativeness` | Levels at which results are representative |
| `n_students`, `n_schools` | Number assessed |
| `coverage_students_pct`, `coverage_schools_pct` | Share of the target population reached |
| `reporting`, `measurement_model` | Norm- or criterion-referenced reporting, and classical test theory or IRT (Rasch); filled for 1996–2007 |
| `comparability_group` | Group of components that can be compared (see [docs/comparability.md](docs/comparability.md)) |
| `source`, `notes` | Source and warnings |

### Instruments and variables (`catalog/variables.csv`)

One row per assessment and instrument.

| Field | Description |
|---|---|
| `eval_id`, `grades` | Assessment and grades |
| `instrument`, `informant` | Test database or questionnaire, and who answers it |
| `sociodemographic_variables` | Main sociodemographic variables (sex, age, first language, household composition, parents' education and occupation, housing, assets, child work, preschool, grade repetition, …) |
| `school_variables` | School characteristics (department, area, public/private, polidocente/multigrado, stratum) |
| `derived_indices` | Scores, achievement levels, weights, socioeconomic indices |
| `source` | Documentation the information comes from |

### Cohorts (`catalog/cohorts.csv`)

One row per pair of components that a student progressing one grade per year would sit (generated by `scripts/build_cohorts.py`).

| Field | Description |
|---|---|
| `cohort_entry_1P` | Year the cohort entered 1st grade of primary |
| `from_component`, `to_component`, `years_apart` | The two components |
| `from_scope`, `to_scope`, `linkage` | Census or sample at each end (`census-census`, `census-sample`, `sample-sample`) |
| `period_break` | Whether the pair crosses the 2007 break |
| `documented_link` | Source where MINEDU reports results for the same students at both points |
| `full_chain` | All components the cohort sits |

Six cohorts are observed in a census at both ends, e.g. 2nd grade of primary in 2013 and 2nd grade of secondary in 2019; the longest chain is the cohort that entered 1st grade in 2015 (2P 2016, 4P 2018, 2S 2022, 5S 2025). See [docs/cohorts.md](docs/cohorts.md).

### Documentation

| File | Content |
|---|---|
| [docs/content.md](docs/content.md) | Objective, population, competencies and variables of each assessment |
| [docs/comparability.md](docs/comparability.md) | Which results can be compared, and the main breaks |
| [docs/cohorts.md](docs/cohorts.md) | Cohorts that can be followed across assessments |
| [docs/timeline.md](docs/timeline.md) | Grade × year grid (table version of the figure) |
| [docs/evaluations/](docs/evaluations/) | Notes on the Evaluaciones Nacionales 2001 and 2004 |

## Access to the microdata

The ECE, EM and ENLA databases are not published openly. They can be requested from MINEDU through its digital document desk: [enlinea.minedu.gob.pe](https://enlinea.minedu.gob.pe/) → *Mesa de Partes digital* → *Ingresa por primera vez* → *Nuevo trámite*.

## Rebuilding the outputs

`cohorts.csv`, `docs/timeline.md` and the figure are generated from `components.csv` and `evaluations.csv`:

```bash
python scripts/build_cohorts.py
python scripts/build_timeline.py
python scripts/plot_timeline.py   # needs matplotlib
```

## Sources

Ministerio de Educación del Perú, Oficina de Medición de la Calidad de los Aprendizajes (UMC). Documents in the MINEDU institutional repository (https://repositorio.minedu.gob.pe/):

- UMC (1996). *CRECER 96*. https://repositorio.minedu.gob.pe/handle/20.500.12799/401
- UMC (1998). *CRECER 98*. https://repositorio.minedu.gob.pe/handle/20.500.12799/372
- UMC (2004). *Cómo rinden los estudiantes peruanos en Comunicación y Matemática: resultados de la Evaluación Nacional 2001. Cuarto grado de primaria*. https://repositorio.minedu.gob.pe/handle/20.500.12799/9120
- UMC (2004). *Marco de trabajo de la Evaluación Nacional 2004*. https://repositorio.minedu.gob.pe/handle/20.500.12799/9265
- UMC (2005). *Evaluación Nacional del Rendimiento Estudiantil 2004. Informe pedagógico de resultados: formación ciudadana, quinto grado de secundaria*. https://repositorio.minedu.gob.pe/handle/20.500.12799/1136
- UMC (2009). *Evaluación Censal de Estudiantes 2009: informe para autoridades y especialistas de la UGEL*. https://repositorio.minedu.gob.pe/bitstream/20.500.12799/4041/1/InformeUGEL2009.pdf
- UMC (2012). *Evaluación Censal de Estudiantes 2011*. https://repositorio.minedu.gob.pe/handle/20.500.12799/1111
- UMC (2013). *Resultados de la Evaluación Censal de Estudiantes 2012*. https://repositorio.minedu.gob.pe/handle/20.500.12799/3933
- UMC (2014). *Reporte técnico de la Evaluación Censal de Estudiantes (ECE 2014): segundo y cuarto (EIB) de primaria*. https://repositorio.minedu.gob.pe/handle/20.500.12799/3837
- UMC (2016). *Resultados de la Evaluación Censal de Estudiantes 2015*. https://repositorio.minedu.gob.pe/handle/20.500.12799/4231
- UMC (2016). *Reporte técnico de la Evaluación Censal de Estudiantes (ECE 2015)*. https://repositorio.minedu.gob.pe/handle/20.500.12799/4630
- UMC (2016). *Informe de evaluación de Ciudadanía en sexto grado 2013*. https://repositorio.minedu.gob.pe/handle/20.500.12799/4640
- UMC (2017). *Informe de resultados de la Evaluación Censal de Estudiantes 2007–2015*. https://repositorio.minedu.gob.pe/handle/20.500.12799/5898
- UMC (2017). *Resultados de la Evaluación Censal de Estudiantes ECE 2016*. https://repositorio.minedu.gob.pe/handle/20.500.12799/9264 and https://repositorio.minedu.gob.pe/handle/20.500.12799/5359
- UMC (2019). *Resultados de la ECE 2018 y de la EM 2018*. https://repositorio.minedu.gob.pe/handle/20.500.12799/6588
- UMC (2019). *Reporte técnico de las Evaluaciones Censales y Muestrales de Estudiantes 2018*. https://repositorio.minedu.gob.pe/handle/20.500.12799/6669
- UMC (2019). *Reporte técnico de la Evaluación Muestral de Estudiantes (EM) 2018, 2.° grado de primaria*. https://repositorio.minedu.gob.pe/handle/20.500.12799/9133
- UMC (2020). *¿Qué aprendizajes logran nuestros estudiantes? Resultados de las evaluaciones nacionales de logros de aprendizaje 2019*. https://repositorio.minedu.gob.pe/handle/20.500.12799/6913
- UMC (2023). *Estudio Virtual de Aprendizajes (EVA) 2021*. https://umc.minedu.gob.pe/wp-content/uploads/2023/02/PPT-WEB-EVA.pdf
- UMC (2023). *Reporte técnico de la Evaluación Muestral de Estudiantes 2022*. https://repositorio.minedu.gob.pe/handle/20.500.12799/8947
- UMC (2023). *Evaluación Muestral de Estudiantes (EM) 2022: resultados*. https://repositorio.minedu.gob.pe/handle/20.500.12799/8918
- UMC (2024). *Reporte técnico de la Evaluación Nacional de Logros de Aprendizaje (ENLA) 2023*. https://repositorio.minedu.gob.pe/handle/20.500.12799/10650
- UMC (2024). *ENLA 2023: resultados de aprendizaje* (presentation). https://www.lampadia.com/wp-content/uploads/2024/05/Presentacion_de_logros_de_aprendizaje_ENLA_2023.pdf
- UMC (2025). *Reporte técnico de la Evaluación Nacional de Logros de Aprendizaje de Estudiantes (ENLA) 2024*. https://repositorio.minedu.gob.pe/handle/20.500.12799/11465

Documentation of the historic databases: UMC, *Base de datos CRECER 96: referencia de datos*; UMC, *Información de las bases de datos CRECER 1998: ficha técnica*; UMC, *Evaluación Nacional 2001: diccionario de datos*; UMC, *Evaluación Nacional 2004: libro de códigos y diccionarios de códigos (primaria, secundaria)*; UMC, *Diseño del Estudio Longitudinal de Primaria (ELP)* and *Avances del Estudio Longitudinal de Primaria*; UMC, *Evaluación Censal de Estudiantes 2006 (ECE 2006)*, umc.minedu.gob.pe.

Legal instruments: Resoluciones Ministeriales N.° 116-2018-MINEDU (https://busquedas.elperuano.pe/dispositivo/NL/1626190-1), N.° 168-2019-MINEDU (https://busquedas.elperuano.pe/dispositivo/NL/1760604-1), N.° 218-2021-MINEDU (https://busquedas.elperuano.pe/dispositivo/NL/1961127-1) and N.° 144-2025-MINEDU (https://busquedas.elperuano.pe/dispositivo/NL/2385179-1), El Peruano.

Other: UMC, *Oportunidades de aprendizaje en matemática* (https://formacionenservicio.minedu.gob.pe/sifods/centro-recurso/2022/Lineas-de-formacion-priorizadas/Investigacion-e-Innovacion/Investigacion-en-educacion/Texto/oportunidades-aprendizaje-matematica.pdf); Defensoría del Pueblo (2021), note of 20/09/2021 on the EVA 2021 (https://www.defensoria.gob.pe/?p=78991); UGEL (2024), *Oficio múltiple N.° 268-2024-GRA/GREA/UGELI-D* with the ENLA 2024 guide (https://cdn.www.gob.pe/uploads/document/file/6979332/6018133-oficio-multiple-n-268-2024-gra-grea-ugeli-d.pdf); Mesa de Concertación para la Lucha contra la Pobreza (2026), *ENLA 2025: síntesis de la situación de los aprendizajes* (https://intranet.mesadeconcertacion.org.pe/storage/documentos/2026-07-30/reunion-del-grupo-de-trabajo-nacional-de-educacion.pdf); El Comercio (2017), on the suspension of the ECE 2017 (https://elcomercio.pe/peru/idel-vexler-evaluacion-escolares-ano-pertinente-noticia-461649); La República (2021), on the cancellation of the 2020 and 2021 assessments (https://larepublica.pe/sociedad/2021/06/10/no-evaluaran-a-los-escolares-por-segundo-ano-consecutivo/); El Peruano (2025), on the ENLA 2024 results (https://elperuano.pe/noticia/267874-evaluacion-de-aprendizaje-2024-escolares-de-primaria-registran-avances-en-matematicas-y-lectura).

## Versions and citation

Each release is a fixed version of the catalogue; changes are listed in [NEWS.md](NEWS.md). Corrections (an area, a coverage figure, a comparability group) go into a new release, so results can always be traced to the version used. Please cite the version you used; GitHub's "Cite this repository" button uses `CITATION.cff`.

## License

MIT
