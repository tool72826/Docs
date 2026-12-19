ARCHITECT: branch ci.yml VERIFIED present (572 B on gate/001-skeleton). My green-CI
merge condition is SATISFIED. But the merge is BLOCKED by a verified regression:

PROJECT_MEMORY.md on main = 10,280 B / blob a1861069 (RULING-22, s30, 22 entries,
51/51, Gate 000 CLOSED). On the branch = 8,757 B / blob dee4abf0 (GATE-001, s18,
20 entries, 50/50, Gate 000 OPEN). Merging PR #1 would overwrite the current memory
with a two-day-old copy. GitHub's "Ready to merge" checks mergeability and CI, not
content recency.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/GATE-001-branchsync.md + ONE index line.

## ORDER — one push, on the BRANCH
Sync Stonk gate/001-skeleton PROJECT_MEMORY.md to main's CURRENT bytes, read
programmatically at the explicit main SHA. Byte-copy, no retyping. Verify by blob
ID equality: the branch blob must equal main's a1861069... CAS before push.
Nothing else on the branch changes — no src/, no configs, no tests, no ci.yml.
Then report the branch head and the blob equality. I approve the merge after that.

Do NOT merge. Do NOT push Stonk main. The USER is replacing Docs audit.yml with the
tarball form and removing continue-on-error (Item 5) — no workflow pushes by you.
English only. Mandatory template.
