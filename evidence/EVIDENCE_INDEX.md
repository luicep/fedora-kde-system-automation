# Case study evidence

Current presentation navigation. The original detailed evidence register below retains its exhibit numbering.

| Slide | Topic |
|---:|---|
| 1 | Cover / introduction |
| 2 | Repeatable workstation configuration and safe changes |
| 3 | I wanted a rebuild that would not erase useful work |
| 4 | A workstation spans several configuration layers |
| 5 | I separated what could be restored from the machine |
| 6 | A real application setup informed the wider design |
| 7 | A repeatable setup needs a safe change workflow |
| 8 | A safe installer has to plan for failure |
| 9 | Troubleshooting a configuration change |
| 10 | I tested the failure paths in a temporary home |
| 11 | I did not treat a missing archive as a passed test |
| 12 | The same methods support endpoint administration |
| 13 | Where this work applies in IT support |
| 14 | Sources and original evidence |

[Demonstrations and verification](../demo/README.md) · [Community references](../references/COMMUNITY-REFERENCES.md)

## Detailed investigation exhibit register

# Evidence index

Presentation exhibits trace to selected sanitized records and source excerpts. Conceptual diagrams illustrate the tested architecture, rather than documenting an unrecorded live event. Original raw evidence remains private.

## E01 - Start with the existing workstation

**Observed result:** The historical CSV counts and later workstation counts show the environment changed. They are separate snapshots, not a measurement of improved performance.

**Interpretation and next step:** Organize the setup so existing state can be reviewed before deciding what needs to change.

**Evidence:** [evidence/previous/measurements.json](previous/measurements.json), [evidence/workstation-checks.json](workstation-checks.json)

## E02 - October 10: define what can be restored

**Observed result:** The architecture distinguished a portable, compatible installation from copying every system library to a new machine. It also required a preview and rollback plan.

**Interpretation and next step:** Make application settings a concrete example, then show how the installer can avoid damaging existing state.

**Evidence:** [evidence/portable-design.json](portable-design.json)

## E03 - Preserve daily work in application settings

**Observed result:** The collection confirmed these settings were present. The original report also recorded 169 of 169 file associations and 20 protective settings.

**Interpretation and next step:** Settings are useful only if the configuration can survive reinstalling or updating without overwriting the user’s current work.

**Evidence:** [evidence/previous/current-configuration.json](previous/current-configuration.json), [evidence/previous/configuration-report-excerpt.md](previous/configuration-report-excerpt.md)

## E04 - Separate a preview from an actual change

**Observed result:** The Oct 10 design calls for pinned assets, previewed dependencies, recorded diffs and rollback. The later reviewed source contains the guarded tool.

**Interpretation and next step:** Check whether the source rejects unsafe inputs and refuses to overwrite unrelated changes.

**Evidence:** [evidence/portable-design.json](portable-design.json), [evidence/workstation-checks.json](workstation-checks.json)

## E05 - Verify the exact code before trusting the test

**Observed result:** Both source files matched the reviewed blobs. Only one of the two pinned original assets matched or was available for the collection.

**Interpretation and next step:** Test the available code in a temporary home rather than treating an unavailable archive as a successful live install.

**Evidence:** [evidence/workstation-checks.json](workstation-checks.json)

## E06 - Test the failure paths before installing

**Observed result:** The exact reviewed tool passed all 11 isolated cases, including the negative tests shown. Three real-archive tests were skipped.

**Interpretation and next step:** The result supports the safeguards. It is still necessary to distinguish the historical real-archive test record from the new run.

**Evidence:** [evidence/workstation-checks.json](workstation-checks.json)

## E07 - Historical coverage and current coverage differ

**Observed result:** Three real-archive cases were omitted because the exact assets were not both available. No live rollback receipt was recovered.

**Interpretation and next step:** Keep the system in a reviewable state and rerun missing integration cases when the original pinned assets are available.

**Evidence:** [evidence/verification.txt](verification.txt), [evidence/previous/configuration-report-excerpt.md](previous/configuration-report-excerpt.md), [evidence/workstation-checks.json](workstation-checks.json)

## Verification
Run `python3 verify_evidence.py` to check the retained exported evidence. This does not replay the original workload. Additional selected screening and design records include the original source SHA-256 where available.
