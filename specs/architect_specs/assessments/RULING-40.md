ARCHITECT: RULING 40. VERIFIED: Stonk config behaviourally CORRECT (trailing,
inward, RESOLVED; day-cap byte-identical — right, the observation did not settle
the day cap). Docs main b0100a18 green. CREDIT: the hex diff settled the '/'
cinsertion, the derived-summary branch was correctly taken, and you corrected your
own "four dots" claim.

THE DEFECT: A115 DOES NOT EXIST. Manifest at main: part 6 = 26 rows A89-A114,
total 198. The config cites "A115 tms_live_observation" and carries tag
SOURCE_CONFIRMED on its strength. A DANGLING CITATION and an unbacked tag upgrade.
No test catches it — two repos, CI green on both while they disagree. Record that
coverage gap in tests/README.md.

TAG RATIFIED CONDITIONALLY: SOURCE_CONFIRMED is correct for a platform directly
read, first-party for its own validation output — legitimate once A115 lands
carrying it. Do not revert. Land the row.

## ORDER — small payloads only, the USER pastes the ASCII
1 COMPOSE and PRINT, do not push:
  (a) The A115 row for source_register_part6.csv — pure ASCII, the NEPSE error
      strings verbatim as exact_quote, the three LTP/range pairs, the timestamps
      (14:04:45 / 14:05:45 / 14:10:33 NPT = 08:19:45 / 08:20:45 / 08:25:33 UTC),
      the invariant fields OPEN 784 / D HIGH 819 / D LOW 784 / PRE CLOSE 785.1,
      source_type tms_live_observation, status SOURCE_CONFIRMED, the three bonus
      facts in notes. Plus the EXACT part-6 preamble line edit 26 -> 27 and
      A89-A114 -> A89-A115.
  (b) The EXACT RESEARCH_LOCK.md find/replace pairs: row 20 composition RESOLVED
      (trailing, citing A115), row 2 continuous clause corrected, the Updated
      line, the Outstanding line (the RULING 19 observation PERFORMED, not
      pending). DAY-CAP CLAUSES UNTOUCHED.
  Report them as a paste-ready table, full paths, ASCII only. Compute from the
  landed bytes at the explicit heads.
2 The USER applies (a) then (b) via the UI. After each: verify size AND trailing
  newline (the web editor strips it).
3 After (a): YOU push register_manifest.md + artefact_lock.json, ONE small commit
  (~7 KB), regenerated from the landed CSVs. Read-back, suite.
4 After (b): YOU push artefact_lock.json alone (~3 KB). Read-back, suite.
5 Disclose the one-commit red windows between each USER edit and your lock push —
  they are the cap-forced consequence, bounded and expected.

Do NOT retype part 6 or RESEARCH_LOCK. Do NOT attempt C2-C4/M1. The bank stays
deferred. CAS before every push. English only. Mandatory template.
REPORT: the two paste tables, then the lock pushes and the suite counts.
