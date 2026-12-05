# Gate 000 — Verification Log (R3.4b)

Created at R3.4b per the architect spec (block appended at 397ae1a). This log
records the verification method used across the R2/R3 documentation rounds,
every transcription slip found in the source registers (patch-verified wrong ->
right), the defects that escaped read-back, the push-integrity incident, and
the caching rules. Every slip entry below was re-verified at R3.4b against the
ACTUAL commit patches (https://github.com/tool72826/Docs/commit/<sha>.patch),
not copied from memory or commit messages.

## A. METHOD

Four checks, applied after every write to Docs or Stonk since R3.2-FIX:

1. **Read-back at an EXPLICIT commit SHA via raw URL (never main):**
   `https://raw.githubusercontent.com/tool72826/Docs/<full-sha>/<path>`.
   Raw on `main` can serve stale content; the explicit-SHA URL cannot lie about
   which commit it serves.
2. **Byte/sha256 comparison against the local canonical payload:**
   sha256(fetched at SHA) must equal sha256(intended local content); byte
   counts must match. Example: this session's spec append 397ae1a verified
   sha256 `f0def1f4...` == local payload, 20322 bytes both.
3. **CSV field-level diff across ALL 11 fields vs the LAST VERIFIED BASELINE**
   (never vs the session's own output): parse both files with csv.DictReader
   and diff every row on source_id, claim, source_url, source_type,
   accessed_at_utc, accessed_at_npt, exact_quote, status, affects_module,
   confidence, notes. Only the intended field changes may appear. Register =
   139 data rows = 60 (part 1) + 79 (part 2); all rows parse as 11 fields.
4. **Private Stonk repo (no raw fallback): get_commit full-patch
   reconstruction** — replay the commit's patch (context + added lines, minus
   removed lines) to reconstruct the remote file content and compare
   byte-identical to the local intended mirror content (used for the s6
   PROJECT_MEMORY.md mirror verification).

Known tooling constraint: `get_file_contents` fails on both repos (contents
API returns 64-hex SHA-256 blob SHAs; the connected tool validates 40-hex
SHA-1) — hence raw-URL read-back for Docs and full-patch reconstruction for
Stonk.

## B. SLIP REGISTER

Every transcription slip found in source_register.csv / source_register_part2.csv
during the R2.1 register rebuild (d13-d22) and the R3 register edits
(d25-d31). "Fix" = the commit that made the register correct; "Introduced at"
= the commit whose patch shows the wrong text first appearing. All entries
re-verified at R3.4b against the actual commit patches.

| # | Fix commit | Row | Field | Wrong -> Right | Introduced at |
|---|------------|-----|-------|----------------|--------------|
| 1 | d15 `a88e37e5` | A11 | exact_quote | "fluctuates 4 percent" -> "fluctuates by 4 percent" | part-1 remote repush d13/d14 (local d2 payload was correct) |
| 2 | d15 `a88e37e5` | A19 | exact_quote | "SEBSE has released" -> "SEBON has released" | part-1 remote repush d13/d14 |
| 3 | d15 `a88e37e5` | B02 | exact_quote | "shares held 365 days or less" -> "shares held for 365 days or less" | part-1 remote repush d13/d14 |
| 4 | d17 `015c8c77` | B32 | exact_quote | "published a  21-point" (double space) -> "published a 21-point" | d16 `6c65882f` (+76-rows push; generator output was correct) |
| 5 | d18 `86c44f67` | L33 | exact_quote (CSV quoting) | enclosing double quotes LOST -> restored (field contains a comma after "China"; unquoted row = structurally invalid CSV) | d17 `015c8c77` |
| 6 | d19 `178f8bd9` | B29 | exact_quote | "publishing a notice in the notice Gazette" -> "publishing a notice in the Nepal Gazette" | d18 `86c44f67` |
| 7 | d19 `178f8bd9` | L07 | claim | "(comative study" -> "(comparative study" | d18 `86c44f67` |
| 8 | d19 `178f8bd9` | L12 | accessed_at_utc + accessed_at_npt | 2026-12-03T10:42:00Z / 11:27+05:45 -> 2026-12-03T10:44:00Z / 11:29+05:45 | d18 `86c44f67` |
| 9 | d19 `178f8bd9` | L14 | exact_quote | "NEPSE STOCK EXCHANGE" -> "NEPAL STOCK EXCHANGE" | d18 `86c44f67` |
| 10 | d20 `ee47db53` | L15 | source_url | `https://nepjol.info/...` -> `https://www.nepjol.info/...` (www. restore) | d19 `178f8bd9` |
| 11 | d21 `d3f79d22` | D07 | claim | "with buying and selling patterns" -> "with buying/selling patterns" | d20 `ee47db53` |
| 12 | d22 `35908c5f` | A49 | claim | "the April 202 week change" -> "the April 2026 week change" | d21 `d3f79d22` |
| 13 | d26 `91b35d0` | A39 | source_url | "...circuit-breaker-rules..." -> "...circuit-break-rules..." | d25 `a5590dc` (D14 insertion rewrite) |
| 14 | d26 `91b35d0` | L14 | source_url | "..._NEPSE_STOCK_..." -> "..._NEPAL_STOCK_..." | d25 `a5590dc` |
| 15 | d26 `91b35d0` | L14 | exact_quote | "NEPSE STOCK EXCHANGE" -> "NEPAL STOCK EXCHANGE" (recurred) | d25 `a5590dc` |
| 16 | d31 `22c7754` | L13 | exact_quote | "illuminating dynamic market" -> "illuminating the dynamic market" | d29 `c464222` (D15/D16 insertion) — caught by the ARCHITECT, not by GLM's read-back (see C1) |

**Pattern (patch-verified):** six consecutive corrective pushes each introduced
a new slip while fixing the previous one — d17 fixed B32 but broke L33; d18
fixed L33 but broke B29/L07/L12/L14; d19 fixed those but broke L15; d20 fixed
L15 but broke D07; d21 fixed D07 but broke A49; d22 fixed A49 but broke L06
(see C2). Root cause: whole-file rewrites verified against the session's own
payload instead of the last verified baseline. After the baseline-diff rule
was adopted (R3.2-FIX, 2026-12-04, architect input b861401), no new register
slips were introduced (d31 verified clean vs the 81a577a baseline; d34
`43ac3a5` re-tags verified status+notes only, all other fields byte-identical).

## C. ESCAPED DEFECTS

1. **L13 exact_quote regression (caught by the ARCHITECT).** At `c464222`
   (d29, D15/D16 insertion) row L13's exact_quote lost the word "the"
   ("illuminating the dynamic market" -> "illuminating dynamic market"). The
   session's read-back PASSED because it compared the pushed file against the
   session's OWN local payload — which contained the same corruption. The
   ARCHITECT caught it (R3.2-FIX, architect input b861401); fixed at
   `22c7754` (d31) restoring the 81a577a baseline wording; closure verified by
   full-row diff at `9ad82d6` (d32).
   LESSON (binding): read-back against a self-generated payload cannot detect
   a corruption present in that payload; diff against the LAST VERIFIED
   BASELINE, not against your own output.

2. **L06 claim defect (discovered at R3.4b; STILL LIVE — awaiting architect
   disposition).** While re-verifying the slip register against the actual
   patches, d22 `35908c5f` shows it fixed A49 but simultaneously corrupted
   row L06's claim: "for next-day closing price" -> "for next-day closing
   closing price" (word "closing" duplicated). Not caught at the time:
   d26 `91b35d0` verified the file "byte-identical to verified baseline
   35908c5f + D14 insertion" — but that baseline itself already contained the
   corruption. It survived R3.1-R3.3 (d34 `43ac3a5` touched only status+notes
   on L06) and is STILL PRESENT at the head `397ae1a` (verified by direct
   read: L06 claim reads "...for next-day closing closing price; cited by
   65"). Root cause identical to L13 — a byte-identity check against a
   baseline that already contained the slip. NOT fixed in R3.4b (out of
   scope: R3.4b touches exactly two files, and register edits are not in its
   mandate); flagged to the ARCHITECT for disposition — e.g., fix at R3.4c
   alongside register hygiene.

## D. PUSH INTEGRITY

Recorded per the architect's R3.4b directive: during the R3 rounds one
`push_files` call was swallowed — the call surfaced a connector-approval
event and returned without the commit landing on GitHub. It was detected by
re-checking the authoritative head after the push (the expected SHA was
absent), and the push was retried and then confirmed landed.
RULE (binding since): always confirm the push LANDED before proceeding —
take the SHA from the push response, fetch the file/commit at that SHA (raw
URL or authenticated API), and confirm the parent chain reaches the previous
known commit. Every R3-execution push (d24 onward) was confirmed this way;
this session's append push `397ae1a` was verified: single file modified, +69
lines (pure append), read-back byte-identical, parent = `e8451d7`.

## E. CACHING

Three fetch layers can serve STALE content: (1) raw.githubusercontent.com on
`main` paths; (2) the commits API; (3) the refs API (git/refs/heads/main)
through the fetch layer. All three were found to serve stale content during
the R2/R3 rounds, which motivated the two binding rule blocks in the spec:
VERIFICATION RULE (d30 `b861401`) and VERIFICATION RULE REFINEMENT (d33
`6fe475c`; the refinement SUPERSEDES the earlier refs-endpoint guidance in
the original VERIFICATION RULE block — refs is not a sufficient authority
either).
RULE (binding): Authoritative head = the push response or the authenticated
API. Cross-check by fetching the claimed commit SHA directly and confirming
its parent chain reaches the previous known commit. ALWAYS read file content
at an explicit commit SHA, never `main`.

---

Evidence anchors (all re-fetched at R3.4b): commit .patch artifacts for
a88e37e5, 015c8c77, 86c44f67, 178f8bd9, ee47db53, d3f79d22, 35908c5f,
a5590dc, 91b35d0, 22c7754; register read-back at `397ae1a` (both CSVs; 139
data rows = 60 + 79; all rows 11 fields; statuses PRIMARY_CONFIRMED 2,
SOURCE_CONFIRMED 25, SECONDARY_VERIFIED 34, SECONDARY 65, PRIMARY_PENDING 4,
CONFLICTED 5, UNKNOWN 3, LOCATED 1, ASSUMPTION 0).
