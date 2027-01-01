# Gate 000 — primary regulatory extracts, part 2 (the extracts-pair continuation)

Built at the RELAY-2026-12-31 A58 re-tag per the architect's extracts-split
order (publish-new-first): THIS FILE is the continuation half of the DECLARED
PAIR that now holds the primary-extracts authority —
review/gate-000/primary_extracts.md (the lead file, its landed sections
unchanged) plus THIS file. Built PROGRAMMATICALLY from
source_register_part2.csv (no re-typing; every field a machine copy). Sync
rule: regenerate at every future register touch that changes a
PRIMARY_CONFIRMED row carried here; the extracts-set and field-identity
tests read BOTH files of the pair.

RULING-31 authority note (reworked at the RELAY-2026-12-31 extracts split):
the primary-extracts authority is the DECLARED PAIR — primary_extracts.md
(the lead file) plus THIS continuation file; no other primary_extracts* file
may exist, and the abandoned s1-s4 split names must not recur. Per-file
register counts and totals live in review/gate-000/register_manifest.md (the
sole authority, architect RULING 24).

Register state at generation: RELAY-2026-12-31 A58 re-tag of
source_register_part2.csv, extended at RELAY-2027-01-01-3 with the A133
section from source_register_part7.csv (status PRIMARY_CONFIRMED; per-file
counts and status totals live in the manifest).

## A58 — PRIMARY_CONFIRMED

source_id: A58
source_url: https://www.nepalstock.com/downloads
source_type: official
status: PRIMARY_CONFIRMED
affects_module: calendar/backtest
confidence: high
accessed_at_utc: 2026-12-30T14:20:00Z  accessed_at_npt: 2026-12-30T20:05:00+05:45
exact_quote: (२) कुनै संगठित संस्थाको प्रारम्भिक कारोबार सत्रमा कायम भएको धितोपत्रको मूल्यमा पन्ध्र प्रतिशत भन्दा घटी वा बढी हुने गरी सो दिन कारोवार हुने छैन्‌ ।
notes: Retrieval record (RELAY-2026-12-31): USER browser download from https://www.nepalstock.com/downloads (item 2 of the downloads listing - the fourth amendment 2082), the OFFICIAL HOST; handed over to the session 2026-12-30 (the accessed_at pair records the project-upload file mtime, 2026-12-30T14:20:00Z / 2026-12-30T20:05:00+05:45; the browser-download moment itself is not machine-recorded). PDF identity OCR-established (tesseract nep+eng, 300 DPI, psm 6 and psm 4): the fourth amendment (2082) to the Securities Trading Operation Bylaw 2075 - the text rewrites rules 7 (pre-market queuing + the pre-market 15% cap), 12(1)-(2) (opening 5% of previous close / continuous 3%) and 17(1)-(2) (index circuit breakers 5% within first 2 hours -> 15-minute halt, 8% at any time -> day close; the 15% day cap of rule 17(2) anchors to the price established in the opening trading session) and does NOT amend rule 12(6); the text is now PRIMARY. NOT machine-established from this copy (handwritten label on the scan): chalani no. 1637, BS registration date 2083-01-04, board approval 2083-01-03, effective date 2083-01-07 BS (= 2026-04-20) - carried SECONDARY-anchored via A76 (the Himalayan Times news-CDN mirror of the NEPSE scan, corroborated). OCR caveats: the rule 7(6) fifteen-word OCR variant is ratio-uncertain across modes (flagged, not quoted); the rule 12(2) OCR text is identical to the lock's A76 quote except the danda terminator artefact (psm 6 reads the closing danda as a vertical-bar + quote pair); both disclosed. Supersedes the R3.5a1 failed-API attempt and the R3.5d A76-mirror interim anchoring (full narrative in this row's git history and the verification vlog); corroborates A38-A41 (week/band/CB build-critical facts).

## A133 — PRIMARY_CONFIRMED

source_id: A133
source_url: https://ird.gov.np/content/13405
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: costs
confidence: high
accessed_at_utc: 2027-01-01T13:44:45Z  accessed_at_npt: 2027-01-01T19:29:45+05:45
exact_quote: बासिन्दा प्राकृतिक व्यक्तिको हकमा तीन सय पैंसट्ठी दिनभन्दा बढी अवधि स्वामित्वमा रहेको हितको लाभ रकमको पाँच प्रतिशत र तीन सय पैंसट्ठी दिन वा सोभन्दा कम अवधि स्वामित्वमा रहेको हितको लाभ रकमको सात दशमलव पाँच प्रतिशत
notes: Footnote 335: the natural-person rate clause amended by the Finance Ordinance/Finance Act 2078; the entity/other splits carry FA 2075 footnotes. The FA s.18(1) authority text is NOT carried - the document is the statute, not the Finance Act; it carries ONE s.18(1) exercise precedent (FA 2079 s.18(1), Gazette notice 2079.05.23, amending a s.5 exemption). The clause sits at p.121 of the PDF.

