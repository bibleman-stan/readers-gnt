# Handoff Index — GNT Reader

These documents capture project state so that any session (human or AI) can spin up with full context. Read them in order.

| File | Covers |
|------|--------|
| `00-index.md` | This index and update protocol |
| `01-overview.md` | Project vision, origin story, scholarly landscape, research advantages |
| `../4-process/03-architecture.md` | Repo structure, build pipeline, scripts, web app, deployment |
| `02-text-editorial.md` | How text gets from raw SBLGNT to finished reading edition (headed "04 — Editorial Workflow") |
| `../private/01-method/colometry-canon.md` | Greek colometric methodology, R-rules, structural justifications (authoritative) |
| `../../atu-method/00-start-here.md` | Universal-layer framework — `atu-method/1-method/framework.md`, `atu-method/1-method/glossary.md`, `atu-method/3-implementation/architecture.md`, `atu-method/3-implementation/apparatus.md` (change-protocol is now framework §7); consumed by this repo. *Repointed 2026-11-30 from the retired atu-method docs/ folder.* |

---

### Update Protocol

When updating handoff docs, append a dated block at the bottom of the relevant file:

```markdown
---
### Update — 2026-MM-DD
- What changed
- What was decided
- New state
```

Never overwrite history — always append.

---

### Update — 2026-04-10 (session 4)

Files updated this session:
- `01-project-overview.md` — YLT replaced by WEB; domain purchased and configured; colometric methodology reset documented
- `02-colometry-method.md` — Five new editorial principles from Mark 4 v4 gold standard (updated separately during session)
- `03-architecture.md` — New scripts (web_align.py, diagnostic_scanner.py, experimental alignment scripts), new directories (v4/grk, v4/eng-kjv), updated build pipeline, domain/CNAME deployment
- `04-editorial-workflow.md` — v4 editorial tier established with Mark 4 as first gold standard chapter; pipeline diagram updated; colometric methodology reset and its implications for v3 output

---

### Update — 2026-04-11 (post v4 editorial review)

Files updated this session:
- `01-project-overview.md` — English layer replaced by structural glosses; universal vocative rule; cross-pollination from BOM Reader; methodology maturation with ~15 sub-principles
- `03-architecture.md` — Updated pipeline priority chain (v4/grk > v3-colometric for Greek, v4/eng-kjv structural glosses for English); gnt-reader.com live with HTTPS
- `04-editorial-workflow.md` — System-wide v4 editorial review: 120 chapters complete, ~52 still need second pass; common fix patterns documented; gold standards expanded to Mark 4 + Acts 1
