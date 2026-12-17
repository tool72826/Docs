# Gate 000 — primary regulatory extracts (Architect evidence surface)

Per the architect CORRECTION 2 (R3.5b session input, relayed 2026-12-10):
the 86-row source_register_part2.csv exceeds the Architect's extraction-channel
capacity, so the PRIMARY_CONFIRMED regulatory rows are republished here for
verbatim verification. Built PROGRAMMATICALLY from source_register_part2.csv
(no re-typing; every field a machine copy). Sync rule: regenerate at every future
register touch that changes a PRIMARY_CONFIRMED row.

Register state at generation: R3.5c-tail2 register state (159 data rows = 60 + 48 + 51, the three-file split:
source_register.csv part 1 [A01-A37 + B01-B23], source_register_part2.csv part 2 [A38-A75 + B24-B33 — A72-A75
added per architect RULING 9], source_register_part3.csv part 3 [D01-D17 + L01-L34]; PRIMARY_CONFIRMED 17 = 14
regulatory [this file: A59-A64, A67, A68, A69, A72, A73, A74, A75, B25] + 3 data-source [D05, D06, D17]).
Regenerated 2026-12-11, R3.5c-tail2 session: A72 (bylaw rule 12(4): after 15 CONSECUTIVE no-trade days NEPSE may
open the price-change limit for the first trade — the band-exemption case the fill logic must handle), A73 (bylaw
rule 12(5): NEPSE itself specifies the price limit for the FIRST TRADE AFTER LISTING), A74 (bylaw rule 13(1):
minimum tick 10 paisa / Rs 0.10) and A75 (the SEBON handbook's rights-at-fixed-price-normally-Rs-100 anchor —
the sub = Rs 100 parameter of the rights formula has an official anchor though the formula itself does not) were
promoted to PRIMARY_CONFIRMED per architect RULING 9, so the file grows from ten to fourteen rows per the sync
rule; the A72-A75 sections are machine-copied field-by-field from source_register_part2.csv. The A59-A69 + B25
sections are byte-identical machine copies unchanged. Prior regenerations: 2026-12-11 R3.5c-tail (A67/A68/A69
added, seven to ten rows; A67's notes field carries the architect RULING 8 addendum — the single-touch mirror of
the register row; the A62/A63 notes fields retain the architect RULING 4 actor/stage reclassification; the A31
re-tag (SOURCE_CONFIRMED) and the 7 R3.5c deviation fixes (B30, L12, L25-L29) triggered no sync).

R3.5e preamble note (2026-12-12, the four-file-split remedy session — the count-sync for this file's register-state
declaration; NOT a regeneration): the register now stands at 160 data rows across the FOUR-file split
(source_register.csv part 1 [A01-A37 + B01-B23, 60 rows], source_register_part2.csv part 2 [A38-A66, 29 rows],
source_register_part3.csv part 3 [D01-D17 + L01-L34, 51 rows] and source_register_part4.csv part 4 [A67-A76 +
B24-B33, 20 rows — created at R3.5e per architect RULING 13, the Blocker #7 remedy: part 4 published COMPLETE
FIRST, part 2 trimmed to A38-A66 SECOND]); PRIMARY_CONFIRMED 17 unchanged = 14 regulatory (this file) + 3
data-source. SYNC-RULE EVALUATION at R3.5e: NOT TRIGGERED — the new row A76 is SOURCE_CONFIRMED, and the
A59/A60/A61/A65 Devanagari restorations of the R3.5e re-emissions returned those rows to the canonical bytes these
extracts already carry (machine-verified this session: every one of the 14 sections' exact_quote + status fields
match the settled register rows — 0 of 14 mismatches), so no PRIMARY_CONFIRMED row content changed and the extract
sections are NOT regenerated. The sections' provenance citations ('machine-copied from source_register_part2.csv')
describe the register state at their generation time; the extracted rows A67-A69, A72-A75 and B25 NOW LIVE IN
source_register_part4.csv (the RULING 13 relocation, no content change).

R4 preamble note (2026-12-13, the R4 registration round - SYNC RULE TRIGGERED: a new PRIMARY_CONFIRMED row): the register now stands at 198 data rows across the SIX-file split (part 1 = source_register.csv, 60 rows; part 2 = source_register_part2.csv, 29 rows [A38-A66]; part 3 = source_register_part3.csv, 51 rows [D01-D17 + L01-L34]; part 4 = source_register_part4.csv, 20 rows [A67-A76 + B24-B33]; part 5 = source_register_part5.csv, 12 rows [A77-A88, NEW at R4 per architect RULING 16]; part 6 = source_register_part6.csv, 26 rows [A89-A114, NEW at R4 per architect RULING 16]). PRIMARY_CONFIRMED 18 = 15 regulatory (this file: the prior 14 + the NEW A77 - the R4.1a SEBON concept paper on the advance-notice-before-share-sale arrangement, fetched and OCR-quoted per the A59 evidence rule, machine-copied below) + 3 data-source. The A77 section is machine-copied field-by-field from source_register_part5.csv at its byte-verified 27bc4a7f landing; the prior 14 sections are unchanged this round. The A03 basis correction and the A28 annotation (R4.7) touch no PRIMARY_CONFIRMED row - no other sync.

GREEN-SUITE preamble note (2026-12-17, the audit-tooling CI green round - SYNC RULE TRIGGERED by the disclosed finding): the register stands at 198 data rows across the SIX-file split (part 1 = source_register.csv, 60 rows; part 2 = source_register_part2.csv, 29 rows [A38-A66]; part 3 = source_register_part3.csv, 51 rows [D01-D17 + L01-L34]; part 4 = source_register_part4.csv, 20 rows [A67-A76 + B24-B33]; part 5 = source_register_part5.csv, 12 rows [A77-A88]; part 6 = source_register_part6.csv, 26 rows [A89-A114]); PRIMARY_CONFIRMED 18 = 15 regulatory (this file) + 3 data-source [D05, D06, D17]. The A67 section's notes had become a strict PREFIX of the register row's notes - the R3.5d deep-pass addendum never synced here (the R3.5b sync rule not triggered at R3.5d; caught by the AUDIT-CI suite's test_extracts_field_identity as disclosed finding 2). Per the architect's GREEN-SUITE ORDER 2 the whole file is REGENERATED programmatically from the register, no hand-splice of the addendum: all 15 sections machine-copied field-by-field from the current register bytes - A67.notes now the full register value; every other section byte-identical to its landed bytes (machine-verified before the push).

## A59 — PRIMARY_CONFIRMED

source_id: A59
source_url: https://www.sebon.gov.np/uploads/2026/08/25/sRiEGYvrrOxSRsLAgKi8ojGTWVCT15m6EUSKtOyd.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: compliance+execution
confidence: high
accessed_at_utc: 2026-12-08T04:41:00Z  accessed_at_npt: 2026-12-08T10:26:00+05:45
exact_quote: ४. कारोबार प्रणालीसँग जोडिएका सम्पूर्ण ts मा अर्को व्यवस्था नभएसम्मको लागि कृत्रिम बौद्धिकताका आधारमा कुनै प्रविधिको प्रयोग कारोबार प्रविष्ट भएको आदेशको पहिचान गरी रोक्ने व्यवस्था गर्न र सो नगर्न लगानीकर्ताको जानकारीको लागि सूचना समेत प्रकाशन गर्ने।
notes: R3.5a2. Located on the sebon.gov.np/circulars listing (title: Circular to Nepse (2083/05/09); upload path 2026/08/25) - one of five same-day circulars (to NEPSE, all stock brokers, all merchant bankers, all listed companies, CDS and Clearing Ltd), matching the broad-directives coverage A13-A17. Fetch: curl --http1.1 + browser UA (HTTP 200, 1556330 bytes; PDF 1.4, 3 pages, no text layer). OCR: tesseract nep(tessdata_fast)+eng @300 DPI (pdftoppm; psm 6 and psm 4). Letter to Nepal Stock Exchange Ltd, Singha Durbar Plaza; subject: निर्देशन सम्बन्धमा; signed (OCR-read, uncorroborated) विनयदेव आचार्य, कार्यकारी निर्देशक. Point 4 quoted verbatim above; OCR renders TMS as ts, and कारोबार प्रविष्ट likely reads कारोबारमा प्रविष्टि. AI-study point verbatim (OCR number garbled as 2, likely 3): घितोपत्रको कारोवार व्यवस्थापन प्रणालीमा कृत्रिम बौद्धिकताका आधारमा कुनै प्रविधिको प्रयोग गरी कारोबार गर्न सकिने व्यवस्थाका सम्बन्धमा अन्तर्राष्ट्रिय अभ्यास, नेपालको आवश्यकता, नेप्सेको पूर्वाधार र आवश्यक कानूनी तथा अन्य व्यवस्था सम्बन्धी अध्ययन गरी प्रतिवेदन पेश गर्ने। OCR-garbled fields flagged: letter number (धि.व.सि.धि.व्य.नि. 2083/84 series, exact number garbled) and the date field (OCR 2053/04/08; corroborated as 2083/05/09 by the listing title and upload path; A13 evening post 2026-08-25, A14 article 2026-08-26). Point 1 (TMS IT Audit/VAPT), point 11 (daily 15% band/circuit-breaker review) and point 19 (T+1/T+2 funds availability) internally corroborate the April-2026 package A58. Full OCR transcript + original PDF retained in session staging (not committed; bulk-data ban). First regulatory text promoted to PRIMARY_CONFIRMED (D05/D06/D17 are data-source facts).

## A60 — PRIMARY_CONFIRMED

source_id: A60
source_url: https://www.sebon.gov.np/uploads/2025/06/03/klVJS5ggkkTIjKYJIH2m7xECGWhiVGORv0GBIzCf.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: costs
confidence: high
accessed_at_utc: 2026-12-09T09:48:48Z  accessed_at_npt: 2026-12-09T15:33:48+05:45
exact_quote: बोर्डले धितोपत्र बजारमा मध्यस्थता लागत कम गरी पुँजीमा पहुँच तथा कारोबारमा बृद्धि गर्न धितोपत्र व्यवसायी (धितोपत्र दलाल तथा धितोपत्र व्यापारी) नियमावली, २०६४ को अनुसूची १४ मा आवश्यक संशोधन गरी संगठित संस्थाको सेयरको खरिद तथा बिक्रीको कारोबारमा धितोपत्र दलाली वापत लिन पाउने सेवा शुल्कमा १० प्रतिशतले कटौती गरी ५० हजार रुपैँयासम्मको कारोबारमा ०.३६ प्रतिशत, ५० हजार भन्दा माथि ५ लाखसम्मको कारोबारमा ०.३३ प्रतिशत, ५ लाख भन्दा माथि २० लाखसम्मको कारोबारमा ०.३१ प्रतिशत, २० लाख भन्दा माथि १ करोडसम्मको कारोबारमा ०.२७ प्रतिशत र १ करोड भन्दा माथि जतिसुकै कारोबारमा ०.२४ प्रतिशत शुल्क कायम गरिएको छ।
notes: R3.5a3 (C-02 primary pass). Located via the architect lead: sebon.gov.np/annual-report listing entry 'आर्थिक वर्ष २०८०/८१ को वार्षिक प्रतिवेदन।' (dated 2025-06-03, Nepali). Fetch: curl --http1.1 + browser UA (HTTP 200, 26,773,499 bytes; PDF 1.7, 114 pages, A4, no text layer - scanned, producer iLovePDF). OCR per the OCR EVIDENCE RULE: tesseract 5, nep (tessdata_fast, downloaded from tesseract-ocr/tessdata_fast) + eng @300 DPI (pdftoppm raster; psm 6 over all 114 pages + psm 4 cross-checks on pages 6/56/65 - key sentences identical; the 'अनुसूची १४' digits re-verified on a binarized 2x crop of p.65). OCR-FLAGGED per the R3.5a3 spec: the schedule percentages are OCR-read and independently confirmed by the C-02 SECONDARY_VERIFIED rows (B24 full table, A45 Nabil rate card, A46 Crystal, B31 nepsense, B04 ICE checked 2026-08-19 - exact match); the 10-percent figure corroborated by A47/A48/B24. Foreword (p.6, psm6==psm4): 'सङ्गठित संस्थाको सेयर खरिद तथा बिक्रीको कारोबारमा धितोपत्र दलाली वापत लिन पाउने सेवा शुल्कमा १० प्रतिशतले कटौती गरिएको छ।' RESIDUAL (OCR-date rule): p.56 summary bullet reads 'धितोपत्र दलाली शुल्कका सम्बन्धमा अध्ययन गरी उक्त लागत घटाउन बोर्डबाट नेपाल सरकार, अर्थ मन्त्रालयमा सिफारिस भए अनुसार धितोपत्र दलाली शुल्क परिमार्जन गरी मिति २०८१।०१।२३ बाट लागू भएको' (date stable across psm6/psm4/2x re-read; danda-vs-zero separator ambiguity noted) = Baisakh 23, 2081 (2024-05-05, the Sunday board meeting per A47); RECLASSIFIED per architect RULING 1 (2026-12-09) as the decision-date vs effective-date distinction, pending gazette confirmation - the bullet dates the BOARD DECISION, the effective date is Jestha 1, 2081 (2024-05-14; A47/A48/B24/B31); the detailed section 4.1.3 itself carries NO effective date; some secondary reports state exact 10%-reduced values 0.333/0.306/0.243 where the AR prints rounded - per architect RULING 2 (2026-12-09) BOTH representations are build-critical in the cost config (see conflicts.md C-02 and cost_tax_model.md item 7) ०.३३/०.३१/०.२४. The gazette amendment text (presumed Sixth Amendment Regulation 2081 amending Schedule 14) NOT retrievable this session: nepalrajpatra.gov.np unreachable from the sandbox (HTTP 000 connection failure - same failure mode as the C-01 gazette retrieval); sebon.gov.np circulars (all 3 pages, listing complete 2018-2026), notices, press-releases (3 pages; listing gap 2024-11-22 -> 2024-01-05), guidelines, bylaws, compiled-laws, news all checked - no commission instrument; Wayback CDX has zero sebon.gov.np snapshots 2024-05..2024-08; NEPSE notice APIs 401-gated (D17); Google/site searches located no directive PDF. Gate 002 queue: the gazette text for the exact effective date + exact tier decimals. Full OCR transcript + original PDF retained in session staging (not committed; bulk-data ban).

## A61 — PRIMARY_CONFIRMED

source_id: A61
source_url: https://www.sebon.gov.np/uploads/2022/09/23/dtKm9CPA4Jdmk65Ww3dSWVPdlgqKKW108tiGuzjU.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: costs
confidence: high
accessed_at_utc: 2026-12-09T09:47:48Z  accessed_at_npt: 2026-12-09T15:32:48+05:45
exact_quote: धितोपत्र दलाली वापत लिन सक्ने सेवा शुल्क १. संगठित संस्थाको शेयरको प्रत्येक खरिद तथा बिक्री कारोबारमा धितोपत्र दलाली वापत लिन पाउने सेवा शुल्क : (क) रु. ५०,०००।- सम्मको कारोबारमा - ०.४० प्रतिशत [ख ग ङ: OCR digits garbled - resolved by the embedded text layer to ०.३७, ०.३४, ०.२७] (घ) रु. २०,००,०००।- भन्दा माथि रु. १,००,००,०००।- सम्मको कारोबारमा - ०.३० प्रतिशत ४. माथि क्रम संख्या १, २ र ३ मा जुनसुकै कुरा लेखिएको भएतापनि धितोपत्र दलालले ग्राहकबाट पाउने सेवा शुल्क रु. १०।- भन्दा घटी हुने छैन ।
notes: R3.5a3 (C-02 primary pass). Located on sebon.gov.np/regulations ('धितोपत्र व्यवसायी (धितोपत्र दलाल तथा धितोपत्र व्यापारी) नियमावली २०६४ (पाँचौ संशोधन सहित)' - listing date 2022-09-14, upload path 2022/09/23). Fetch: curl --http1.1 + browser UA (HTTP 200, 843,987 bytes; PDF 1.5, 34 pages; TEXT LAYER present but in Preeti legacy font encoding - pdftotext yields legacy glyph text, e.g. 'lwtf]kq' = 'धितोपत्र'). Schedule 14 is p.31 of the PDF, heading 'अनुसूची-१४ (नियम ३२ को उपनियम (१) संग सम्बन्धित) धितोपत्र दलाली वापत लिन सक्ने सेवा शुल्क'; page rendered at 300 DPI and OCR'd (tesseract 5 nep+eng, psm 6) for the Unicode quote - the OCR garbles some digits ('YO Ooo|-' for रु. ५०,०००।-, '0.39' for ०.३७, '0.3%' for ०.३४, '0.29' for ०.२७), so the authoritative values come from the embedded Preeti text layer (standard glyph mapping )=० !=१ @=२ #=३ $=४ %=५ ^=६ &=७: ')= $)'=०.४०, ')= #&'=०.३७, ')= #$'=०.३४, ')= #)'=०.३०, ')= @&'=०.२७; '?= %),))).-'=रु. ५०,०००।-, '?= %,)),))).-'=रु. ५,००,०००।-, '?= @),)),))).-'=रु. २०,००,०००।-, '?= !,)),)),))).-'=रु. १,००,००,०००।-), and match B24's 'Earlier Broker Commission Rate' table exactly (0.40/0.37/0.34/0.30/0.27) - independent confirmation per the R3.5a3 percentage rule. Schedule 14 also carries: item 2 (GoN / government-guaranteed / fully-secured securities incl. NRB-issued debentures) 0.10 up to 5 lakh / 0.05 for 5-50 lakh / 0.02 above (text layer: ')= !)', ')=)%', ')=)@'; matches B24's bond table); item 3 (other securities) 0.15 / 0.12 / 0.10; item 5: 0.6 percent of the annual total service fee payable to the Board as regulation fee (the SEBON component inside the commission - later superseded by the transaction-based 0.015 percent fee [B04], transition date a Gate 002 item); item 6: no amount beyond the schedule fee is chargeable. Footnote on the schedule page: 'धितोपत्र व्यवसायी (धितोपत्र दलाल, धितोपत्र व्यापारी) (चौथो संशोधन) नियमावली, २०७९ द्वारा संशोधन' (rates set by the Fourth Amendment Regulation 2079). Adjacent Schedule 15 (rule 32(2)) carries the exchange transaction fee schedule (not quoted - out of C-02 scope; Gate 002 if needed). This fifth-amendment consolidated text is the latest pre-2081 version posted on sebon.gov.np (the Jestha-2081 amendment is NOT posted there - see A60 notes and the A60/A60-notes attempt evidence) - i.e. the pre-2081 in-force schedule for C-02. Full extracted text + rendered page retained in session staging (not committed; bulk-data ban).

## A62 — PRIMARY_CONFIRMED

source_id: A62
source_url: https://cdsc.com.np/downloads_files/2022_09_01_11_44_58_धितोपत्र कारोवार राफसाफ तथा फछ्र्यौट विनियमावली, २०६९ (पाँचौं संशोधन सहित ).pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: backtest+execution+risk
confidence: high
accessed_at_utc: 2026-12-10T02:09:00Z  accessed_at_npt: 2026-12-10T07:54:00+05:45
exact_quote: २१. क्लोज आउट सम्बन्धी व्यवस्था सिडिएससिले निर्धारण गर्न सक्ने: (१) यस विनियमावली बमोजिम राफसाफ सदस्यले राफसाफ सम्बन्धी कार्य सम्पन्न नगरेको कारणबाट क्लोज आउट गर्नु पर्ने अवस्था आएमा सो सम्बन्धमा तरिका, समय सीमा, शर्त र कार्यविधि सिडिएससिले निर्धारण गरे बमोजिम हुनेछ । (२) उपविनियम (१) बमोजिम क्लोज आउट गर्दा राफसाफ सदस्यले क्लोज आउट भएको कारोबार मुल्यको बीस प्रतिशत रकम थप गरी सिडिएससिमा बुझाउनु पर्नेछ ।
notes: R3.5a4 (C-07 primary pass). Located via the cdsc.com.np/bylaws listing (entry 'धितोपत्र कारोवार राफसाफ तथा फछ्र्यौट विनियमावली, २०६९ (पाँचौं संशोधन सहित )', upload path 2022_09_01). Fetch: curl --http1.1 + browser UA (HTTP 200, 306,817 bytes; PDF 1.5, 13 pages, Microsoft Word 2013 producer). TYPED Preeti text layer (pdftotext, decoded via the standard glyph mapping - the same method as A61) + rendered-page OCR cross-check per the OCR EVIDENCE RULE: rules 19-23 on PDF page 7 at 300 DPI, tesseract 5 nep+eng, psm 6 and psm 4 - the rule-21(2) 20-percent line is IDENTICAL across psm 6/psm 4 and the text-layer decode; the 20-percent-of-trade-value figure is independently confirmed by the five C-07 SECONDARY_VERIFIED rows (A24/A50/A51/A52/A53) - C-07's 20% is now PRIMARY-anchored. Rule 19(1) T+2 window (psm 4): 'राफसाफ सदस्यले कारोबार सम्पन्न भएको दिन बाहेक दुई कार्य दिन भित्र राफसाफ सम्बन्धी कार्य सम्पन्न नगरेमा ... सिडिएससिले क्लोज आउट गर्न सक्नेछ।'. Context: rule 11(2) CDSC commission 0.0175 percent of trade amount (organized-institution shares) / 50 percent of the broker transaction fee (other securities); rule 7(1) Rs 1,000,000 clearing-member security deposit. ATTEMPT EVIDENCE (the cheap leads per the R3.5a4 spec): the SEBON AR FY 2080/81 [A60] (re-fetched this session, full 114-page OCR) and the SEBON AR FY 2081/82 (fetched, 23,680,433 bytes, 123 pages, Preeti text layer decoded) contain NO close-out / EDIS / short-delivery / settlement-default sections - only general CDSC-role descriptions; A25's five-year close-out total is NOT reproduced in either AR. Full OCR transcripts + all PDFs retained in session staging (not committed; bulk-data ban). Per architect RULING 4 (2026-12-10): rule 19(1) T+2 is the official settlement window; A53's T+1 is broker safety advice, not the rule; the EDIS 11:00-vs-~10:00 difference is an actor/stage distinction (DP entry deadline vs client authorisation deadline), pending confirmation.

## A63 — PRIMARY_CONFIRMED

source_id: A63
source_url: https://cdsc.com.np/downloads_files/2018_10_04_08_33_07_mode_of_operation_for_edis_directive.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: backtest+execution+risk
confidence: high
accessed_at_utc: 2026-12-10T02:09:00Z  accessed_at_npt: 2026-12-10T07:54:00+05:45
exact_quote: ५. ग्राहकले 1:2 भित्र विद्युतिय निर्देशन पुर्जी जारी गर्नुपर्ने: (क) ग्राहकले आफूले कारोबार गरेको धितोपत्रको राफसाफ समयावधि 143 भन्दा अगावै अर्थात्‌ 1-2 भित्रमा नै विद्युतिय निर्देशन पुर्जी जारी गरि सक्नु cy ) ohana ... (ग) बुँदा (क) र (ख) अनुसार प्रविष्टि गर्दा निक्षेप सदस्यले हरेक कारोबारको राफसाफका लागि तोकिएको मिति (43) को बिहान ११ बजे भित्रमा गरी सक्नुपर्ने छ।
notes: R3.5a4 (C-07 primary pass). Located via the cdsc.com.np/bylaws listing (entry 'Mode of operation for EDIS', upload path 2018_10_04). Fetch: curl --http1.1 + browser UA (HTTP 200, 501,235 bytes; PDF 1.3, 6 pages, scanner producer - the embedded text layer is CID-mangled). OCR per the OCR EVIDENCE RULE: tesseract 5 nep+eng @300 DPI (pdftoppm; psm 6 over all 6 pages + psm 4 cross-checks on pp. 3/4/5 - the rule-7(ga) 11-AM line identical across psm 6/psm 4). OCR-FLAGS per the R3.5a4 spec: the deadline HOUR ('बिहान ११ बजे' = 11:00 AM of the designated clearing date) is an OCR-READ value - NOT build-critical until independently confirmed; the secondary rows (A50/A53/A24/A26) record '~10:00 AM / early afternoon T+1' for the CLIENT authorisation step - per architect RULING 4 (2026-12-10) the 11:00-vs-~10:00 difference is an actor/stage distinction (client EDIS authorisation deadline vs DP entry deadline), pending confirmation, queued for Gate 002; the T+2 window (A62 rule 19(1) / A63 rule 5(ka)) is the official window and A53's T+1 is broker safety advice, not the rule. The T+n tokens are OCR-garbled: '1:2'/'1-2' = T+2; '143' and '(43)' = garbled T-designation markers; '(140),(41),(142)' = T+0/T+1/T+2 - all flagged (the T+2 settlement itself is separately corroborated as SECONDARY_VERIFIED). Rule 5(kha) verbatim (psm 4): 'सफ्टवेयरमा हरेक दिन निर्देशन पुर्जी जारी गर्दा कारोबार हुने दिनहरू मध्ये पहिलो दिन (140), दोश्रो दिन (41) र तेश्रो दिन (142) को कारोबारको मात्र निर्देशन पुर्जी जारी गर्न सकिने व्यवस्था गरिनेछ |'. Rule 9 (DP-liability) verbatim (psm 6): 'ग्राहकले जारी गरेको विद्युतिय निर्देशन पुर्जीको कार्यान्वयन निक्षेप सदस्यले समयमा नै नगरेको कारणले ग्राहक क्लोज आउटमा परेमा सो बापतको क्षतिपूर्ति निक्षेप सदस्यले बेहोर्नु पर्नेछ |'. Preamble cites the Central Depository Service Bylaws 2068 (2nd amendment 2073) rule 29 and the CDS Service Regulation 2067 rule 30. Full OCR transcript + PDF retained in session staging (not committed; bulk-data ban).

## A64 — PRIMARY_CONFIRMED

source_id: A64
source_url: https://ird.gov.np/content/13632/economic-act--2083---information-booklet-on/
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: costs
confidence: high
accessed_at_utc: 2026-12-10T07:41:00Z  accessed_at_npt: 2026-12-10T13:26:00+05:45
exact_quote: नेपाल धितोपत्र बोर्डमा सूचीकरण भएको निकायको हितको निःसर्गबाट प्राप्त लाभमा बासिन्दा प्राकृतिकको हकमा ३६५ दिन भन्दा बढी अवधि स्वामित्वमा रहेकोमा ७.५ प्रतिशत र ३६५ दिन वा सोभन्दा कम अवधि स्वामित्वमा रहेकोमा १० प्रतिशतका दरले पुँजीगत लाभ कर अग्रिम असुल गर्ने व्यवस्था गरिएको र सो लाभ रकमलाई आय विवरण पेश गर्न नचाहनेको हकमा अन्तिम रुपमा कर क्ट्री हुने भुक्तानी मानिएको छ ।
notes: R3.5b (C-01 primary pass). Located on the ird.gov.np exemption-category listing (entry 'आर्थिक ऐन, २०८३ : कर छुट, सहुलियत र अन्य ब्यवस्था सम्बन्धी जानकारीमूलक पुस्तिका'; PDF embedded in the page HTML on the GoN media host). Fetch: curl --http1.1 + browser UA (HTTP 200, 737,043 bytes; PDF 1.7, 49 pages, Word 2016, CreationDate 2026-09-07 = pre-exemption Bhadra 2083). Text layer glyph-mangled (Kalimati class) so the booklet was OCR'd per the OCR EVIDENCE RULE: tesseract 5 nep+eng @300 DPI (pdftoppm; psm 6 over all 49 pages + psm 4 cross-check on p.11 - the passage identical; one OCR token garbled: 'kTRI' for kataTI in the final sentence, flagged). OCR-read values corroborated: 7.5/10/365 by B25 (now the official schedule itself), B27, B14, B01; the ADVANCE-collection + FINAL-tax treatment corroborated by B02/B04/B16 and B33 - the final-tax designation moves from SECONDARY to official-text-anchored. The booklet predates the Asoj s.18(1) exemption notice and carries the pre-exemption rates only. Full OCR transcript + PDF retained in session staging (not committed; bulk-data ban).

## A67 — PRIMARY_CONFIRMED

source_id: A67
source_url: https://www.sebon.gov.np/uploads/2023/06/07/o8mR5IHuhUqqgYL5yxMfvpbvjv5jCK5WhRgkkOcK.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: reference+backtest
confidence: high
accessed_at_utc: 2026-12-11T02:05:00Z  accessed_at_npt: 2026-12-11T07:50:00+05:45
exact_quote: १२. ... (६) यस विनियममा अन्यत्र जुनसुकै कुरा लेखिएको भए तापनि सूचीकृत संगठित संस्थाले बोनस सेयर, हकप्रद सेयर, नगद लाभांश घोषणा वा अन्य कुनै संस्थागत गतिविधिको कारणले धितोपत्रको मूल्यमा उल्लेखनीय परिवर्तन हुने अवस्था भएमा नेप्सेले मूल्य समायोजन गरी नयाँ मूल्य दिन सक्नेछ ।
notes: R3.5c (A.10 primary pass). Located via the sebon.gov.np/bylaws listing (entry 'धितोपत्र कारोवार सञ्चालन विनियमावली, २०७५ (दोश्रो संशोधन सहित )'). TWO official texts fetched and cross-verified: (1) the second-amendment standalone PDF (sebon.gov.np/uploads/2022/04/18/SKk8ea3vAtUvy01yv6dvFMMIFLwggT2G1TNJH8AQ.pdf, HTTP 200, 137,537 bytes, 14 pages, Word 2010 producer, Preeti legacy text layer) - rule 12(6) on PDF p.4; (2) the third-amendment consolidated text inside the compilation 'धितोपत्र तथा वस्तु विनिमयसम्बन्धी विनियम, निर्देशिका तथा निर्देशन सङ्ग्रह २०८०' (located on sebon.gov.np/compiled-laws, entry dated 2023-06-07; HTTP 200, 3,775,970 bytes, 366 pages, Adobe PDF Library) - the same passage verified on internal p. ~323 area. OCR per the OCR EVIDENCE RULE: tesseract 5 nep+eng, psm 6 + psm 4 cross-check - the rule-12(6) passage IDENTICAL across both psm modes in BOTH documents (300 DPI on the standalone, 200 DPI on the compilation). NOTE: the bylaw is the A58 INSTRUMENT FAMILY (the April-2026 package is the FOURTH amendment 2082 to this bylaw); this third-amendment consolidated text is the latest publicly hosted version - the fourth-amendment consolidated text is not posted on sebon.gov.np (bylaws listing still carries the second-amendment standalone; the listing entry for the standalone first-amendment-era text of the Securities Listing Bylaw 2075 returns HTTP 404 - attempt evidence). RULE 12(6) IS THE PRIMARY ANCHOR FOR NEPSE'S PRICE-ADJUSTMENT AUTHORITY AND ITS TRIGGER EVENTS (incl. cash dividend as a listed trigger). The FORMULA and the EX-DATE RULE remain UNKNOWN at primary level - Gate 002 fetch plan: NEPSE market-operations circular / operating manual via an authenticated nepalstock.com browser session (the SPA accessToken barrier, same class as A58/D17 - 6 bylaw/notice listing endpoints probed this session, all 401), the NEPSE Market Operations Department's adjustment circular, broker-TMS documentation, and the fourth-amendment consolidated bylaw text (A58 fetch) to check for added methodology. Context rules in the same rule 12: (4) no-trade 15 consecutive days -> NEPSE may open the price-change limit for the first trade; (5) NEPSE sets the price limit for the first trade after listing; rule 13: minimum tick 10 paisa. RULING 8 (architect, R3.5c-tail input, relayed 2026-12-11): the formula and ex-date rule are EMPIRICALLY DETERMINABLE without the operational circular - from unadjusted prices (D14) plus the bonus/rights/cash ledger vs reference-price behaviour on ex-dates: cash-only tests whether the reference is unchanged (A70 reports NO adjustment; the candidate form subtracts cash - subtracting cash when NEPSE does not adjust would distort every return around every dividend, the BUILD-CRITICAL first-class question); bonus-only: prior_close/reference ~ 1+B confirms divide-by-(1+B); rights-only: solve for the subscription price, confirming (close+sub*R)/(1+R) and whether sub = Rs 100; combined: fit both ratios; ex-date timing: which session's reference moves settles the ex-date rule. BINDING: the Gate 002 plan becomes EMPIRICAL DETERMINATION FIRST, with the circular as corroboration if obtainable; the UNKNOWN stays a scheduled testable item, not an indefinite blocker. R3.5d deep pass (2026-12-12): full-text term sweep of BOTH official texts re-fetched byte-size-identical (the standalone 137,537 B; the third-amendment consolidated compilation 3,775,970 B, the bylaw at PDF pp. 323-350) - rule 12(6) remains the ONLY adjustment provision in either text; the terms for price adjustment (मूल्य समायोजन), reference price (सन्दर्भ मूल्य), book closure (बुक/पुस्तक/खाता बन्द) and record date (अभिलेख मिति/रेकर्ड) appear nowhere else (the अभिलेख hits are member transaction record-keeping, rules 2(4)/19/20; खारेज = the 2055 bylaw repeal). Negative sweeps likewise on A62/A63 (CDSC instruments: settlement/EDIS mechanics only - zero record-date/book-closure/adjustment terms) and the A59 directive (points 11/19 read in full, psm 6 == psm 4 - no adjustment reference; the adjustment term absent from the entire 19-point text). SEBON guidelines (both listing pages, 10 items) + compiled-laws + bylaws listings: no operational circular, no post-2080 compilation, the bylaws listing still posts only the second-amendment standalone. nepalstock.com public pages: the homepage is a 2,830-B SPA shell, circular/circular/list 401, data.nepalstock.com unreachable via the fetch layer; the homepage carries a live per-event Price Adjusted - SYMBOL notice category (MLBL/BGWT/CBBL, Dec 2026) whose PDFs sit behind the 401 listing API - per-event outcome notices, not methodology. The fourth amendment itself (A76) does NOT amend 12(6) and adds no formula/ex-date rule. CONCLUSION: the FORMULA and EX-DATE RULE are genuinely absent from every retrievable text - UNKNOWN stands with the RULING 8 EMPIRICAL DETERMINATION FIRST plan and BOTH cash-dividend candidate forms per RULING 10 (A70 none vs the theoretical subtract).

## A68 — PRIMARY_CONFIRMED

source_id: A68
source_url: https://www.sebon.gov.np/uploads/2023/06/07/o8mR5IHuhUqqgYL5yxMfvpbvjv5jCK5WhRgkkOcK.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: reference
confidence: high
accessed_at_utc: 2026-12-11T02:05:00Z  accessed_at_npt: 2026-12-11T07:50:00+05:45
exact_quote: ७. बोनस, हकप्रद शेयरको सूचीकरण : (१) सूचीकृत संगठित संस्थाले बोनस शेयर वा हकप्रद शेयर जारी गरेमा त्यस्तो शेयर कारोबार गर्नका लागि सूचीकरण गराउनु पर्नेछ । ... ५, संगठित संस्थाले लाभांश, बोनस, वा हकप्रद शेयर निष्कासन गर्ने निर्णय गरेमा कुन मिति सम्म कायम रहेको शेयरधनीले त्यस्तो लाभांश, बोनस, वा हकप्रद शेयर पाउने हो सो सम्बन्धी जानकारी त्यस्तो निर्णय हुने बित्तिकै वा भोलिपल्ट कारोबार शुरु हुनु अघि नेप्सेलाई दिनुपर्नेछ ।
notes: R3.5c (A.10 primary pass). The standalone listing-bylaw link on the sebon.gov.np/bylaws listing (entry 'धितोपत्र सूचीकरण विनियमावली, २०७५', listing 2020-03-18, legacy uploads/HfeMnw... path) returns HTTP 404 - attempt evidence; the text is carried in the same compilation 2080 as A67 (fetch record there). OCR per the OCR EVIDENCE RULE: tesseract 5 nep+eng @200 DPI, psm 6 + psm 4 cross-check on PDF pp. 352/364 - both passages identical across modes. Rule 7(2)-(4): the bonus/rights listing application (AGM decision, quantity/value details, ...); rule 6: the listing agreement per Schedule 4. This anchors the ISSUER record-date disclosure duty; the EXCHANGE-side ex-date/trading-resumption rule at the adjusted price remains UNKNOWN (Gate 002, with A67's plan).

## A69 — PRIMARY_CONFIRMED

source_id: A69
source_url: https://sebon.gov.np/uploads/uploads/8vjyqESdkGGheki88AA5NS2yremG1FMX8VpMw0ZO.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: reference
confidence: medium-high
accessed_at_utc: 2026-12-11T02:05:00Z  accessed_at_npt: 2026-12-11T07:50:00+05:45
exact_quote: Issued at Fixed Price, normally Rs.100 ... the depositories provide to the concerned company/ RTA, the details of the investors and their electronic holdings as on record / book closure date for reckoning the entitlement of corporate benefit. ... Ex-Dividend Once the issuing company announces a date of record for their dividend, the first day of trading after that date is exdividend for that security.
notes: R3.5c (A.10 context pass). Located via web search of sebon.gov.np-hosted PDFs. Fetch: curl --http1.1 + browser UA over https (HTTP 200, 795,596 bytes, 132 pages, Adobe PDF Library 10.0.1, typed English text layer - no OCR needed). CAVEATS per the evidence rule: (1) the handbook is a 2020 educational publication, not a legislative instrument - it describes; it does not legislate; (2) the glossary ex-dividend definition is the generic international convention (US-style record-date/ex-date), NOT evidence of NEPSE's ex-date practice - flagged to prevent misuse; (3) 'rights at fixed price normally Rs.100' corroborates the Rs-100 right-issue price used by practitioner calculators (A31/A70/A71). The handbook contains NO NEPSE price-adjustment formula and NO NEPSE ex-date rule.

## A72 — PRIMARY_CONFIRMED

source_id: A72
source_url: https://www.sebon.gov.np/uploads/2022/04/18/SKk8ea3vAtUvy01yv6dvFMMIFLwggT2G1TNJH8AQ.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: backtest
confidence: high
accessed_at_utc: 2026-12-11T15:03:15Z  accessed_at_npt: 2026-12-11T20:48:15+05:45
exact_quote: १२. ... (४) कुनै धितोपत्रको कारोवार लगातार पन्ध्र दिनसम्म नभएमा त्यस पछि हुने पहिलो कारोबारका लागि नेप्सेले मूल्य परिवर्तनको सीमालाई खुल्ला गर्न सक्नेछ ।
notes: BUILD-CRITICAL per architect RULING 9: a backtester that hard-caps every fill at the ordinary band (+/-15% since 2026-04-20; this second-amendment text itself carries the older 2% band at rule 12(1)-(3) - dated-bands regime applies) will WRONGLY REJECT real fills on resumption after 15 consecutive no-trade days: NEPSE may open the price-change limit for the first trade. A band-exemption case the fill logic must handle; registered to the backtest module's open items and RESEARCH_LOCK. R3.5c-tail2 (architect RULING 9 promotion). The R3.5c session read this rule and summarized it in the A67 notes; this row quotes it verbatim per RULING 9. The staged PDF/OCR did not survive the sandbox recycle, so the quote was extracted this session by RE-FETCHING THE A67-REGISTERED STANDALONE TEXT at its registered URL (HTTP 200, 137,537 bytes, PDF 1.5, 14 pages - byte-size identical to the A67 fetch record; no new source). OCR per the A67 method: tesseract 5 nep(tessdata_fast)+eng @300 DPI on PDF p.4, psm 6 + psm 4 - every quoted token identical across modes; the same OCR run reproduces the A67-registered rule-12(6) passage verbatim (pipeline validated against the registered ground truth). Rule-12 subrules (1)-(3) elided in the quote as at A67. The bylaw is the A58 instrument family (second-amendment standalone text; the April-2026 package is the fourth amendment to this bylaw).

## A73 — PRIMARY_CONFIRMED

source_id: A73
source_url: https://www.sebon.gov.np/uploads/2022/04/18/SKk8ea3vAtUvy01yv6dvFMMIFLwggT2G1TNJH8AQ.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: backtest+reference
confidence: high
accessed_at_utc: 2026-12-11T15:03:15Z  accessed_at_npt: 2026-12-11T20:48:15+05:45
exact_quote: १२. ... (५) धितोपत्रको सूचीकरण पश्चात हुने पहिलो कारोवारको लागि आदेशको प्रविष्टि गर्दा उल्लेख हुने मूल्यको सीमा नेप्सेले समय-समयमा तोक्न सक्नेछ ।
notes: BUILD-CRITICAL per architect RULING 9: the IPO first-day price limit is NOT the ordinary +/-15% band - NEPSE itself specifies the first-trade-after-listing price limit from time to time; ties to the Rs 100-300 listing-day opening range (RESEARCH_LOCK build-critical row 12, still SECONDARY_VERIFIED pending the NEPSE primary notice). Registered to the backtest module's open items and RESEARCH_LOCK. R3.5c-tail2 (architect RULING 9 promotion). The R3.5c session read this rule and summarized it in the A67 notes; this row quotes it verbatim per RULING 9. The staged PDF/OCR did not survive the sandbox recycle, so the quote was extracted this session by RE-FETCHING THE A67-REGISTERED STANDALONE TEXT at its registered URL (HTTP 200, 137,537 bytes, PDF 1.5, 14 pages - byte-size identical to the A67 fetch record; no new source). OCR per the A67 method: tesseract 5 nep(tessdata_fast)+eng @300 DPI on PDF p.4, psm 6 + psm 4 - every quoted token identical across modes; the same OCR run reproduces the A67-registered rule-12(6) passage verbatim (pipeline validated against the registered ground truth). Rule-12 subrules (1)-(3) elided in the quote as at A67. The bylaw is the A58 instrument family (second-amendment standalone text; the April-2026 package is the fourth amendment to this bylaw).

## A74 — PRIMARY_CONFIRMED

source_id: A74
source_url: https://www.sebon.gov.np/uploads/2022/04/18/SKk8ea3vAtUvy01yv6dvFMMIFLwggT2G1TNJH8AQ.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: execution+backtest
confidence: high
accessed_at_utc: 2026-12-11T15:03:15Z  accessed_at_npt: 2026-12-11T20:48:15+05:45
exact_quote: १३. न्यूनतम मूल्य परिवर्तन : (१) धितोपत्र व्यवसायीले धितोपत्रको कारोवारको लागि विनियम १२ बमोजिम मूल्य परिवर्तन सीमा प्रविष्ट गर्दा न्यूनतम दश पैसा वा दश पैसाले भाग जाने मूल्यमा आदेश प्रविष्टी गर्नु पर्नेछ ।
notes: BUILD-CRITICAL per architect RULING 9: minimum tick 10 paisa (Rs 0.10) - every simulated limit price must be a multiple of Rs 0.10, an execution constraint for the order/fill logic (and for any optimizer output). Registered to the execution/backtest open items and RESEARCH_LOCK. OCR FLAG: psm 4 misreads the rule heading digits (the rule number १३. as १२. and the subrule marker (१) as ११) - the quote carries the psm 6 heading; the operative text after the subrule marker is identical across modes. R3.5c-tail2 (architect RULING 9 promotion). The R3.5c session read this rule and summarized it in the A67 notes; this row quotes it verbatim per RULING 9. The staged PDF/OCR did not survive the sandbox recycle, so the quote was extracted this session by RE-FETCHING THE A67-REGISTERED STANDALONE TEXT at its registered URL (HTTP 200, 137,537 bytes, PDF 1.5, 14 pages - byte-size identical to the A67 fetch record; no new source). OCR per the A67 method: tesseract 5 nep(tessdata_fast)+eng @300 DPI on PDF p.4, psm 6 + psm 4 - every quoted token identical across modes; the same OCR run reproduces the A67-registered rule-12(6) passage verbatim (pipeline validated against the registered ground truth). Rule-12 subrules (1)-(3) elided in the quote as at A67. The bylaw is the A58 instrument family (second-amendment standalone text; the April-2026 package is the fourth amendment to this bylaw).

## A75 — PRIMARY_CONFIRMED

source_id: A75
source_url: https://sebon.gov.np/uploads/uploads/8vjyqESdkGGheki88AA5NS2yremG1FMX8VpMw0ZO.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: reference+costs
confidence: medium-high
accessed_at_utc: 2026-12-11T02:05:00Z  accessed_at_npt: 2026-12-11T07:50:00+05:45
exact_quote: Issued at Fixed Price, normally Rs.100
notes: BUILD-CRITICAL per architect RULING 9: 'rights at fixed price normally Rs.100' is OFFICIALLY corroborated - the sub = Rs 100 parameter of the rights adjustment formula ((close + sub x R) / (1 + R)) now has an official anchor, while the FORMULA ITSELF still does not (the distinction recorded; the formula remains the Gate 002 EMPIRICAL DETERMINATION FIRST item per architect RULING 8). Machine-copied from the A69 register row's exact_quote field (first ellipsis-bounded segment) - the same SEBON investors' handbook passage already fetched, quoted and caveated at A69 (a 2020 educational publication, not a legislative instrument; authoritative for the Rs-100 practice convention it describes). No new fetch: A69's URL and access stamps carried over. Registered to cost_tax_model (bonus/rights WACC mechanics, open item 5) and RESEARCH_LOCK.

## A77 — PRIMARY_CONFIRMED

source_id: A77
source_url: https://www.sebon.gov.np/uploads/2026/09/23/XZ2PIQSc3ex13WQTrjDDYja6VCu03AhRuMyCMiLQ.pdf
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: calendar/disclosure
confidence: high
accessed_at_utc: 2026-12-13T11:17:00Z  accessed_at_npt: 2026-12-13T17:02:00+05:45
exact_quote: धारण गरेको शेयरको ५ प्रतिशत वा सोभन्दा बढी शेयर बिक्री गर्ने भएमा बिक्री गर्नुभन्दा कम्तीमा १५ दिन अगावै सम्बन्धित कम्पनीलाई जानकारी दिनुपर्ने र त्यस्तो सूचना नेप्सेमार्फत सार्वजनिक गर्ने व्यवस्था गरिएको छ। सूचनाको वैधता तीन महिनासम्म रहने व्यवस्था पनि गरिएको छ। यो व्यवस्था धितोपत्रसम्बन्धी ऐन, २०६३ को दफा ८४(१) अन्तर्गत जारी निर्देशनको आधारमा कार्यान्वयनमा आएको हो।
notes: R4.1a. Fetch: curl --http1.1 + browser UA, HTTP 200, 681,499B, PDF 1.7, 14pp, created 2026-09-23; hyphenated URL 404s - live path /uploads/2026/09/23/. Text layer Kalimati-mangled -> quote OCR-derived (A59 rule): tesseract nep+eng @300DPI, psm 6 + psm 4, operative tokens identical. Fundamental shareholder: 1%+ if paid-up > Rs 25 crore, else 5%+. Staging holds PDF + transcripts (bulk-data ban).

## B25 — PRIMARY_CONFIRMED

source_id: B25
source_url: https://ird.gov.np/content/13609/tax-rate-for-natural-persons-for-the
source_type: official_pdf
status: PRIMARY_CONFIRMED
affects_module: costs
confidence: high
accessed_at_utc: 2026-12-10T07:34:00Z  accessed_at_npt: 2026-12-10T13:19:00+05:45
exact_quote: (३) नेपाल धितोपत्र बोर्डमा सूचीकरण भएको निकायमा तीन सय पैसट्टी दिनभन्दा बढी अवधि स्वामित्वमा रहेको हितको निःसर्गबाट प्राप्त लाभको हकमा सात दशमलव पाँच र तीन सय पैसट्ठी दिन वा सोभन्दा कम अबधि स्वामित्वमा रहेको हितको निःसर्गबाट प्राप्त लाभको हकमा दश प्रतिशतका दरले कर लाग्नेछ।
notes: R3.5b (C-01 primary pass). The PDF-viewer barrier of the verification pass is resolved: the schedule PDF embedded in the page HTML (GoN media host giwmscdnone.gov.np, extracted from the fetched page bytes) fetched via curl --http1.1 + browser UA (HTTP 200, 541,123 bytes; PDF 1.5, 6 pages, Microsoft Word 2016 producer, CreationDate 2026-08-07 = 22 Shrawan 2083, matching the page title 'आ.व.२०८३।०८४ लागि करको दर प्राकृतिक व्यक्तिको लागि'). TYPED document but the embedded text layer is glyph-mangled (Kalimati-class), so the quote is OCR-derived per the OCR EVIDENCE RULE: tesseract 5 nep+eng @300 DPI (pdftoppm; psm 6 over all 6 pages + psm 4 cross-check - the capital-gains block identical). The schedule is the WINDOW-2 statutory text published at FY start and NOT updated for the Asoj s.18(1) exemption: listed-entity (NEPSE) gains of resident natural persons 7.5% (>365 days) / 10% (<=365 days) - the rates corroborated by B27 (Bill stage), B14 and kharchapatra B01; the 365-day token OCRs with the ta/thha ambiguity ('paisattI/paisatThI') - flagged, value corroborated by the secondary rows. The same page also carries non-resident individuals 25% and non-business land/buildings 7.5% (>=5 yrs) / 10% (<5 yrs), and the slabs 1/10/20/27/29 + 2% ss-service surcharge for single residents. The ird.gov.np page is STILL LIVE with this pre-exemption schedule (checked 2026-12-10) - the class of '10%/7.5% as current' post-notice sources (B33). The post-notice effective rates are carried by the s.18(1) gazette notice (A65 reproduction; A66 official text pending). Full OCR transcript + PDF retained in session staging (not committed; bulk-data ban).
