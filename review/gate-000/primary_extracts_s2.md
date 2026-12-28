# Gate 000 — primary regulatory extracts, section file s2 of 4 (the RULING-30 split)

The preamble notes and the section index live in review/gate-000/primary_extracts.md.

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
notes: R3.5a4 (C-07 primary pass). Located via the cdsc.com.np/bylaws listing (entry 'Mode of operation for EDIS', upload path 2018_10_04). Fetch: curl --http1.1 + browser UA (HTTP 200, 501,235 bytes; PDF 1.3, 6 pages, scanner producer - the embedded text layer is CID-mangled). OCR per the OCR EVIDENCE RULE: tesseract 5 nep+eng @300 DPI (pdftoppm; psm 6 over all 6 pages + psm 4 cross-checks on pp. 3/4/5 - the rule-7(ga) 11-AM line identical across psm 6/psm 4). OCR-FLAGS per the R3.5a4 spec: the deadline HOUR ('बिहान ११ बजे' = 11:00 AM of the designated clearing date) is an OCR-READ value - NOT build-critical until independently confirmed; the secondary rows (A50/A53/A24/A26) record '~10:00 AM / early afternoon T+1' for the CLIENT authorisation step - per architect RULING 4 (2026-12-10) the 11:00-vs-~10:00 difference is an actor/stage distinction (client EDIS authorisation deadline vs DP entry deadline), pending confirmation, queued for Gate 002; the T+2 window (A62 rule 19(1) / A63 rule 5(ka)) is the official window and A53's T+1 is broker safety advice, not the rule. The T+n tokens are OCR-garbled: '1:2'/'1-2' = T+2; '143' and '(43)' = garbled T-designation markers; '(140),(41),(142)' = T+0/T+1/T+2 - all flagged (the T+2 settlement itself is separately corroborated as SECONDARY_VERIFIED). Rule 5(kha) verbatim (psm 4): 'सफ्टवेयरमा हरेक दिन निर्देशन पुर्जी जारी गर्दा कारोबार हुने दिनहरू मध्ये पहिलो दिन (140), दोश्रो दिन (41) र तेश्रो दिन (142) को कारोबारको मात्र निर्देशन पुर्जी जारी गर्न सकिने व्यवस्था गरिनेछ |'. Rule 9 (DP-liability) verbatim (psm 6): 'ग्राहकले जारी गरेको विद्युतिय निर्देशन पुर्जीको कार्यान्वयन निक्षेप सदस्यले समयमा नै नगरेको कारणबाट ग्राहक क्लोज आउटमा परेमा सो बापतको क्षतिपूर्ति निक्षेप सदस्यले बेहोर्नु पर्नेछ |'. Preamble cites the Central Depository Service Bylaws 2068 (2nd amendment 2073) rule 29 and the CDS Service Regulation 2067 rule 30. Full OCR transcript + PDF retained in session staging (not committed; bulk-data ban).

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

