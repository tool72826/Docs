# Gate 000 - source-register manifest (mechanical completeness surface)

Generated: 2026-12-12T10:52:01Z by scripts/r35e/gen_manifest.py from the
register CSVs at Docs main 4e9d86e258278fb2c1bd4c39ae1ab0b3e82567bd676d95befeaa8585f3736872.
Per architect RULING 12 (relayed 2026-12-12): generated MECHANICALLY from the
CSVs at EVERY register touch; small, ASCII, no hand-editing - this file is the
completeness verification surface both sides can read. Strict parse: skip the
#-preamble lines, one 11-column header, every data row exactly 11 fields.

## Per-file measurement

### source_register.csv (60 data rows measured; preamble declares 60; A01-A37, B01-B23) - MATCH
- bytes: 40567; sha256: 084c3e8cb0d711084a56d120b8c3dd4fe6d35b01c2204c99a5a84bac5f087747
- preamble lines: 5; header 11-column: OK; malformed rows: 0
- measured rows: 60 (A01-A37, B01-B23)
- ordered source_id list (60):
  A01,A02,A03,A04,A05,A06,A07,A08,A09,A10,A11,A12,A13,A14,A15,A16,A17,A18,A19,A20,A21,A22,A23,A24,A25
  A26,A27,A28,A29,A30,A31,A32,A33,A34,A35,A36,A37,B01,B02,B03,B04,B05,B06,B07,B08,B09,B10,B11,B12,B13
  B14,B15,B16,B17,B18,B19,B20,B21,B22,B23
- statuses: SECONDARY_VERIFIED 28, SECONDARY 21, CONFLICTED 5, PRIMARY_PENDING 3, UNKNOWN 2, SOURCE_CONFIRMED 1

### source_register_part2.csv (29 data rows measured; preamble declares 29; A38-A66) - MATCH
- bytes: 51709; sha256: 5e7d2f83231243a85a4ca8f1bd2d175a3eb959612761ec8158a736d3841bc4f6
- preamble lines: 5; header 11-column: OK; malformed rows: 0
- measured rows: 29 (A38-A66)
- ordered source_id list (29):
  A38,A39,A40,A41,A42,A43,A44,A45,A46,A47,A48,A49,A50,A51,A52,A53,A54,A55,A56,A57,A58,A59,A60,A61,A62
  A63,A64,A65,A66
- statuses: SECONDARY 16, PRIMARY_CONFIRMED 6, SECONDARY_VERIFIED 4, PRIMARY_PENDING 2, SOURCE_CONFIRMED 1

### source_register_part3.csv (51 data rows measured; preamble declares 51; D01-D17, L01-L34) - MATCH
- bytes: 40095; sha256: fb618a21623e07882663ad1e9e0ee80f0381cfeacb75a704ed6f2cb5a1bfc863
- preamble lines: 4; header 11-column: OK; malformed rows: 0
- measured rows: 51 (D01-D17, L01-L34)
- ordered source_id list (51):
  D01,D02,D03,D04,D05,D06,D07,D08,D09,D10,D11,D12,D13,D14,D15,D16,D17,L01,L02,L03,L04,L05,L06,L07,L08
  L09,L10,L11,L12,L13,L14,L15,L16,L17,L18,L19,L20,L21,L22,L23,L24,L25,L26,L27,L28,L29,L30,L31,L32,L33
  L34
- statuses: SOURCE_CONFIRMED 25, SECONDARY 21, PRIMARY_CONFIRMED 3, LOCATED 1, SECONDARY_VERIFIED 1

### source_register_part4.csv (20 data rows measured; preamble declares 20; A67-A76, B24-B33) - MATCH
- bytes: 40824; sha256: 1a8b33fc52bbd6909996ef66936a7ca1e9f46661c1e281aa770ed502f69443bf
- preamble lines: 4; header 11-column: OK; malformed rows: 0
- measured rows: 20 (A67-A76, B24-B33)
- ordered source_id list (20):
  A67,A68,A69,A70,A71,A72,A73,A74,A75,A76,B24,B25,B26,B27,B28,B29,B30,B31,B32,B33
- statuses: PRIMARY_CONFIRMED 8, SECONDARY 8, SECONDARY_VERIFIED 3, SOURCE_CONFIRMED 1

## Cross-file checks and totals

- files: 4; total measured data rows: 160
- unique source_ids: 160; cross-file duplicate IDs: NONE
- status totals (all files): SECONDARY 66, SECONDARY_VERIFIED 36, SOURCE_CONFIRMED 28, PRIMARY_CONFIRMED 17, CONFLICTED 5, PRIMARY_PENDING 5, UNKNOWN 2, LOCATED 1

End of manifest (mechanical output; regenerate at every register touch).
