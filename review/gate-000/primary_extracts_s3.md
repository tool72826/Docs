# Gate 000 — primary regulatory extracts, section file s3 of 4 (the RULING-30 split)

The preamble notes and the section index live in review/gate-000/primary_extracts.md.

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

