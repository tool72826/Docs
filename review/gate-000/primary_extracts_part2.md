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
section from source_register_part7.csv and at RELAY-2027-01-02-2 with the A66
section (status PRIMARY_CONFIRMED; per-file counts and status totals live in
the manifest).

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

## A66 — PRIMARY_CONFIRMED

source_id: A66
source_url: https://dop.gov.np/content/14487/x/
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: costs
confidence: high
accessed_at_utc: 2027-01-02T03:31:01Z  accessed_at_npt: 2027-01-02T09:16:01+05:45
exact_quote: स्वामित्वमा रहेको हितको लाभ रकमको तीन दशमलव सातपाँच प्रतिशत र तीन सय पेसट्टी दिन वा सोभन्दा कम अवधि स्वामित्वमा रहेको हितको लाभ रकमको पाँच प्रतिशत कायम गर्ने,
notes: Media PDF: https://giwmscdnone.gov.np/media/pdf_upload/%E0%A5%AD%E0%A5%AC-%E0%A5%A6%E0%A5%AB%E0%A5%AC-%E0%A5%AA%E0%A5%A6-%E0%A4%B2%E0%A4%BE%E0%A4%AD%20%E0%A4%B0%E0%A4%95%E0%A4%AE%E0%A4%AE%E0%A4%BE%20%E0%A4%95%E0%A4%B0%20%E0%A4%9B%E0%A5%81%E0%A4%9F%20%E0%A4%B8%E0%A4%AE%E0%A5%8D%E0%A4%AC%E0%A4%A8%E0%A5%8D%E0%A4%A7%E0%A5%80_tffsn0v.pdf (sha256 25d13810b4384b1f0ddb17328798cd04bb658af40b65725c42da890053c5bc52). OCR per A59 (tesseract 5 nep+eng, 300 DPI; psm 6 and psm 4 (300 DPI) agree on every rate token, the enabling citation, the masthead date and the signatory; the 2x-upscaled passes (psm 6/4/3) agree on the rate tokens, the enabling citation, खण्ड ७६ and the signatory but read the masthead day digit as ३९ - the 300 DPI reading ३१ is confirmed by the visual read at 4x and the A65 reproduction masthead). OCR ARTEFACTS carried as read, NOT corrected: the quote's 365-day word is OCR'd as 'पेसट्टी' (the printed word reads paimsathi in transliteration, visual read at 4x); the (ka) head is OCR'd as 'आयकर ऐन, २०५८ को दफा ९४५क. को उपदफा (२) को खण्ड (क)' where the printed citation is 'ITA ९५क(२)(क)'; 'अतिरिक्ताङ्ग' is the printed 'अतिरिक्ताङ्क ४०'; page 1's large part number is unreadable to OCR (page 2's running header reads 'भाग ५'). Masthead as OCR'd: 'खण्ड ७६) काठमाडौं, भदौ ३१ गते, २०८३ साल (अतिरिक्ताङ्ग ४०'. Enabling: 'आर्थिक ऐन, २०८३ को दफा १८ को उपदफा (१) ले दिएको अधिकार'. Second class (kha): 'अनुसूची-१ को दफा १ को उपदफा (४) को खण्ड (ख) को प्रतिवन्धात्मक वाक्यांशको खण्ड (३)', the same rates. Signatory 'डा. घनश्याम उपाध्याय'. s.18(1) RESOLVED (bfisnews 15(1) wrong). Bhadra 31, 2083 = 2026-09-16 publication PRIMARY; bfisnews Bhadra 13 = a transposition; the A65 masthead vindicated (the official PDF and A65's reproduction PDF embed byte-identical page images; the files differ only in their trailer timestamps); the dop page date Asoj 5 = the posting date (PDF CreationDate 2026-09-21 13:06:05+01:00), the B32 residual dissolved. The 3.65 typo confirmed (the gazette writes the rate in words). NO effective-date clause on either page - the only 'apply' verb is the authentication footer 'आधिकारिकता मुद्रण विभागबाट प्रमाणित गरिएपछि, मात्र लागु हुनेछ।'; RULING 5 dual UNCHANGED. Residual: the legal default (publication 2026-09-16) vs the reported Sep 22 - an implementation-notice search or an architect ruling. The third boundary 2026-08-29 DISSOLVED (transposition). Supersedes the R3.5b attempt evidence (A134).

