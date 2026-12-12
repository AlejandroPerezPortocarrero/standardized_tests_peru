# Comparability across assessments

Each row of `catalog/components.csv` carries a `comparability_group`. Components in the same group are candidates for comparison over time; components in different groups should not be compared directly. The grouping below is a working classification and must be checked against each assessment's technical report (*reporte técnico*), which is where UMC states whether a test was linked to an earlier scale.

## 1. Historic assessments (before 2007)

Groups `H_CRECER1996`, `H_CRECER1998`, `H_EN2001`, `H_EN2004`, `H_ECE2006` — each assessment is its own group.

- They are sample assessments with different grades, curricular areas and target populations. CRECER 1996 covered polidocente completo primary schools, mostly urban; CRECER 1998 was applied in urban schools; EN 2001 added rural schools in 6P and 4S.
- CRECER 1998 reported results in norm-referenced terms (relative standing between groups) rather than against performance criteria.
- No common scale linking them to each other or to the ECE has been documented here. UMC compared CRECER 1998 and EN 2001 descriptively (e.g. differences by school type), not on a linked scale.
- ECE 2006, the first census attempt (2P, reading only), reached 55% of schools and 44% of students, so its results are not nationally representative.
- Score scales differ: CRECER 1996 reports Rasch scores per area; CRECER 1998 and EN 2001 one score per area and file; EN 2004 adds achievement levels (`NIV_*`).
- The published CRECER 1998 4S database contains four area-score fields, whereas its technical sheet documents two (Lenguaje y Literatura, Matemática); check before using.
- They also changed measurement approach. UMC classifies CRECER 1996 and 1998 as norm-referenced tests built on classical test theory (results reported as relative standing between groups), and EN 2001, EN 2004 and the ECE from 2007 as criterion-referenced tests scaled with item response theory (Rasch), with results reported against performance levels. (The CRECER databases nonetheless label their scores as Rasch scales.)
- Treat them as separate cross-sections. Comparisons with post-2007 results are at most qualitative.

## 2. ECE, 2nd grade of primary, 2007–2016

Group `ECE_2P`. Census of 2P in Reading comprehension and Mathematics, schools with 5+ students in the grade. UMC reports a continuous trend 2007–2016 (e.g. the 2007–2015 results report), so these years are treated as one series.

## 3. After the 2016 curriculum (CNEB)

From 2018, test frameworks are written in terms of the competencies of the Currículo Nacional de Educación Básica (e.g. *Lee diversos tipos de textos escritos en su lengua materna*, *Resuelve problemas de cantidad*). This is a likely break point; check each report for linking.

| Group | Components | What is documented |
|---|---|---|
| `2P_POST2016` | EM 2018, EM 2019, EM 2022, ENLA 2023 | ENLA 2023 reports 2P on a common measure with 2022. Whether these years are linked back to the ECE 2007–2016 scale is **to confirm**. |
| `4P` | ECE 2016, ECE 2018, EM 2019, EM 2022, ENLA 2023, ENLA 2024, ENLA 2025 | ENLA 2024 is compared with 2019, 2022 and 2023; ENLA 2025 with 2024. Link between 2016 and 2018 **to confirm**. |
| `2S` | ECE 2015, 2016, 2018, 2019; EM 2022; ENLA 2023; ENLA 2025 | 2015–2019 results are usually presented as a trend (linking **to confirm** in the reports); ENLA 2025 is compared with 2023. Areas vary by year (HGE 2016, Ciencia y Tecnología and Ciencias Sociales 2018, CyT 2019/2022/2025, Ciencias Sociales 2023, Ciudadanía 2025): only Reading and Mathematics recur. |
| `6P` | EM 2022, ENLA 2024 | Link **to confirm**. |
| `6P_CIUDADANIA` | EM 2013, EM 2018 | Citizenship only. |
| `2S_ESCRITURA` | EM 2018 | Writing only. |
| `ECE_4P_EIB` | ECE 2007–2016, 2018; ENLA 2023 | Castellano as a second language and reading in the native language (2015, 2016, 2018); ENLA 2023 assessed Castellano as a second language only. Not assessed in 2019. |
| `5S` | ENLA 2025 | First 5S assessment since EN 2004. |

## 4. Pandemic years

- 2017: ECE suspended (not pandemic-related: El Niño Costero and teacher strike).
- 2020: ECE and EM cancelled.
- 2021: EM 2021 cancelled; the Estudio Virtual de Aprendizajes (EVA 2021) was applied online to a sample of students who had devices and internet access. UMC itself notes that virtual and in-person results differ, so EVA 2021 is its own group (`VIRTUAL`) and is selected on connectivity.

## 5. Census vs sample

The same grade can be census one year and sample the next (e.g. 4P: census 2016, 2018, 2024; sample 2019, 2022, 2023, 2025). National means can be compared across the two designs if the scale is linked, but sub-national results depend on each sample's representativeness (`representativeness` column).
