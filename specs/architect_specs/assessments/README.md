# Architect assessments — file-per-assessment convention

Established by R3.5-STRUCT item 5 (architect, binding, 2026-12-08): from R3.5a3
onward, every architect assessment is recorded as a NEW file in this directory,
named <item>.md (e.g. r3.5a3.md for the assessment of R3.5a3). GATE-000-R3.md
gains only a one-line entry in its ASSESSMENT INDEX section; the full spec file
is never re-emitted just to append an assessment. Assessments that predate this
convention (through R3.5a2) remain quoted verbatim inside GATE-000-R3.md as
evidence and are not migrated.

An assessment file contains: the architect verdict text verbatim (as relayed by
USER), the date relayed, the commit references it cites (as fetched from the
API, never hand-typed), and any binding rules it introduces. Files are
append-only evidence: never edited after creation except to correct a disclosed
transcription slip.
