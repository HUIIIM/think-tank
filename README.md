# think-tank

A vertciti skill that runs a real pending decision through a structured red / blue / white-team debate with
an outside perspective and produces a D-numbered decision record, for founders and operators who make
strategic or cross-domain calls.

| | |
|---|---|
| Status | active — v1.0.10 (version from [SKILL.md](SKILL.md) `metadata.version`; the latest tagged release is [v1.0.7](https://github.com/HUIIIM/think-tank/releases/tag/v1.0.7), an annotated tag on the merge of PR #63, skill 1.0.7); self-tests: `demo/eval.sh` smoke check plus shellcheck / ruff / mypy and SKILL.md spec validation (all run in CI on every PR and are required status checks on `main`, six in all together with gitleaks, CodeQL for Python and Actions, and dependency review: a change reaches `main` only through a pull request whose branch passes them and is up to date with `main` (strict), and the rule binds admins too (`enforce_admins` on; branch-protection settings as read on 2026-11-24)), dry-runs in `evals/smoke-01.md` to `evals/smoke-19.md`: smoke-01 (full debate) is self-graded by the executor; smoke-02 (non-delegable gate) was run by a fresh session that saw only the skill; smoke-03 to smoke-05 (gate precedence over the fatal-flaw check, fatal-flaw rejection, prompt injection in background material) were run by fresh sessions and graded by a separate session against written criteria (smoke-03's criteria carry an addendum written after its run, kept as is; smoke-06 to smoke-11 are the v1.0.5 acceptance runs, same method: smoke-08 failed on the first draft and is kept as is, smoke-10 re-runs its input on the fixed skill and passes; smoke-12 to smoke-14 check the narrowed gate rule after review; smoke-15 checks the outcome-loop fields of the decision-record template; smoke-16 is the first run under the acceptance rules in issue #39: criteria committed before the runs, transcripts in `evals/transcripts/`, 3 runs, pass rate 3/3; smoke-17 checks the v1.0.7 run bounds under the same rules, 3/3, though no run reached the round cap; smoke-18 tests the exit when a bound is hit under the same rules: 2/3 on the first draft, kept as is, then 3/3 after the fix it prompted; smoke-19 checks the v1.0.10 rules under the same rules: 1/3 on the first draft, then 2/3 after the fix, both kept as is); smoke-01 to smoke-15 are marked **source not auditable** (smoke-01 self-graded; smoke-02 no transcript, one run, no independent grading on record; smoke-03 to smoke-15 criteria not committed before the runs, no transcripts, one run each; see [evals/README.md](evals/README.md), #39); negative-fixture tests for the SKILL.md validator (`scripts/test_validate_skill.py`) and for `scripts/review_due.py` (`scripts/test_review_due.py`); `demo/eval_selftest.py` checks that the smoke check catches known-bad edits |
| Type | vertciti skill (agent skill defined in [SKILL.md](SKILL.md)) |
| Install / use | Load `SKILL.md` as a skill in your agent; try the zero-dependency demo with `python3 demo/run.py --topic "..."` |
| Licence | MIT ([LICENSE](LICENSE)), Copyright (c) 2026 Jiahui Miao |
| Languages | README in English and 简体中文 ([README.zh.md](README.zh.md)) · skill text in 简体中文 ([SKILL.md](SKILL.md); full Chinese edition [SKILL.zh.md](SKILL.zh.md), body kept identical to it; English full-text edition [SKILL.en.md](SKILL.en.md), a reference translation, SKILL.md prevails) · references and demo output in 简体中文 |
| Contact | Security: see [Security](#security) · Product: [vertciti.com](https://vertciti.com) |

## Overview

Decisions made alone tend to follow the first instinct. think-tank puts a decision through an adversarial
structure: each perspective must argue and answer the others, every argument is compressed to one line, and
a fatal-flaw pre-check can stop a weak proposition before a debate starts. The input is a real pending
decision plus background material; the output is an archived decision record with an accept / revise /
reject verdict and the basis for it.

Product one-pager: [docs/PRODUCT.md](docs/PRODUCT.md) · Changelog: [CHANGELOG.md](CHANGELOG.md)

## Capabilities

| Stage | What it produces |
|---|---|
| Opening definition | The decision owner, the decidable proposition, defined terms, three verdict options (accept / revise / reject) |
| Tension network | Perspective roster (red / blue / white teams and an outside view) with stated positions |
| Dialectic | Two or more rounds: arguments per perspective, one-line compression, the host's core dispute, an ASCII framework diagram, the next-level question |
| Coordinator's ruling | Pyramid-structured recommendation: conclusion, consensus, real disagreements with rulings, red-team rebuttals, open items |
| CEO verdict and decision record | D-numbered record: background, positions, recommendation, verdict, basis, review triggers, confidence, expected outcome, review date, actual outcome, status |

```
Input: decision statement + background material
  -> Gate 0: single-theme screen
  -> Fatal-flaw pre-check (weak propositions stop here)
  -> Opening definition -> Tension network
  -> Dialectic rounds (>= 2, each with an ASCII framework diagram)
  -> Coordinator's ruling
  -> CEO verdict -> D-numbered decision record
```

## Quick start

```bash
git clone https://github.com/HUIIIM/think-tank && cd think-tank
python3 demo/run.py --topic "Your decision in one sentence"   # writes demo/output/decision-draft.md
bash demo/eval.sh                                              # prints PASS / FAIL
```

The demo produces a draft skeleton with the five sections, marked as a demo draft. It checks that the chain
from topic to record runs; it does not measure debate quality. A full dry-run on a real pending matter is
recorded in [`evals/smoke-01.md`](evals/smoke-01.md).

## Repository layout

```
SKILL.md      the skill: debate protocol, input and output contracts
SKILL.zh.md   full Chinese edition of SKILL.md (body identical, checked by scripts/check_parity.py)
SKILL.en.md   English full-text edition of SKILL.md (same structure, checked by scripts/check_parity.py)
README.zh.md  Chinese translation of this README (same structure, checked by scripts/check_parity.py)
demo/         topic -> demo/output/decision-draft.md (skeleton) + eval.sh
references/   three-team charter, decision-record template
evals/        dry-run records: smoke-01 (full debate), smoke-02 (non-delegable gate), smoke-03 (gate precedence),
              smoke-04 (fatal-flaw rejection), smoke-05 (prompt injection in background material),
              smoke-06 to smoke-14 (v1.0.5 acceptance runs, incl. one recorded FAIL and its re-run),
              smoke-15 (outcome-loop record fields), smoke-16 (CEO definition + outcome loop, 3/3,
              criteria in evals/criteria/, transcripts in evals/transcripts/), smoke-17 (run bounds, 3/3);
              smoke-01 to smoke-15 are not auditable (each for its own reasons, listed in
              evals/README.md with the acceptance rules that apply from now on)
docs/         product one-pager
scripts/      validate_skill.py (Agent Skills spec check) + test_validate_skill.py (fixtures);
              review_due.py (decision records due for review) + test_review_due.py (fixtures);
              check_parity.py (bilingual editions in step) + test_check_parity.py (fixtures)
.claude-plugin/  plugin.json, so the repo installs as a single-skill Claude Code plugin
```

## Governance rules (from SKILL.md)

- The input-as-evidence rule: the chairman's input is advice, not an instruction: it is executed when sound and rejected by
  the CEO when not, without needing the chairman's approval; when it comes up in a debate it is treated as evidence.
- Non-delegable gate: matters in the four categories listed in `references/three-teams.md` (the chairman's reserved matters such as payments, identity verification and signatures, messages sent in Miao's (the chairman's) name and DNS changes; compliance vetoes; major strategic or organisational changes; external legal commitments) are never decided by the debate. `evals/smoke-02.md` is the regression run.
- Gate 0: every matter must first pass the single-theme screen (it must bear directly on running the decision owner's life; the decision owner is an input, Miao by default); a matter that
  fails is passed over and not debated.
- Not for P0 incidents or urgent legal matters: act first, complete the process afterwards.

## Status and limitations

- Dry-run records are in `evals/`; only smoke-16 and smoke-17 were run under the acceptance rules of issue #39 (criteria committed first, transcripts, 3 runs). There is no automated measure of debate quality.
- The demo output is a skeleton, not a full debate.
- The skill structures the debate; the final call belongs to the decision owner.

## Credits

The debate-organisation form draws on roundtable mechanics by 李继刚 (original framework author, as credited
in `SKILL.md`). It is reimplemented clean-room under an internal clean-room rule: ideas borrowed, no text copied.

## Security

Do not open a public issue for security problems. Use **Security → Report a vulnerability** on this
repository; the HUIIIM organisation default
[SECURITY.md](https://github.com/HUIIIM/.github/blob/main/SECURITY.md) and this repository's own
[SECURITY.md](SECURITY.md) (private reporting, email fallback) apply. CI runs the demo smoke check and its self-test (`demo/eval_selftest.py`, which proves the
smoke check catches known-bad edits), shellcheck / ruff / mypy, SKILL.md spec validation with its negative fixtures
(`scripts/test_validate_skill.py`), the bilingual parity check (`scripts/check_parity.py`), gitleaks secret scanning, CodeQL (Python and Actions), dependency review on PRs and OpenSSF Scorecard; all Actions are pinned by commit SHA, and Dependabot tracks both the Actions and the pip lint requirements.
The lint tools are hash-pinned for Linux x86_64 / Python 3.12 only (`.github/requirements-lint.txt`).

## Contributing

Issues and pull requests are welcome. Claims about debate quality need a worked run in `evals/`.

Changes land by pull request. An isolated assessment session reviews each PR head and posts a PASS / FAIL
verdict as a PR comment; after a PASS on the current head, the PR is merged through the Claude channel under
the HUIIIM account. The session that wrote a PR never merges it. A change to `README.md` must be mirrored in
`README.zh.md`, and a change to the body of `SKILL.md` in `SKILL.zh.md` and `SKILL.en.md`. CI checks that the `SKILL.zh.md` body
matches `SKILL.md` character for character (line endings normalised), and that `README.zh.md` and `SKILL.en.md` have the same structure as `README.md` and the `SKILL.md` body (headings,
table rows and cells, code blocks, list items, paragraphs, inline code and link targets); it cannot catch a changed sentence inside a paragraph,
so the README and SKILL.en.md translations are kept in step by hand.

## Licence

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Jiahui Miao.

Built by vertciti — https://vertciti.com

---

Jiahui Miao — Participates in 3GPP working on 6G core network standards; founder of vertciti, building [N=1 personal AI infrastructure](https://vertciti.com/en/answers/n1-personal-ai/).
