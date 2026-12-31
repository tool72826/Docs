# Gate 000 - source-register manifest (mechanical completeness surface)

Generated: 2026-12-31T01:48:45Z by scripts/manifest_gen.py at the GATE-002b register touch (p1-d14-retag) from the register CSVs at the Docs commit f41e848c25266da5fbbc45289b920bf6cd236b3f0062d0fc7a6f50d451cea4e6 (the landed head this commit is built on). Per architect RULING 12 (relayed 2026-12-12) and RULING 24 (relayed 2026-12-22): generated MECHANICALLY from the CSVs at EVERY register touch; small, ASCII, no hand-editing - this file is the SOLE AUTHORITY for register totals. Strict parse: skip the #-preamble lines, one 11-column header, every data row exactly 11 fields.

## Per-file measurement

### source_register.csv (60 data rows measured; preamble declares 60; A01-A37, B01-B23) - MATCH
- bytes: 42139; sha256: f8be3c2ae7453b2ab24c850d43d98837a04c2c38d08da380aa3dfe09805b4a66
- preamble lines: 5; header 11-column: OK; malformed rows: 0
- measured rows: 60 (A01-A37, B01-B23)
- ordered source_id list (60):
  A01,A02,A03,A04,A05,A06,A07,A08,A09,A10,A11,A12,A13,A14,A15,A16,A17,A18,A19,
  A20,A21,A22,A23,A24,A25,A26,A27,A28,A29,A30,A31,A32,A33,A34,A35,A36,A37,B01,
  B02,B03,B04,B05,B06,B07,B08,B09,B10,B11,B12,B13,B14,B15,B16,B17,B18,B19,B20,
  B21,B22,B23
- statuses: SECONDARY_VERIFIED 28, SECONDARY 21, CONFLICTED 5, PRIMARY_PENDING 3, UNKNOWN 2, SOURCE_CONFIRMED 1

### source_register_part2.csv (29 data rows measured; preamble declares 29; A38-A66) - MATCH
- bytes: 51659; sha256: c8d4947331c3fc2d1a7e277df9def4446eab946d8e71de94fd3bcbd13be00c6a
- preamble lines: 5; header 11-column: OK; malformed rows: 0
- measured rows: 29 (A38-A66)
- ordered source_id list (29):
  A38,A39,A40,A41,A42,A43,A44,A45,A46,A47,A48,A49,A50,A51,A52,A53,A54,A55,A56,
  A57,A58,A59,A60,A61,A62,A63,A64,A65,A66
- statuses: SECONDARY 16, PRIMARY_CONFIRMED 6, SECONDARY_VERIFIED 4, PRIMARY_PENDING 2, SOURCE_CONFIRMED 1

### source_register_part3.csv (51 data rows measured; preamble declares 51; D01-D17, L01-L34) - MATCH
- bytes: 40611; sha256: fc56ed8957442160a03c8c36d541faffc5b7e464b06689d2c9377be979312eab
- preamble lines: 4; header 11-column: OK; malformed rows: 0
- measured rows: 51 (D01-D17, L01-L34)
- ordered source_id list (51):
  D01,D02,D03,D04,D05,D06,D07,D08,D09,D10,D11,D12,D13,D14,D15,D16,D17,L01,L02,
  L03,L04,L05,L06,L07,L08,L09,L10,L11,L12,L13,L14,L15,L16,L17,L18,L19,L20,L21,
  L22,L23,L24,L25,L26,L27,L28,L29,L30,L31,L32,L33,L34
- statuses: SOURCE_CONFIRMED 26, SECONDARY 21, PRIMARY_CONFIRMED 3, SECONDARY_VERIFIED 1

### source_register_part4.csv (20 data rows measured; preamble declares 20; A67-A76, B24-B33) - MATCH
- bytes: 40784; sha256: 8ac9749d7a5519bbf2d5aa8880273498d3f61ea13d5a097728b3a07cebe9549c
- preamble lines: 4; header 11-column: OK; malformed rows: 0
- measured rows: 33 (A89-A121)
- measured rows: 20 (A67-A76, B24-B33)
- ordered source_id list (20):
  A67,A68,A69,A70,A71,A72,A73,A74,A75,A76,B24,B25,B26,B27,B28,B29,B30,B31,B32,
  B33
- statuses: PRIMARY_CONFIRMED 8, SECONDARY 8, SECONDARY_VERIFIED 3, SOURCE_CONFIRMED 1

### source_register_part5.csv (12 data rows measured; preamble declares 12; A77-A88) - MATCH
- bytes: 16099; sha256: b8542d7cba7108158c659a5a0956cd02844469001127a8ccf5289889d9911d92
- preamble lines: 5; header 11-column: OK; malformed rows: 0
- measured rows: 12 (A77-A88)
- ordered source_id list (12):
  A77,A78,A79,A80,A81,A82,A83,A84,A85,A86,A87,A88
- statuses: SECONDARY_VERIFIED 7, SECONDARY 3, PRIMARY_CONFIRMED 1, SOURCE_CONFIRMED 1

### source_register_part6.csv (33 data rows measured; preamble declares 33; A89-A121) - MATCH
- bytes: 31440; sha256: da64344740d12ceaa5ac0b917cb98d3050370fb8e542c4a0892bfdeb9ea7b11c
- preamble lines: 4; header 11-column: OK; malformed rows: 0
- measured rows: 33 (A89-A121)
- ordered source_id list (33):
  A89,A90,A91,A92,A93,A94,A95,A96,A97,A98,A99,A100,A101,A102,A103,A104,A105,A106,A107,
  A108,A109,A110,A111,A112,A113,A114,A115,A116,A117,A118,A119,A120,A121
- statuses: SECONDARY 19, SOURCE_CONFIRMED 6, SECONDARY_VERIFIED 4, CONFLICTED 3, PRIMARY_PENDING 1

## Cross-file checks and totals

- files: 6; total measured data rows: 205
- unique source_ids: 205; cross-file duplicate IDs: NONE
- status totals (all files): SECONDARY 88, SECONDARY_VERIFIED 47, SOURCE_CONFIRMED 36, PRIMARY_CONFIRMED 18, CONFLICTED 8, PRIMARY_PENDING 6, UNKNOWN 2

End of manifest (mechanical output; regenerate at every register touch).
