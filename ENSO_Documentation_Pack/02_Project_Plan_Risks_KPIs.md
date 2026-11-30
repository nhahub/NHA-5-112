# Project Plan & Management

## Milestones and DEPI dates
| Deliverable | DEPI deadline | Evidence / output |
|---|---:|---|
| Project Planning & Management | 16 Oct 2026 | Proposal, plan, roles, risks, KPIs |
| Literature Review | 16 Oct 2026 | Lecturer feedback, suggested improvements, grading criteria |
| Requirements Gathering | 16 Oct 2026 | Stakeholders, stories, use cases, functional/non-functional requirements |
| System Analysis & Design | 6 Nov 2026 | Diagrams, schema, architecture, wireframes, technology/deployment |
| Implementation (Source Code & Execution) | 30 Nov 2026 | Code, repo history, branching strategy, README |
| Final Presentation, Testing & Reports | 4 Dec 2026 | Tests, bug log, user manual, technical docs, presentation, infographic |

*The dates above are copied from the DEPI column in the supplied guideline. The DEPI Industry column has earlier dates; confirm the applicable track.*

## Work breakdown and owners
| Workstream | Owner(s) | Planned output |
|---|---|---|
| Business questions | Julia Ayman | Question register mapped to dashboards |
| Data sourcing and collection | Ahmed Mostafa, Julia Ayman, Arsany Safwat | Source register, collection script, CSV files |
| Data exploration | Ahmed Mostafa, Julia Ayman | Five source notebooks and quality notes |
| Warehouse and dbt | Arsany Safwat | SQL Server staging, loader, bronze/silver/gold |
| Analysis | Kareem Ehab | Analysis marts, correlations, lags, analogs, risk metrics |
| Power BI | Abdelrahman Tarek, Youssef Zaki | Four dashboards |

## Proposed risk register
| Risk | Likelihood | Impact | Mitigation / response |
|---|---|---|---|
| NOAA revises recent observations | Medium | Medium | Record refresh date; validate latest values against NOAA CPC |
| GPCP country-centroid points poorly represent crop regions | High | High | Replace with agricultural reference points; document unresolved points |
| GPCP begins in 2000 while crop history begins in 1982 | High | High | Keep analysis windows explicit; extend GPCP to 1982 only after extraction and QA |
| FAOSTAT bulk file is too large for GitHub | High | High | Download on demand; keep bulk data out of Git; use `.gitignore` |
| SQL Server credentials leak | Low | High | Use environment variables and local dbt profile; never commit secrets |
| dbt transformations or source schemas change | Medium | High | Version SQL models, preserve data contracts, run `dbt build` |
| Annual crop yields are misaligned with ENSO growing seasons | Medium | High | Map crop growing seasons before phase comparisons; document assumptions |
| Dashboard reads raw files rather than curated marts | Medium | Medium | Enforce Power BI connection to gold views only |
| Weak correlations are overstated | Medium | High | Report effect sizes and limitations; avoid causal language |
| Dashboard scope drifts from five planned to four actual | Medium | Medium | Approve and document the final four dashboard names and merged scope |

## KPIs (proposed targets; not measured results)
| KPI | Proposed target | Measurement |
|---|---:|---|
| Reproducible data collection | 4/4 automated sources succeed in a clean run | Collection summary |
| dbt test pass rate | ≥ 95% before release | `dbt test` / `dbt build` results |
| Gold-model key integrity | 100% unique/not-null where declared | dbt schema tests |
| Dashboard coverage | Exactly 4 approved dashboards | Power BI deliverable checklist |
| Data freshness | Within source refresh cadence (Niño/GPCP each run; FFPI 1 day; FAOSTAT 90 days) | Source file timestamps |
| Documentation completeness | 7/7 guideline sections represented | Documentation checklist |
| Critical open defects | 0 unresolved at handover | Bug register |

## Branching and commit guidance
Recommended lightweight feature-branch workflow:
- `main`: reviewed, stable deliverables.
- `feature/<topic>`: isolated work (e.g. `feature/docs`, `feature/gold-marts`, `feature/powerbi`).
- Pull request or peer review before merge.
- Commit messages use `type: concise change` (e.g. `docs: add ERD and project plan`, `test: add gold key assertions`).
- Do not rewrite or fabricate historical commits. The documentation pack is delivered locally and has not been pushed.
