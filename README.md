# GNT Reader — Colometric Reading Edition of the Greek New Testament

[![Text: CC-BY-4.0](https://img.shields.io/badge/SBLGNT-CC--BY--4.0-green.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![Live](https://img.shields.io/badge/Live-gnt--reader.com-blue.svg)](https://gnt-reader.com)

A complete colometric reading edition of the SBL Greek New Testament. All 27 books (260 chapters) are formatted into **atomic thought units (ATUs)** — each line carries one ATU, a unit of thought defined by what a reader can process as a single complete thought. The formatting recovers compositional architecture that prose paragraphs hide.

**Live at [gnt-reader.com](https://gnt-reader.com)**

## The Gap This Fills

Colometric analysis of the Greek New Testament has a growing scholarly literature (Marschall 2024; Lee & Scott 2009; Nasselqvist 2015), yet no complete reading edition has been produced with consistent, stated criteria applied uniformly across the entire text. This project provides that edition.

## Edition and rebuild

The pages in [books](books/) preserve the existing edition. See the
[publication list](.github/site-files.txt) for the files the site serves.

Under [m222](https://github.com/bibleman-stan/atu-method/blob/main/method-decision-log.md),
the five readers share a computational pipeline and documentation. Each
automated view follows its named method on a specific edition of the text.
Stan's hand-curated edition is separate. No old line decision automatically
changes either one. Keep the deployed pages intact until a replacement is
verified and approved. Earlier implementation details are available at
Git tag `before-clean-slate-2026-12-19`.

## Source of the existing divisions

The existing edition used **Macula Greek syntax trees** (Clear Bible, CC-BY-4.0) as the constituent-tree primitive and **MorphGNT** morphological tagging for pattern classification, with a UD-query validator suite implementing each canon rule and a pre-commit baseline check.

## Structural English Gloss

A toggleable English layer provides a structural gloss aligned by construction to the Greek ATUs. This is not a published translation — each English line was written to track its corresponding Greek colon, making the compositional structure visible without requiring Greek fluency.

## Features

- Dark-theme web reader with ATU-formatted display
- Structural English gloss (toggle between Greek / English / Both)
- Diacritic-free Greek search with lemma expansion
- Boolean search operators (AND, OR, NOT, NEAR, `"phrases"`)
- Scholarly corpus filters (Synoptics, Pauline, Johannine, General Epistles, etc.)
- Verse-level navigation and verse number toggle
- Codex Bezae colometric comparison tool

## What the Method Reveals

Colometric formatting exposes compositional structure that standard formatting obscures:

- Parallel cola, tricolon sequences, and chiastic structures become physically visible
- Authorial rhetoric (Paul's argumentation architecture, Mark's oral patterning, Luke's periodic restructuring) is laid bare in colon structure
- Synoptic comparison at the thought-unit level — how redactors transformed compositional units, not just vocabulary
- Colon-length distributions and break-point classifications become quantifiable stylometric data

## Data Sources

| Source | License | URL |
|--------|---------|-----|
| SBLGNT | CC-BY-4.0 | [github.com/morphgnt/sblgnt](https://github.com/morphgnt/sblgnt) |
| Macula Greek | CC-BY-4.0 | [github.com/Clear-Bible/macula-greek](https://github.com/Clear-Bible/macula-greek) |
| MorphGNT | CC-BY-SA | [github.com/morphgnt/sblgnt](https://github.com/morphgnt/sblgnt) |

## How to Cite

If you use this edition or build on it, please credit both the edition and the underlying methodology:

```
Stan the Bible Man. GNT Reader: A Colometric Reading Edition of the
Greek New Testament. 2026.
https://github.com/bibleman-stan/readers-gnt
https://gnt-reader.com

Stan the Bible Man. ATU Method: Computational Colometry for Canonical
Texts. 2026. https://github.com/bibleman-stan/atu-method
```

For machine-readable citation, see [CITATION.cff](CITATION.cff) (auto-rendered by GitHub's "Cite this repository" widget).

The methodology and Python apparatus that produced this edition live in [atu-method](https://github.com/bibleman-stan/atu-method) — the shared mechanical-layer repository consumed by this and sibling reader editions.

## License

- **SBLGNT text:** CC-BY-4.0 (Society of Biblical Literature and Logos Bible Software)
- **Macula Greek data:** CC-BY-4.0 (Clear Bible, Inc.)
- **Scripts and web app:** MIT License

## Contributing

When reporting a problem, identify the edition, reference and view. Check
the supplied text and divisions before proposing a display change.
