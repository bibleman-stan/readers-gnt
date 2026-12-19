# Greek New Testament reader: Claude Code instructions

gnt-reader.com shows the SBL Greek New Testament divided into lines, with the King James English beside it.

## What governs the work

- **One plan covers all five readers** (Stan, 2026-12-19, m222): `atu-nlp-wiki/admin/rebuild-plan.md`. What still holds
  from earlier rulings is in `atu-nlp-wiki/admin/rulings-in-force.md`.
- **The pages now online stay as they are** until a replacement is checked and Stan approves it.
- **The old line rules, overrides, holds and adjudications govern nothing in the rebuild.** The old programs stay only
  where the online edition needs them.
- The rebuild has two products: automated layers, each a named, published method run by a program on one fixed text, and
  Stan's edition, made by hand. No program fills in, corrects or scores Stan's edition.
- **Everything that stays has to be justified,** and a change carries its documentation with it.

## Who does what

| Who | Does |
|---|---|
| **This repo** | the website: pages, display, what gets published |
| **CodPipe** (Codex, `atu-pipeline`) | the computing: checking editions, word numbers, parses, Text-Fabric, layers |
| **ClWiki** (`atu-nlp-wiki`) | research, how results are evaluated, the plan |
| **ClAM** (`atu-method`) | advice on method and source; decisions, open and made |
| **CodAM** (Codex) | leads the clean-up, challenges designs |

A display fault is fixed here. A fault in the data goes to CodPipe. Never change the words
or a supplied division to repair the display.

Still open for this reader: which edition of the Greek the rebuild uses.

## The edition now online

| What | Where |
|---|---|
| Greek lines; King James lines matched to them | `data/text-files/v1.5/grk/`, `data/text-files/v1.5/eng-kjv/` |
| page builder | `5-machinery/scripts/build_books.py`, which writes `books/` |
| what gets published | `.github/site-files.txt`; a file the site needs must be on it |
| map of the documents | `3-project/00-index.md` |

The English lines are made with `atu-method/atu_method/kjv_alignment/`, and the Modern words with
`atu-method/atu_method/swaps/`. Check that both are there before a rebuild. The builder carries on without the Modern
words if it cannot find them, so a build that finishes is not proof that everything is on the page.

`readers-gnt-morph` and `rev-reader` read from this repo and never write to it.

## Rules

- **This repository is public.** Commit only what may be given out. Restricted sources stay in `private/`, which is not committed. Keep every license, credit and source declaration.
- Before a push, look at every commit it would send and what it changes on the site. After it, compare the live page with what you meant to publish.
- Remove an old program only after checking what calls it. Never delete untracked or private files in a clean-up.
- The commit hooks check that Greek and English line counts match, that no English line is missing, that the validators find nothing new, and that the built page is in the commit. They do not read the page: do that yourself. If one blocks, find the cause. Never run `--update-baseline` without Stan saying so.
- For Greek grammar, look in the MACULA annotation first. Use a pattern in the spelling only where MACULA has nothing.
- Never `--no-verify` without Stan saying so.
- The words on the site are for readers: no internal terms such as "gold", "v1.5" or "substrate".
- Before acting on a decision made in another repo, read it there. Open decisions: `atu-method/method-pending-decisions.md`; made: `atu-method/method-decision-log.md`.
