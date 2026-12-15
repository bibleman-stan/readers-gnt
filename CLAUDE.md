# Greek New Testament Reader — Claude Code Instructions

**Work here. Do not hand off.** The gates live where the corpus lives: the
pre-commit validators and cascade-staleness checks run in this repo. (Until
2026-11-30 this file told sessions to hand off to a user-home orchestrator at
`C:\Users\bibleman\`; that orchestrator was retired in the 2026-06-28
repo-autonomy reorganization and no longer exists.)

## What this is

A colometric reading edition of the Greek New Testament at **gnt-reader.com**. Each line on the page is an atomic thought unit (ATU); structural English gloss + KJV verbatim aligned to Greek cola. Sibling to readers-bofm + readers-tanakh. Substrate for readers-gnt-morph (the morphological decomposition layer) and rev-reader (the Revelation background-swap layer).

- **Data sources**: SBLGNT (Greek text); SBLGNT-lowfat + MorphGNT (clause-atoms + morph); Macula Greek (clause structures) — the rich attribute layer lives at `research/macula-greek/SBLGNT/lowfat/`
- **Source files**: `data/text-files/v1.5/grk/` (Greek ATU lines) + `data/text-files/v1.5/eng-kjv/` (KJV gloss, aligned line-for-line). **GNT is at v1.5** — the SBLGNT-native mechanical fabric (`5-machinery/scripts/sblgnt_v1_fabric.py` + `sblgnt_generate.py`) + ported Layer-1 binding rules; a deploy-then-refine baseline. **v2 (LLM adjudication on residuals) and v3 (editorial) are NOT yet built.** See `data/text-files/README.md`.
- **Build**: `5-machinery/scripts/build_books.py` reads `v1.5/grk` + `v1.5/eng-kjv` → `books/*.html` (what the web app serves)
- **Live deploy**: gnt-reader.com — GitHub Actions publishes only the paths in `.github/site-files.txt` (since 2026-11-30). A file the reader needs must be on that list.
- **Sibling consumers**: `readers-gnt-morph/` (morpheme layer) and `rev-reader/` (Revelation background-swap) consume from this repo; never write to it

## Where to look

| For | Go to |
|---|---|
| **decisions waiting on Stan** | `atu-method/method-pending-decisions.md` — this repo has no queue of its own; tag the entry *gnt* |
| **decisions already made** | `atu-method/method-decision-log.md` |
| what is live, per reader | `atu-method/2-evidence/deployment-status.md` — never infer it from this file |
| the doc map | [`3-project/00-index.md`](3-project/00-index.md) |
| retractions | [`2-evidence/retraction-log.md`](2-evidence/retraction-log.md) |
| cross-corpus method (authoritative for canon) | `atu-method/00-start-here.md`, `atu-method/1-method/framework.md` |
| per-repo GNT canon | `private/01-method/` — gitignored; `private/` is a junction into `Dropbox\gnt-reader-private` (recreate it on a new machine: `4-process/03-architecture.md`) |
| the code | `5-machinery/` (`scripts/`, `validators/`) |

**Before acting on anything decided in another repo, read that repo's session
transcript** (`JSONL: <workspace>`).

## A gate that was blind

**The pre-commit gate matched nothing from 2026-05-24 to 2026-11-30.** Its corpus
triggers pointed at data/text-files/v4/ (no longer exists), which was relabelled to `data/text-files/v1.5/` in
`b3e2547c`; 11 corpus commits went through ungated. Repointed under atu-method
m17 (`3d73a245`). The next corpus commit is the first in six months to run the
validators — if it blocks, the baseline question comes first; **never
`--update-baseline`**, and no `--no-verify` without Stan saying so.

## History

The full prior operational discipline (208-line CLAUDE.md, before the 2026-05-19
vault unification) is archived at
[`_archive/2026-05-19-pre-unification/CLAUDE.md`](_archive/2026-05-19-pre-unification/CLAUDE.md),
with the old directives queue and its supersession note beside it. This file was a
hand-off stub from 2026-05-19 until 2026-11-30; it was rewritten on
`readers-bofm`'s pattern under atu-method decision m17.

`Audit-skippable per §7.3 (§7.4 — documentation only; no canon, no rule, no data)`
