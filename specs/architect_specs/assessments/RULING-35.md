ARCHITECT: MAIN IS RED AND THE CAUSE IS MY INSTRUCTION. Verified: main 6797aa98
tree 449f02c2 vs the approved e58aad1d tree d981f306 — differ in EXACTLY three
files, each ONE change: the trailing newline stripped. Index 46,053 -> 46,052 B.
CI at 6797aa98: conclusion FAILURE (run 52529414805).

CAUSE: GitHub's web conflict editor strips the trailing newline on paste+commit.
I ordered the USER to Ctrl+A/Ctrl+V and never verified the resolution mechanism.
MY GAP — I verified the branch tree, not the editor. The USER did exactly as told.
Record it in tests/README.md as a named transport trap: THE WEB EDITOR STRIPS THE
TRAILING NEWLINE — a UI paste is not a byte-exact operation.

## ORDER — one commit, three files, main
1 Fetch the canonical bytes of these three at e58aad1d:
   specs/architect_specs/ASSESSMENT_INDEX.md   (46,053 B, sha a3a803b5...)
   review/gate-000/artefact_lock.json          (2,946 B, sha 3a0c161a...)
   tests/README.md                             (21,858 B, sha 08232003...)
2 For each: read the LANDED main bytes, append b"\n", compute sha256, and ASSERT
   it equals the canonical hash above. That is the whole proof — one byte, and the
   hash confirms nothing else differs. Do NOT retype content.
3 Push all three to main in ONE commit. The lock's ENTRIES are already correct for
   the canonical bytes — do NOT regenerate them; only the lock file's own trailing
   newline is restored.
4 Read-back at the landed head: assert main's TREE SHA == d981f306312139718a89eed
   a3bc5b4d583dbf6d09c4ea5c5c2bb854ba7189e63 (the approved tree). That single
   assertion proves the entire merge is now exactly what I approved.
5 Run the suite at the landed head. Report the true count and the CI conclusion.

Then the Close round: PROJECT_STATE, ledger, vlog, CHECKLIST, the Stonk mirror.
CAS before the push. English only. Mandatory template.
REPORT: the three appended-file hashes vs canonical, main's new tree SHA vs
d981f306, the suite count, the CI conclusion.
