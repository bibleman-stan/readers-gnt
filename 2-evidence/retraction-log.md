# GNT Reader — Retraction-Precedent Log

Per [`atu-method/4-process/retraction-log-protocol.md`](../atu-method/4-process/retraction-log-protocol.md).
Append-only; chronological. When 3 retractions share the same factor AND
sub-pattern, the sub-pattern is promoted to
[`atu-method/memories/feedback_three_anti_default_factors.md`](../atu-method/memories/feedback_three_anti_default_factors.md)
and [`atu-method/memories/feedback_rule_proposal_gates.md`](../atu-method/memories/feedback_rule_proposal_gates.md).

Inaugural entries seeded 2026-05-16 from the readiness-arc retrospective.
Seeding pass is audit-skippable per change-protocol §7.4 (codifies
already-completed retractions; no new claims asserted).

---

## 2026-11-30 — DISCIPLINE PROMOTED — rhetorical-figure smuggling

**Rule:** *no rhetorical or prosodic cue may LICENSE a break; such cues may only ACTIVATE a break that grammar already licenses* (atu-method decision **m27**, ratified by Stan in the form his decision **m14 (b)** implies). This log contributed the third strike — 2026-04-25, the three §3.7 Bonded-Beats subsections; the other two are in `readers-bofm`'s log (breath-tests 2026-04-19, stab-commata 2026-04-23), where the full promotion block is. The discipline itself lives in atu-method `memories/feedback_three_anti_default_factors.md` (Factor A) and `memories/feedback_rule_proposal_gates.md` (Gate A).

Note for this log: the 2026-04-20 "Breath as a 4th criterion" retraction below is logged under a *different* sub-pattern (surface-evidence-overweight) — its finding, *"zero cases where breath was the SOLE deciding factor"*, is consistent with the promoted rule: breath never licenses alone.

---

## Retractions

### 2026-04-20 — Breath as a 4th criterion
- **Factor:** A
- **Sub-pattern:** surface-evidence-overweight (treating a salient diagnostic as evidentially load-bearing without a corpus-wide uniqueness test)
- **What was retracted:** "Breath" as a 4th decision criterion alongside generative / subtractive / image forces.
- **What surfaced it:** 260-chapter empirical sweep — zero cases where breath was the SOLE deciding factor. Cognitive-chunking work absorbed into J5 substantive-adjunct.
- **Reference:** §4 Breath Test removed in `8fcdb8c5`; residue purges in `5ccda45e`, `fa3825aa`.

### 2026-04-25 — Three §3.7 subsections (Bonded Beats family)
- **Factor:** A
- **Sub-pattern:** rhetorical-figure smuggling (treating a rhetorical pattern — "bonded beats" — as a colometric rule)
- **What was retracted:** Three §3.7 sub-rules: Need/Response, Imperative + Divine-Consequence, Cause-Consequence Bonded Beats.
- **What surfaced it:** 3-Opus parallel adversarial audit. Verdicts: OVERFIT / FEEL-TEST / CORPUS-INCONSISTENT. Cases were already covered by M1 + J1 + R8 default + R28 uniformly applied.
- **Reference:** `6b741fe5`; audit reports at `private/03-sessions/2026-04-24-bofm-discipline-imports/`.

### 2026-05-14 — Bidirectional ATU test precedence-override
- **Factor:** B
- **Sub-pattern:** new-rule reflex over uniform-application (proposed a new precedence mechanism — R19/J5 yielding to the bidirectional test — when R19 + J5 uniformly applied already covered the cases)
- **What was retracted:** The precedence-override reading of canon §1 bidirectional-test ("R19 yields when anaphoric"). Re-scoped to "informational diagnostic markers, NOT mechanical merge-override."
- **What surfaced it:** Three parallel adversarial audits (Opus) on a proposed corpus sweep of 5 anaphoric-gen-abs cases. Verdicts: 2 REJECT + 1 NEEDS-MOD. R19 + J5 uniformly applied found to cover the cases via J5 substantive-adjunct independent of the bidirectional test. Final Cat B editorial decision (`e75c9cd6`): KEEP ALL 10 SPLIT.
- **Reference:** `a33feca6` (codifying commit, self-declared audit-skippable) → `a1d8807e` (corrective revision) → `4e1cb89e` (detector + fixture) → `e75c9cd6` (final disposition).

### 2026-05-14 — Acts 1:9 worked-example factual error in canon §1
- **Factor:** A
- **Sub-pattern:** factual-claim-without-corpus-verification (asserted the canon "already MERGES this" without checking v4/grk state, which actually split the verse 4 ways per R19 + J5)
- **What was retracted:** The worked-example prose claim "canon already MERGES this with the apodosis" at Acts 1:9.
- **What surfaced it:** Adversarial audit (R19 precedence + Macula angle) caught the internal contradiction within a single sentence of canon §1 prose. Same audit pass as the precedence-override retraction (related but logically distinct).
- **Reference:** `a33feca6` → `a1d8807e`.

### 2026-05-14 — ἰδού three-type distinction
- **Factor:** A
- **Sub-pattern:** cross-corpus-import-without-corpus-test (imported a sibling-project three-type classification — deictic / mirative / logical-connective — without first testing whether the typology predicts colometric behavior in the target corpus)
- **What was retracted:** The ἰδού three-type distinction as an active colometric question (was parked in §9 "Unsettled"). Retained as a discourse-semantic fact in exegetical commentary, but NOT a colometric rule.
- **What surfaced it:** Targeted corpus test on the canon-named passages (Matt 1-2, Luke 1-2, Rev 1-3 — 24 instances). All three types present, but treatment was 100% uniform regardless of type (always leads its content, never line-final). Also: detecting the types requires authorial-intent interpretation, violating §1 Imposing-vs-Revealing.
- **Reference:** `41acb54e` (retired from §9 "Unsettled" to §9 "Retired criteria / formulations").

### 2026-05-17 — Cognitive-unity gate retracted
- **Factor:** structural
- **Sub-pattern:** rule that was patching architecture-method mismatch rather than closing a real cognitive gap
- **What was retracted:** the "cognitive-unity gate" extension to the bidirectional test for parallel poetic cola
- **What surfaced it:** empirical experiment 2026-05-17 (pure LLM with vs without cognitive-unity gate on Ps 1 → identical output; gate was empirically inert)
- **Reference:** atu-method commit `d2972dc` (toolset-architecture.md retraction)

### 2026-05-17 — "Sonnet for prose, Opus for poetry" mixed-tier framing retracted
- **Factor:** C
- **Sub-pattern:** cost-optimization-overweighted-vs-quality-evidence (failure to fully test premium tier before recommending tier mix)
- **What was retracted:** the mixed-tier production recommendation (Sonnet 3-pass for prose, Opus 3-pass for poetry)
- **What surfaced it:** full cross-tier × cross-genre matrix 2026-05-17 (Opus 3-pass: 94% prose / 100% poetic unanimous accuracy; Sonnet: 60–81%)
- **Reference:** atu-method commit `75a4de5` (production tier specification: Opus 3-pass universal)

### 2026-05-17 — v0.2 prompt direction retracted
- **Factor:** B
- **Sub-pattern:** "more elaboration assumed = more quality" (new-rule-reflex variant)
- **What was retracted:** the assumption that adding few-shot examples + failure-mode warnings to the minimal-rubric prompt would improve quality
- **What surfaced it:** A/B test 2026-05-17 (Sonnet v0.1 81% → Sonnet v0.2 70% baseline match; over-correction on Failure Mode A warnings)
- **Reference:** empirical study results (no commit; observation captured in `feedback_production_tier_empirical.md`)

### 2026-05-17 — Four-leg architecture / J1-J5 / M1-M4 framework superseded
- **Factor:** structural
- **Sub-pattern:** whole-framework supersession
- **What was retracted:** the four-leg toolset partitioning; J1-J5 structural justifications; M1-M4 merge-overrides; N=2/N=3+ adjudication; "three forces" (generative/subtractive/diagnostic); Layer 1/Layer 3 stack framing
- **What surfaced it:** methodology realignment 2026-05-17 — the cognitive-first three-stage pipeline (LLM identification → constraint catalog audit → editorial review) supersedes the prior framework
- **Reference:** atu-method docs ground-up rewrite at `f6e834a` and `82e20b8`; readers-gnt CLAUDE.md trim `aa4b082c`

### 2026-05-17 — Validator-stack-as-producer architecture retracted
- **Factor:** structural
- **Sub-pattern:** "rules that GENERATE rendering vs rules that AUDIT proposed rendering" — producer-style framing dressed as constraints
- **What was retracted:** the validator-stack-as-producer architecture (validators GENERATE ATU rendering decisions)
- **What surfaced it:** architecture-method alignment audit — producer validators don't match the method's claim that "rules constrain, not create"
- **Reference:** directive `2026-05-17-1500-ground-up-rebuild-architecture.md`; atu-method memories cascade `c9ab999`

---

## Sub-pattern threshold tracking

Factor A entries with related sub-patterns:
- *surface-evidence-overweight*: 1 (2026-04-20 Breath)
- *rhetorical-figure smuggling*: 1 (2026-04-25 Bonded Beats)
- *factual-claim-without-corpus-verification*: 1 (2026-05-14 Acts 1:9)
- *cross-corpus-import-without-corpus-test*: 1 (2026-05-14 ἰδού three-type)

Factor B entries:
- *new-rule reflex over uniform-application*: 1 (2026-05-14 bidirectional precedence)

No sub-pattern has hit the 3-strike threshold yet. Sub-pattern names above are
inaugural candidates; cross-corpus alignment via the sibling logs may narrow
or rename them before promotion.
