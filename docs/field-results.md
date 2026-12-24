# Field results

Numbers come from `delegate cost --session` on each session's transcript and include the calls that wrote the report. Cost units weigh input 1, cache read 0.1, 1h cache write 2, output 5. Compare sessions per call, because the work differs. `mode` is the session's drawn mode in the control-session experiment (hook registered 2026-10-13 10:29); — means the session started before it, and none that no draw was logged; excluded means sessions in this repo (claude-orchestrator), which the session-mode hook leaves out of the draw; they run with orchestrator rules. Field reports are kept locally in `feedback/` (gitignored since 0.1.0) and written with `delegate report` / `/field-report`; new sections are added here when reports are folded in. Sessions that started inside the preregistration's confirmatory window (first start after 2026-10-31 00:29:58 UTC) joined the table on 2026-11-22, after the freeze; the table compares no arms. Calls and cost units count the main thread only: `cost --session` prints subagent transcripts on a separate line, and two sessions here ran any (ea48f2bb: 1 transcript, 1.25M units; 2585024c: 3, 5.59M).

| date | session | mode | calls | context at end | cost units | units per call | idle rebuild share |
|---|---|---|---:|---:|---:|---:|---:|
| 2026-10-09 | 762dc86f (marathon) | — | 389 | 779k | 26.22M | 67.4k | 19.7% |
| 2026-10-10 | 55a11d16 | — | 88 | 158k | 1.91M | 21.7k | 26.1% |
| 2026-10-10 | 9a59a1f6 | — | 104 | 334k | 3.80M | 36.5k | 7.4% |
| 2026-10-10 | fc63a0c8 | — | 67 | 162k | 1.24M | 18.5k | 0 |
| 2026-10-10 | e06990b8 | — | 103 | 251k | 2.52M | 24.4k | 0 |
| 2026-10-10 | 48800fa0 | — | 112 | 283k | 3.01M | 26.9k | 0 |
| 2026-10-10 | 96cb4576 | — | 116 | 286k | 3.36M | 28.9k | 0 |
| 2026-10-10 | 4994250f | — | 141 | 290k | 4.07M | 28.9k | 10.6% |
| 2026-10-11 | 52e13958 | — | 66 | 160k | 1.21M | 18.3k | 0 |
| 2026-10-11 | a79562ac | — | 65 | 158k | 1.15M | 17.7k | 0 |
| 2026-10-11 | 7272c8d9 | — | 71 | 183k | 1.48M | 20.9k | 0 |
| 2026-10-11 | 9b03e065 | — | 67 | 192k | 1.78M | 26.6k | 15.9% |
| 2026-10-11 | 12c68dfa | — | 129 | 223k | 3.04M | 23.5k | 12.1% |
| 2026-10-12 | 032191ec | — | 80 | 175k | 1.50M | 18.8k | 9.0% |
| 2026-10-12 | 9ce4e364 | — | 60 | 224k | 1.67M | 27.8k | 0 |
| 2026-10-13 | 6a4f5d31 | — | 79 | 193k | 1.67M | 21.1k | 0 |
| 2026-10-13 | 40ff2d3a | — | 77 | 185k | 1.60M | 20.8k | 0 |
| 2026-10-13 | 1e5ff45c | — | 56 | 172k | 1.67M | 29.9k | 17.3% |
| 2026-10-13 | ae30942b | — | 48 | 144k | 0.94M | 19.6k | 0 |
| 2026-10-13 | 7c19e13a | — | 121 | 261k | 3.30M | 27.3k | 13.7% |
| 2026-10-13 | 3240a01e | claude-only | 67 | 177k | 1.67M | 24.9k | 17.9% |
| 2026-10-13 | c3057ac0 | none | 68 | 183k | 1.47M | 21.6k | 0 |
| 2026-10-13 | f002ba21 | orchestrator | 106 | 171k | 1.75M | 16.5k | 0 |
| 2026-10-14 | 67cbd1d1 | orchestrator | 61 | 171k | 1.30M | 21.3k | 0 |
| 2026-10-14 | a14926ff | orchestrator | 48 | 163k | 1.16M | 24.2k | 0 |
| 2026-10-14 | 2991ecc1 | claude-only | 74 | 250k | 2.34M | 31.6k | 0 |
| 2026-10-14 | 8e2592ed | orchestrator | 66 | 255k | 2.04M | 30.9k | 0 |
| 2026-10-14 | b4f23cf6 | orchestrator | 88 | 151k | 1.63M | 18.6k | 14.2% |
| 2026-10-14 | 0efc0a5f | orchestrator | 101 | 243k | 2.57M | 25.5k | 0 |
| 2026-10-17 | 2ebc2f69 | claude-only | 90 | 328k | 3.34M | 37.1k | 0 |
| 2026-10-17 | b25535bb | vanilla | 78 | 241k | 2.15M | 27.6k | 0 |
| 2026-10-17 | 471f185b | vanilla | 90 | 202k | 1.82M | 20.2k | 0 |
| 2026-10-17 | 0b474ff6 | orchestrator | 79 | 170k | 1.66M | 21.0k | 9.8% |
| 2026-10-19 | c3b22c1e | orchestrator | 68 | 169k | 1.65M | 24.3k | 16.1% |
| 2026-10-19 | 4cd72052 | claude-only | 52 | 118k | 0.81M | 15.6k | 0 |
| 2026-10-20 | f4ddbc11 | orchestrator | 55 | 181k | 1.58M | 28.6k | 17.3% |
| 2026-10-20 | 63a01e88 | orchestrator | 88 | 221k | 2.07M | 23.5k | 0 |
| 2026-10-20 | f542404f | orchestrator | 51 | 155k | 1.03M | 20.1k | 0 |
| 2026-10-21 | aa93d7cd | orchestrator | 54 | 126k | 0.95M | 17.6k | 0 |
| 2026-10-21 | 2a0eae26 | orchestrator | 59 | 210k | 1.78M | 30.1k | 0 |
| 2026-10-21 | 7716b5cb | orchestrator | 55 | 127k | 0.95M | 17.3k | 0 |
| 2026-10-21 | 404ba9fe | orchestrator | 39 | 123k | 0.77M | 19.8k | 0 |
| 2026-10-21 | 46869c36 | claude-only | 48 | 154k | 1.07M | 22.3k | 0 |
| 2026-10-22 | ea48f2bb | claude-only | 86 | 163k | 1.54M | 18.0k | 0 |
| 2026-10-23 | d4b6e9de | orchestrator | 71 | 161k | 1.33M | 18.7k | 0 |
| 2026-10-23 | 48c1baa2 | orchestrator | 89 | 275k | 2.83M | 31.8k | 0 |
| 2026-10-26 | e464ce15 | claude-only | 80 | 198k | 1.82M | 22.7k | 0 |
| 2026-10-26 | dedf3bca | orchestrator | 49 | 160k | 1.06M | 21.7k | 0 |
| 2026-10-26 | f4a60ac1 | orchestrator | 51 | 148k | 1.04M | 20.3k | 0 |
| 2026-10-27 | f8cd3c54 | excluded | 47 | 124k | 0.83M | 17.6k | 0 |
| 2026-10-27 | 2c6e8689 | orchestrator | 95 | 195k | 1.97M | 20.8k | 0 |
| 2026-10-27 | 81e2256b | excluded | 61 | 157k | 1.22M | 19.9k | 0 |
| 2026-10-27 | 91b21d6f | orchestrator | 41 | 152k | 0.96M | 23.3k | 0 |
| 2026-10-27 | 4999c377 | orchestrator | 37 | 146k | 0.80M | 21.5k | 0 |
| 2026-10-27 | 502dc788 | orchestrator | 59 | 160k | 1.46M | 24.7k | 18.9% |
| 2026-10-27 | ae326c85 | orchestrator | 33 | 87k | 0.48M | 14.7k | 0 |
| 2026-10-27 | d159aab1 | orchestrator | 61 | 129k | 1.19M | 19.5k | 16.2% |
| 2026-10-27 | 2dfb991d | orchestrator | 71 | 174k | 1.49M | 21.0k | 0 |
| 2026-10-28 | c077328e | claude-only | 52 | 154k | 1.03M | 19.9k | 0 |
| 2026-10-28 | 1edad6e3 | orchestrator | 49 | 186k | 1.20M | 24.6k | 0 |
| 2026-10-28 | 52fd4251 | orchestrator | 48 | 180k | 1.19M | 24.8k | 0 |
| 2026-10-28 | 9aabc1d7 | excluded | 68 | 153k | 1.26M | 18.5k | 0 |
| 2026-10-28 | 5a76a1e0 | claude-only | 65 | 216k | 1.73M | 26.7k | 0 |
| 2026-10-28 | 5e3c936f | excluded | 63 | 152k | 1.37M | 21.8k | 17.9% |
| 2026-10-28 | a0480816 | excluded | 58 | 156k | 1.17M | 20.1k | 0 |
| 2026-10-28 | 942b7366 | excluded | 47 | 111k | 0.69M | 14.7k | 0 |
| 2026-10-30 | 5b7b3108 | orchestrator | 59 | 158k | 1.15M | 19.5k | 0 |
| 2026-10-30 | 1b3948cb | orchestrator | 25 | 111k | 0.49M | 19.7k | 0 |
| 2026-10-30 | 11468922 | orchestrator | 50 | 111k | 0.76M | 15.3k | 0 |
| 2026-10-31 | dfb8b0e1 | orchestrator | 41 | 156k | 1.20M | 29.2k | 20.6% |
| 2026-10-31 | f148e743 | orchestrator | 47 | 130k | 0.85M | 18.0k | 0 |
| 2026-10-31 | 7d2e0a08 | orchestrator | 52 | 127k | 0.90M | 17.2k | 0 |
| 2026-11-01 | 41cb808b | orchestrator | 92 | 160k | 1.58M | 17.2k | 0 |
| 2026-11-01 | 6fa4ed37 | orchestrator | 47 | 149k | 0.98M | 20.8k | 0 |
| 2026-11-01 | 46e58955 | claude-only | 42 | 178k | 1.22M | 29.0k | 0 |
| 2026-11-02 | 66a30404 | orchestrator | 68 | 162k | 1.47M | 21.6k | 11.2% |
| 2026-11-02 | c44c322b | orchestrator | 56 | 138k | 1.00M | 17.9k | 0 |
| 2026-11-02 | 0b810fdc | orchestrator | 53 | 146k | 1.04M | 19.6k | 0 |
| 2026-11-03 | 8623b792 | orchestrator | 38 | 151k | 0.87M | 23.0k | 0 |
| 2026-11-03 | b8b7f262 | orchestrator | 57 | 189k | 1.39M | 24.3k | 0 |
| 2026-11-04 | cdd75624 | claude-only | 39 | 143k | 1.03M | 26.4k | 20.9% |
| 2026-11-04 | e485aa04 | orchestrator | 62 | 156k | 1.16M | 18.8k | 0 |
| 2026-11-04 | f15622ef | orchestrator | 74 | 159k | 1.34M | 18.2k | 0 |
| 2026-11-04 | 72a7c485 | claude-only | 26 | 256k | 1.40M | 53.8k | 0 |
| 2026-11-04 | a3f58c58 | orchestrator | 19 | 168k | 0.83M | 43.5k | 0 |
| 2026-11-05 | 802739f7 | orchestrator | 40 | 267k | 1.79M | 44.8k | 0 |
| 2026-11-05 | e7397fff | orchestrator | 50 | 243k | 1.83M | 36.6k | 0 |
| 2026-11-05 | 64d45ffe | orchestrator | 23 | 98k | 0.56M | 24.3k | 13.5% |
| 2026-11-05 | e01561dd | orchestrator | 46 | 196k | 1.37M | 29.9k | 0 |
| 2026-11-06 | c7aec424 | orchestrator | 50 | 176k | 1.27M | 25.5k | 0 |
| 2026-11-06 | b7c92b79 | orchestrator | 64 | 221k | 1.85M | 29.0k | 0 |
| 2026-11-06 | 809928b4 | claude-only | 36 | 129k | 0.77M | 21.3k | 0 |
| 2026-11-06 | ab7c82cd | orchestrator | 42 | 189k | 1.31M | 31.2k | 0 |
| 2026-11-11 | 2585024c | claude-only | 40 | 147k | 0.93M | 23.2k | 0 |

94 sessions, 6,343 calls, 166.7M cost units; idle rebuilds 10.6M (6.3%). The 93 sessions after the marathon averaged 23.6k units per call; the 24 added after the freeze, 24.7k.

## 2026-10-10

[Lever 1](cost-analysis.md#1-one-work-item-per-orchestrator-session-about-60) held up. Measured with `delegate cost --session`; the work differs between sessions, so compare per call, not in total.

| session | work items | calls | context at end | cost units | units per call | Claude 7d (shared pool) |
|---|---|---:|---:|---:|---:|---|
| 762dc86f, eu-pd-composers marathon | 7 | 389 | 779k | 26.2M | 67k | 84 → 67 |
| 55a11d16, LLM style pass | 1 (from `HANDOFF.md`) | 88 | 158k | 1.9M | 22k | 60 → 58 |
| 9a59a1f6, audiospylt | 3 (assessment, plan, Phase 0) | 104 | 334k | 3.8M | 37k | 57 → 54 |
| fc63a0c8, eu-pd-composers v3.5.0 | 1 (from `HANDOFF.md`) | 67 | 162k | 1.2M | 19k | 58 → 54 |
| e06990b8, cache fix, cleanup, IMSLP rights | 4 | 103 | 251k | 2.5M | 24k | 54 → 51 |
| 48800fa0, rights evidence r016, gold set, merge | 3 | 112 | 283k | 3.0M | 27k | 51 → 48 |
| 96cb4576, gold-set form, annotation support, plan | 10 | 116 | 286k | 3.4M | 29k | 48 → 45 |
| 4994250f, identity guard, r017 | 1 large + 2 short | 141 | 290k | 4.1M | 29k | 45 → 41 |

One-item sessions cost 19–22k units per call, 68–72% below the marathon; the model predicted about 60%. The three-item audiospylt session sits in between at 37k: its last ~20 calls each re-read ~300k. Its report notes that a handoff after the plan would have kept Phase 0 near 40k context.

New findings from 55a11d16:
- **Idle cache rebuilds.** Two wake-ups after 4.4h and 6.1h waits each re-wrote the whole context, about 120k tokens at 2×. Together they were 26% of the session's cost. SKILL.md now says to hand off before a multi-hour wait.
- **Cursor pools resolved.** openusage `plan_auto_percent_used` = (Auto + Grok + Composer spend) / $450, exact at two snapshots. So "Cursor Models" shares the Auto pool, and `cursor-grok` now routes on `cursor-auto` with real quota. Named Claude/GPT models bill `plan_api` ($22.50).
- **Bulk labelling** (6.5k rows, outside `delegate`): grok-4.7-low used about 2.7 points of Cursor Auto; gpt-6.1-sol@low used about 15 points of Codex 7d. Both had zero failures.
- **Lessons now in SKILL.md:** read-only is not blind (isolate the answer key), per-chunk quota gates, PID files for detached drivers.
- **Thinking share was unchanged** at about 60% of output under xhigh, which is consistent with the effort analysis in [lever 4](cost-analysis.md#4-keep-heavy-reading-and-scripting-out-of-the-main-context-about-4-measured-more-possible).

New findings from 9a59a1f6 and fc63a0c8, and what changed:
- **CRLF patches never applied: our bug, now fixed.** `make_patch` read `git diff` with `text=True`, and universal newlines turned every `\r\n` into `\n`. Patches and review diffs are now handled as bytes; a lifecycle test covers a CRLF base. The proposed file-copy fallback and launch warning are not needed.
- **`runs.jsonl` saw 1 of 5 runs.** Read-only, hand-merged and discarded runs are now logged once at `cleanup`, with their reviews.
- **Codex usage of resumed rounds was cumulative.** `turn.completed.usage` is the thread total. A round now records its own delta as `usage` and the raw total as `usage_thread`, and the exit packet shows the delta.
- **Reviews approved wrong briefs twice** (a physically wrong Σamp² criterion; a `dump_date` convention break). The review prompt now asks the reviewer to challenge the brief's criteria against the domain and repo conventions. The implement template names convention-stamped columns, and SKILL.md tells the orchestrator to check domain criteria before launch.
- **SKILL.md and templates:** hand off after an assessment or plan; measured numbers per option in decision questions; one bundled approval for outward git steps in auto mode; Jupyter needs `ipython` or `--verify` under Codex; clean up only paths the session created; zsh word splitting; research scratch under `.delegate/`.

## 2026-10-10 (evening)

All four started from a handoff, and all four then sprawled. The user added items mid-session ("ok go on", "sure go on"), and the orchestrator started them in place.

| session | prompts that started a new item, at context |
|---|---|
| e06990b8 | 87k, 180k |
| 48800fa0 | 205k, 256k |
| 96cb4576 | 145k, 201k, then 7 support questions from 215k |
| 4994250f | 219k (mid-item), 275k |

- **The guard fired too late, but it works.** At 250k it fired only in three sessions, and each time after the boundaries had passed. Each time it fired, the session wrote a handoff. Clearing at every prompt above 120k (simulated on the transcripts, re-reads only, an upper bound) would have saved 20%, 18%, 33% and 21%. The hook now fires from 120k, then every 60k. Its text asks Claude to decide whether the prompt starts a new item, and if so to hand off and offer `/clear` before starting, even after "go on". Tested in `tests/test_context_guard.py`.
- **SKILL.md never reached these sessions.** None of the four invoked `delegate`, so its session and approval guidance went unread, and the zsh slip recurred. Two fixes:
  - `rules/orchestrator.md`, imported into the user-level `CLAUDE.md` by `./install.sh --rules`, carries the rules that apply everywhere;
  - the skill description now asks for unprompted use on mechanical work with a clear spec.
- **No delegation at all.** Claude 7d fell from 54% to 41% over the four sessions while Cursor Auto stayed at 71% (2.9× pace). Doc refreshes across five files, tests from a written spec and a near-copy fetcher were all delegable.
- **Smaller items:**
  - `status` flags an applied run whose worktree is over a day old;
  - `apply` ends by suggesting `cleanup`;
  - SKILL.md says a merge listed in a handoff is not approval, to start long network jobs first, to falsify a hypothesis with one cheap sample, and to check every changed headline value against a source.
- **Not in this repo's scope:**
  - Artifact lessons: take a headless-Firefox screenshot before the first publish, and read the `.d.ts` before writing capability code.
  - The project-side cache-lag bug in eu-pd-composers.

## 2026-10-11

All three started after `/clear` from a `HANDOFF.md` and ended at the next decision point. Numbers from `delegate cost --session`, which includes the calls that wrote each report, so they run a few calls above the reports' own figures.

| session | work | delegates | calls | context at end | cost units | units per call | Claude 7d |
|---|---|---|---:|---:|---:|---:|---|
| 52e13958, eu-pd open-licence scanner + live scans | 1 item | Cursor round 3, Codex reviews 2–3 | 66 | 160k | 1.21M | 18.3k | → 32 |
| a79562ac, eu-pd open-licence axis for r020 | 1 item (merge, pilot, feature) | Cursor 2 rounds, 1 Codex review | 65 | 158k | 1.15M | 17.7k | 32 → 29 |
| 7272c8d9, Webern Op. 27 MEI 5.1 + docs | 3 small items | none | 71 | 183k | 1.48M | 20.9k | → 26 |

- **[Lever 1](cost-analysis.md#1-one-work-item-per-orchestrator-session-about-60) held.** 17.7–20.9k units per call is the lowest yet: the one-item sessions of 2026-10-10 ran 19–22k, the sprawling evening ones 24–29k. The rules file reached these sessions; two reports cite it.
- **The 120k guard fired mid-item once** (a79562ac, ~121k). The prompt continued the item, so the session carried on and handed off at 144k. That is the intended reading of the guard text.
- **Webern ran three items to 183k.** The docs item started at ~70k, under the threshold, and read and wrote about 55 KB. The rules now say to hand off below 120k when the next item is large.
- **Delegation improved, but Claude 7d still fell about 3 points a session** (32 → 26 over the three). Cursor Auto built a 15-file feature in 2 rounds with 0 review findings and no visible pool change (70 → 70; 68 at the end of the batch).
- **What worked, now in SKILL.md and the templates:**
  - one batched question for all of a handoff's open decisions;
  - a stop rule agreed before a pilot (0 of 49 ended a 4.9M-token search);
  - expected dry-run numbers computed by the orchestrator on a separate path; Cursor matched them exactly;
  - reading the core while the cross-review runs;
  - fixing the last review's 1–10 line findings inline instead of a fourth round.
- **Friction, and what changed:**
  - Two prescribed fixes handled the reported example and failed the adjacent case. Briefs that prescribe a mechanism now state the invariant and one adversarial case; the review template checks invariants against adjacent cases.
  - Injected-response tests never touched the real `requests` adapter, where a header-case bug sat. The implement template asks network code for one fake-session test of the adapter.
  - A hand-written wait loop exited at `verifying`. New `delegate wait RUN`, run in the background, blocks until the round and its reviews have finished, including verify.
  - `cost --since` took a UTC date, so a run applied at 01:09 local time fell on the previous day. It now takes a local date.
  - Rules: a local commit is not approved either; name the check that passed rather than "validates"; carry qualifying notes into every doc; use fictional IDs in doc examples; zsh `=word`, unmatched globs, `cd` in a call, and killing chained commands.
  - This session itself: "continue from the handoff" found no `HANDOFF.md` here, because the previous session had pointed at the optimisation plan (now this file and `cost-analysis.md`) instead. Six calls went into reading transcripts. The rules now say to always write the file.
- **Not in this repo's scope:** lxml cannot compile MEI's XPath 2 Schematron (CAMAT uses `saxonche`); the eu-pd scanner's test fake answers unmapped robots URLs with 404.

## 2026-10-11/12

All three started after `/clear` from a `HANDOFF.md`. Numbers from `delegate cost --session`, including the calls that wrote each report.

| session | work | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---|---:|---:|---:|---:|---|---|
| 9b03e065, Webern MEI edition headers | 1 item, short Q&A | none | 67 | 192k | 1.78M | 26.6k | 91 min, 141k written: 15.9% | 26 → 24 |
| 12c68dfa, Webern breaks, then proofreading Q&A | 1 item, ~6 questions | none | 129 | 223k | 3.04M | 23.5k | 464 min, 184k: 12.1% | 24 → 20 |
| 032191ec, table grid, site audit, eu-pd note | 3 items | Codex ×3, Cursor ×1 | 80 | 175k | 1.50M | 18.8k | 102 min, 68k: 9.0% | 11 → 10 |

- **Idle cache rebuilds are the second-largest lever: 12.7% of all logged orchestrator cost.** Each of the three sessions had one: the user came back after a break, and the first prompt rewrote the whole context at 2×. Without it, units per call were 22.4k, 20.7k and 17.1k, in line with the one-item sessions. A scan of all 14 sessions in `token_usage.jsonl` found rebuilds in 7 of them, 7–26% of each, 7.2M of 56.3M units in total. See [lever 8](cost-analysis.md#8-idle-cache-rebuilds-127-of-logged-cost-found-2026-10-12).
- **Q&A after a finished item is still where sessions sprawl.** 12c68dfa answered six proofreading questions after its build was pushed and ran on to 223k. The guard fired at ~125k and ~204k, and `/clear` was offered four times as a closing sentence. The rules and SKILL.md now say to make it an option in the picker that closes the first answer.
- **A six-line delegation cost more than doing it inline:** about 8 orchestrator calls against about 3. The rules and SKILL.md now keep changes under ~10 lines inline unless the user asks to delegate.
- **`delegate wait` worked as built** (7d2bfb8): two detached read-only audits ran while the note was researched and written, with one wait and no polling.
- **Nothing was delegated in the two Webern sessions.** Both were design and data items, and the break placement needed judgement. Claude 7d fell from 26% to 20% over them while Cursor Auto kept 2.8× spare pace; the mechanical follow-ups are queued in that project's handoff. Claude 7d then fell from 20% to 11% before 032191ec began, in sessions with no report.
- **Lessons now in the rules:** never write an authority identifier from memory (a remembered GND for Webern was wrong); dates inherited from a Kern-to-MEI conversion are claims to check; a sibling project's renderer claim did not hold, so probe such claims and keep the minimal example next to any you write; check public claims against what is deployed, not the checkout; tally categories by exact value (a substring test counted 252 instead of 65); show the first check and ask before widening a test matrix; `pkill -f` can kill its own shell.
- **SKILL.md and templates:** visual checks use orchestrator-made screenshots handed to every reviewer, because Codex's headless Firefox crashed in its sandbox; research briefs for public writing ask for a privacy-flags section and a second count per headline number, capped at about 15 KB.
- **Not in this repo's scope:** a dark-mode `user.js` pref for headless Firefox, Brave's `--no-sandbox`, Verovio SVG position parsing, the Wikidata API as a fallback when DNB and lobid show a bot wall, revision histories from timestamps.

## 2026-10-12/13

Both started after `/clear` from the project's `HANDOFF.md`. Numbers from `delegate cost --session`, including the calls that wrote each report.

| session | work | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---|---:|---:|---:|---:|---|---|
| 9ce4e364, PDF facsimile module from a written guide | 1 item | Codex build, Cursor review | 60 | 224k | 1.67M | 27.8k | none | 7 → 6 |
| 6a4f5d31, upstream issues: re-check, post, follow up | 1 item | none | 79 | 193k | 1.67M | 21.1k | none | 98 at end (weekly refill) |

- **Round 1 passed on a data module.** Codex @xhigh built `camat.pdf_facsimile` (887 lines, 48 tests) in 16 min. Expected values came from an acceptance fixture that the orchestrator built from the edition's own files, independently of the code being ported; all checks passed with no fix round. Cursor's review and the orchestrator's full read each found one bug the other missed.
- **27.8k units per call** in 9ce4e364 came from staying past the ~150k picker for the review, up to 224k. It was the same item, so that is the intended use, and the late calls' re-reads are its price.
- **Verify must match CI.** A bare `pytest -q` collected a release-only test folder, so the run reported verify FAIL, and both medium review findings were about the command. SKILL.md now says to copy `--verify` from the CI workflow, and to edit the spec before launch when a brief deliberately narrows it.
- **Status-update prompts:** the harness asked for a status update 9 times across the two sessions, each time during a run of several reads or probes. The rules now ask for one line before such a run.
- **A stray `cd` broke `cost --session latest`** at the end of 6a4f5d31. It now walks up to the nearest parent folder that has a project dir.
- **Decisions in pickers (user request, 2026-10-13).** Decisions had often been asked in prose. The rules now say discrete choices go into `AskUserQuestion` with the recommended option first. Lasting decisions also get Codex's and Cursor's picks through `delegate ask --agent both`. First use, on how to open-source this repo: both picked the same option, their risks did not overlap, and Cursor corrected a fact in the question.
- **Not in this repo's scope:**
  - Re-read every cited thread in full before posting a day-old draft: it found 4 errors.
  - `gh api markdown -f mode=gfm` as a pre-post render probe, and diffing the posted body after posting.
  - Issue images at 2× with `<img width>` set to half the pixel width.
  - Verovio's Python log capture through fd redirection.
  - Sanity-check an automated schema traversal against a known member: it first reported 326 elements instead of 17.

## 2026-10-13: MEI 5.1 target

Started after `/clear` from the project's `HANDOFF.md`; the first report written with `/field-report`. Numbers from `delegate cost --session 40ff2d3a`.

| session | work | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---|---:|---:|---:|---:|---|---|
| 40ff2d3a, `camat-convert --mei-version 5.1` from a decided spec | 1 item | Codex build (2 rounds), Cursor review | 77 | 185k | 1.60M | 20.8k | none | 93 at end |

- **Independent expectations held again.** The orchestrator built a fixture of 40 real Humdrum files and computed the expected rewrites with lxml, a different code path from the delegate's text edits; one probe call found a real file for the incomplete branch. Codex matched every expected total in round 1. Told "do not change the expectation; report the case and its cause", it flagged three checker conflicts and left the fixture alone.
- **The checker, not the code, lost round 1's verify signal.** The acceptance script called `Path(__file__).resolve()`, which followed the `--link` symlink into the main checkout, so it failed before checking anything. It also compared two separate conversions whose IDs are random per run. A smoke test against the old code showed neither: the new flag failed at argparse, so only the failure branch ran. SKILL.md step 0 now covers acceptance scripts in linked folders, running each branch once before launch, and pinning seeds. `delegate launch --preflight` is on the Roadmap.
- **A byte invariant taken literally cost a round** (8 min, 1.05M cached Codex tokens). "Byte-identical outside the edited tags" made Codex keep six whitespace-only wrapper lines and flag them instead of fixing them. The implement template now asks for the expected look of the output next to a byte rule.
- **The cross-review added nothing new.** The known issues were listed in `--focus`; the reviewer echoed two of them, proposed a fix that would have hidden other errors, and one finding was wrong. SKILL.md step 4 now says to mark known issues as handled, and that a small follow-up covered by your own read and a real-data check needs no second review.
- **`delegate report` worked on its first live use:** skeleton, one `token_usage.jsonl` row, one copied run row, mode 644. The copied row kept the run log's folder name (`camat_v2`) while the session row had `egorpol/camat_v2`; copied rows now take the session row's `repo`.
- **Context reached 185k within one item.** The guard fired at ~145k mid-item, which is its intended use. The two waits (18 and 8 min) went into handoff and memory updates, so the item stayed resumable. One stray `cd` broke the rule again, without damage.
- **Not in this repo's scope:** a converter that resolves manifest entries against the cwd instead of the manifest's folder; Verovio's default `xmlIdSeed=0`, which makes conversions differ byte for byte between runs; the bundled MEI 5.1 schema rejecting Verovio's `meiversion="6.0-dev"`.

## 2026-10-13: camat_v2 and Webern Op. 27

Four sessions, each closed with `/field-report`. Numbers from `delegate cost --session <id>`, so they include the calls after each report. 3240a01e is the first session with a drawn mode (`claude-only`: rules and hook on, delegation blocked); the other three started before the session-mode hook was registered. Claude 7d is the share left when the report was written.

| session | work | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---|---:|---:|---:|---:|---|---|
| 1e5ff45c, camat_v2: namespace bug fixed test-first, an earlier run's fix committed, upstream comment checked | 3 items | none | 56 | 172k | 1.67M | 29.9k | 281 min (17.3%) | 84 |
| ae30942b, camat_v2: tutorial example source chosen, build spec written | 1 decision | `ask --agent both` | 48 | 144k | 0.94M | 19.6k | none | 82 |
| 7c19e13a, Webern Op. 27 movement I: placement fixes, then a consistency pass, over three days | 3 items | none | 121 | 261k | 3.30M | 27.3k | 643, 1457, 466 min (13.7%) | 76 |
| 3240a01e, Webern Op. 27: four proofreading scripts promoted from scratch, tempo marks | 1 item | none (claude-only) | 67 | 177k | 1.67M | 24.9k | 77 min (17.9%) | 73 |

- **A late `/field-report` pays an idle rebuild.** In 1e5ff45c and 3240a01e the report was typed after 281 and 77 min idle at 164–168k context, so it rewrote the whole cache: 17–18% of each session's cost units. The guard lets slash commands through. The rules now say to offer `/field-report` in the picker that closes an item, while the cache is warm.
- **The idle hold fired live for the first time** (7c19e13a, 464 min idle at 110k). The user resent the prompt, which started a consistency pass that reached 240k before the next prompt, with about 30 image reads. Its two earlier idle resumes, at 77k and 99k, were below the 100k threshold. A sweep request above ~100k now counts as a new item, and renders get downscaled before reading.
- **Handoffs had grown to 29–31 KB** in the camat_v2 sessions (~8k tokens at every resume, mostly done-item history); one overflowed `cat` and was read twice. The rule now asks for under ~10 KB, with committed items cut to one line, and for commands that run as written: `delegate` was not on PATH in two sessions (2 calls in one, a 6k-token skill load in the other), and a full `pytest -x` stopped at test 188 of 531 on a known failure.
- **Status requests kept coming:** 7 in two sessions, each after 2–4 silent calls during probe chains, test/fix loops or reads. The rule had been applied to read phases only; it now covers any run of 2+ calls without text.
- **Second opinions, second use** (ae30942b): both models picked the recommended option again, Codex added a risk the question had missed, and Cursor corrected a fixture count (51 s and 59 s). Both said they could not check web facts; probes afterwards showed that Cursor's ask mode has no web tools and Codex's reads only a cache ([verified behaviour](verified-behaviour.md)).
- **What worked:** one probe over six real files settled a fix's scope before any design; tests written first surfaced a second symptom; one side-by-side render of 3–4 encodings settled each placement question; promoted scripts were checked against the previous tool's output on the same input; a doc claim ("beamSpan is not drawn") was probed (41 of 41 drawn) and removed instead of copied forward. A before/after render diff needs generated IDs normalised first (now in the rules).
- **The first control session** (3240a01e, claude-only) did a near-copy job, promoting scratch scripts, which the delegation rule would otherwise hand off. One session says nothing about the comparison; `delegate cost --by-mode` will, once ratings accumulate.
- **Not adopted:** a hook that lints `echo =` in Bash commands (the zsh rule exists; a check on every Bash call isn't worth it for a one-call error), and letting the user pick a delegate-enabled session for mechanical items, which would break the random assignment.

## 2026-10-13 to 10-20: fifteen sessions, six projects

Each closed with `/field-report`. Numbers from `delegate cost --session <id>`, so they include the calls after each report, and idle shares come out a little lower than in the reports. Modes: 9 orchestrator, 3 claude-only, 2 vanilla, and c3057ac0 without a draw (its session log has no start row). Claude 7d is the share left when the report was written; the pool reset before f4ddbc11.

| session | work | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---|---:|---:|---:|---:|---|---|
| c3057ac0, egorpol.github.io: two delegate audits verified into one list, note feedback | 2 items | none (cleaned up two audit runs) | 68 | 183k | 1.47M | 21.6k | none | 59 |
| f002ba21, egorpol.github.io: guided audit fixes 1–8, one step per user OK | 1 item | `ask --agent both` | 106 | 171k | 1.75M | 16.5k | none | 57 |
| 67cbd1d1, camat_v2: Nextcloud integrity check (a corrupt git object repaired), refactor spec | 2 items | `ask --agent both` | 61 | 171k | 1.30M | 21.3k | none | 48 |
| a14926ff, camat_lectures: seminar outline with tested format examples, then a revision | 2 items | `ask --agent both` | 48 | 163k | 1.16M | 24.2k | none | 47 |
| 2991ecc1, camat_lectures: live page with four in-browser demos (claude-only) | 1 item | none | 74 | 250k | 2.34M | 31.6k | none | 43 |
| 8e2592ed, camat_v2: a 757-line notebook helper cell moved into the package | 1 item | Codex build (1 round), Cursor review | 66 | 255k | 2.04M | 30.9k | none | 41 |
| b4f23cf6, camat_lectures: clean-env notebook runs, site published, fetch script | 3 items | `ask --agent both` | 88 | 151k | 1.63M | 18.6k | 87 min (14.2%) | 37 |
| 0efc0a5f, camat_lectures: demo and notebook polish from one typed list, review, deploy | 1 prompt, ~8 tasks | `ask --agent both` | 101 | 243k | 2.57M | 25.5k | none | 35 |
| 2ebc2f69, job-webcrawler: review, new sources, keyword alignment, PR (claude-only) | 1 item | none | 90 | 328k | 3.34M | 37.1k | none | 22 |
| b25535bb, webern_op27: notes rewrite, static Pages viewer built and browser-tested (vanilla) | 1 item | none | 78 | 241k | 2.15M | 27.6k | none | 16 |
| 471f185b, webern_op27: release wording, Pages, facsimile repo, paste guide (vanilla) | 4 items | none | 90 | 202k | 1.82M | 20.2k | none | 13 |
| 0b474ff6, webern_op27: paste-and-verify loop for seven upstream posts | 1 item | none | 79 | 170k | 1.66M | 21.0k | 237 min (9.8%) | 12 |
| c3b22c1e, audiospylt: notebook fixtures, paths, legacy archive | 1 item | none | 68 | 169k | 1.65M | 24.3k | 61 min (16.1%) | 10 |
| 4cd72052, audiospylt: headless notebook runner and CI job, sample provenance (claude-only) | 3 items | none | 52 | 118k | 0.81M | 15.6k | none | 8 |
| f4ddbc11, audiospylt: review of an uncommitted step, a design decision after probes | 2 items | 2 × `ask --agent both` | 55 | 181k | 1.58M | 28.6k | 204 min (17.3%) | 100 |

- **One item grew past 240k in five sessions** (241–328k): a handoff that bundled a site, four demos and three notebooks; a 757-line refactor; a crawler review; a viewer build; an eight-task typed list. The guard fired mid-item in each, where its handoff advice can't apply. These five ran 25.5k–37.1k units per call, the other ten 15.6k–28.6k. The rules now let an item stop at a step boundary above ~120k and ask a handoff to name one deliverable per session; the guard's in-item text points at step boundaries, counted output and ranged reads. In 2ebc2f69 one full read of a 2.8k-line file carried ~40k tokens through 70 calls, ~14% of the session's cache reads.
- **Four more idle rebuilds, 9.8–17.3% each:** a `/field-report` typed 204 min after an item closed with a prose line instead of a picker (f4ddbc11), a picker answered after 61 min at 133k (c3b22c1e), a hand-paste loop paused for 237 min (0b474ff6), and an 87-min gap at 116k (b4f23cf6). The guard's idle hold watches typed prompts only, so the picker answer went through. The rules now close every item with a picker that offers "`/clear`, then `/next`" and `/field-report`, and refresh the handoff before a picker or hand-paste step above ~100k.
- **The handoff sat outside the project root three times** (`private/` in one project because of Jekyll, `revision/` in another), at 1–2 calls each. `/next` now looks one folder down and in the project memory; the rule asks for the root plus `.git/info/exclude`.
- **`cd` stuck in 5 of the 15 sessions despite the rule**; in one, a strict build failed ~50 calls later on a relative snippet path. A subshell `(cd sub && …)` leaves the Bash tool's directory alone ([verified behaviour](verified-behaviour.md)), and the rule now says so. A hook that flags the bare form is on the Roadmap.
- **9 status requests in three sessions**, all after an unexpected result, before a long call (venv builds, a 10-minute test run) or in a run of Writes. In a fourth session the user lost track of the plan at 133k. The status rule now covers those points and asks for the plan position in plain words on a resume.
- **Checks in the audience's own tool.** Examples prepared for upstream maintainers passed the project's schema and failed in the maintainers' online editor (~16 calls and a round trip). nbclient stalled on a widget notebook, and a real JupyterLab showed the Bokeh failure; a fresh venv found two doc errors that the project's execute check missed because it skips the install cell. A CSP hash held only at the harness's 1280 px, and 53 unit tests passed while a keyword change moved 6 off-topic posts into the top tier. Each is now a data-check rule.
- **Delegation was rare.** The nine orchestrator sessions launched one delegate run between them (8e2592ed): the byte-identity baseline was proven both ways before launch, Codex passed it in round 1, and four small fixes after the Cursor review went in inline. Second opinions ran in six sessions, in the background, without waiting. In f4ddbc11 `ask --agent both --effort high` reviewed uncommitted main-tree work and found three real defects, which `delegate review` can't do (Roadmap: `--working-tree`). SKILL.md now covers acceptance scripts written for the main tree and a tutorial checker that always exits 0.
- **A control session overrode a typed request:** in 2ebc2f69 the user asked for Cursor, the claude-only draw blocked it, and all 90 calls ran on Claude. The control line now says to tell the user in one line.
- **`delegate report` fixes.** Two audit runs launched in one session and cleaned up in the next (c3057ac0) were copied into the second report; copied runs now keep their launch session, and the skeleton names it. A session's `delegate ask` calls were missing from the skeleton; it now counts them from the session log.
- **This repo's own tests caused 912 Nextcloud sync errors** (found in 67cbd1d1, all under `claude-orchestrator/.delegate/tmp/`): the documented test command put TMPDIR inside the synced checkout, and one test set file mtimes to 1970. TMPDIR now stays outside, test mtimes are plausible, and a secret-guard test that passed only inside a git checkout now runs in a real repo.
- **Not adopted:** a shared `cdp.mjs` helper for headless browser checks (the traps went into one rule line instead), a guard that names a clean, pushed tree before Q&A, and project-specific shell notes (`gh run list --commit` needs a full SHA, ugrep's limits on long patterns, `uv run --with` for one-off parsing). Worktree metadata under `.git/worktrees` drew transient "could not get modification time" warnings in four synced repos, which comes with keeping git worktrees in a synced folder.

## 2026-10-13 to 10-20: control-session arms, first numbers

From 2026-10-13 10:29 the session-mode hook drew each session's mode, at weights 50/25/25: 57 drawn sessions, 32 orchestrator, 11 claude-only and 14 vanilla. Another 17 sessions were excluded from the draw and 1 was unassigned; those are left out. The numbers come from `delegate cost --by-mode`, intent-to-treat: each session stays in the arm it was drawn into. Items come from `delegate rate` with rubric v2: Cursor Auto, blinded to the mode, splits each session into items from its typed prompts, its HANDOFF.md at start and end, and its commits ([verified behaviour](verified-behaviour.md)). USD is list price, including subagents; field-report items are left out of the item counts, but their USD stays in.

| arm | sessions (with cost) | calls | USD | rated sessions | items (finished) | USD per finished item | unclear counted as finished | Claude 7d points, estimated | delegate runs, `ask` calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| orchestrator | 32 (28) | 1,643 | 111.38 | 28 | 36 (21) | 5.30 | 3.98 | 40.2 | 8, 14 |
| claude-only | 11 (10) | 620 | 51.80 | 10 | 13 (9) | 5.76 | 4.71 | 18.7 | 0, 0 |
| vanilla | 14 (8) | 530 | 35.65 | 8 | 11 (7) | 5.09 | 3.96 | 12.9 | 0, 0 |

- **Too few items to compare the arms.** USD per finished item is 5.09–5.76 under v2. Under v1, on 39 of these sessions, it was 5.18–6.54. One more finished item would lower vanilla's figure by about 0.6.
- **Unclear items set the range.** Counted as finished, they bring the arms to 3.96–4.71. 10 of the 11 unclear items are in sessions that left no end-state HANDOFF.md copy. From 2026-10-20 SessionEnd saves one, so new sessions should settle more items. Under v1, 27 of 64 items were unclear, 14 of them field reports (11, 4 and 2 per arm, now counted apart).
- **Claude pool points are estimated, not read.** The estimate is list-price USD times the saved fit (claude-7d 0.361 points per USD), about 1.4, 1.9 and 1.6 claude-7d points per session. The SessionStart-to-SessionEnd reading deltas sum to 57.0, 28.0 and 110.0, but they also count other sessions' use and the hours a session stays open: three vanilla sessions left open for 21–92 h read 103 points between them.
- **Delegation stayed in the orchestrator arm.** It had all 8 delegate runs (all applied, with 7 review rounds and 2 follow-ups) and all 14 `ask` calls, with Codex at 0.68M input, 12.2M cached and 0.23M output tokens, and Cursor at 1.05M, 9.8M and 0.20M. Codex and Cursor reading deltas also rise in claude-only and vanilla sessions, from other sessions' use, so those pools have no per-session estimate yet. Claude-only sessions made 138 Claude subagent calls, counted in their USD. The hook blocked one delegate call in a vanilla session.
- **10 drawn sessions are startup ghosts** that ended before any call, with no transcript (6 vanilla, 3 orchestrator, 1 claude-only): 9 within 2 s of the start, one cleared after 5 s. They have no cost, so vanilla's USD covers 8 of its 14 sessions. `--by-mode` now lists them in a `GHOST` column and leaves them out of the per-session means, which they had lowered: vanilla's calls per session are 66.3 without them, 37.9 with them.

## 2026-10-20 to 10-26: eleven sessions, four projects

Each closed with `/field-report`; folded in on 2026-10-26. Numbers from `delegate cost --session <id>`. Modes: 8 orchestrator, 3 claude-only (weights 50/25/25 until 2026-10-26). Claude 7d is the share left when the report was written, on Pro.

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---|
| 63a01e88, audiospylt: pitch spelling, MEI notation and Verovio render | Codex build, Cursor review | 88 | 221k | 2.07M | 23.5k | none | 95 |
| f542404f, audiospylt: transform and morph modules, own independent checker | Codex build, Cursor review | 51 | 155k | 1.03M | 20.1k | none | 88 |
| aa93d7cd, camat_v2: lazy package init, tests, wheel probe, PR | none | 54 | 126k | 0.95M | 17.6k | none | 60 |
| 2a0eae26, camat_v2: web-edition template, builder and tests, ~60 KB written inline | none | 59 | 210k | 1.78M | 30.1k | none | 57 |
| 7716b5cb, ddt_1_vol_11: commit cleanup, rebase onto collaborators' commits, report refresh, push | none | 55 | 127k | 0.95M | 17.3k | none | 76 |
| 404ba9fe, ddt_1_vol_11: release mode compares bytes with the release tag | `ask --agent both` | 39 | 123k | 0.77M | 19.8k | none | 63 |
| 46869c36, webern_op27: viewer display settings ported from another repo (claude-only) | none | 48 | 154k | 1.07M | 22.3k | none | 61 |
| ea48f2bb, audiospylt: dependency gate fix, review by Claude's own subagent, commit, CI (claude-only) | none | 86 | 163k | 1.54M | 18.0k | none | 38 |
| d4b6e9de, audiospylt: test exports from an external analysis tool, CLI probes | `ask --agent both` | 71 | 161k | 1.33M | 18.7k | none | 22 |
| 48c1baa2, audiospylt: SDIF reader and writer, fixtures, docs, commit | none (believed delegation blocked) | 89 | 275k | 2.83M | 31.8k | none | 13 |
| e464ce15, ddt_1_vol_11: a newly combined work checked against the corpus format, added to the web edition (claude-only) | none | 80 | 198k | 1.82M | 22.7k | none | 3 |

- **Delegation stopped after 10-20.** Both 10-20 sessions ran a Codex build with a Cursor review. The six orchestrator sessions from 10-21 launched nothing and asked twice. In 48c1baa2 a control session's leftover line in the handoff ("work inline, delegation is blocked") was read as fact, and 27 tests and the docs were written inline; 2a0eae26 wrote ~60 KB of new code inline. On 2026-10-26, control sessions stopped writing their mode into handoffs, orchestrator sessions delete such leftovers, SessionStart names the pools ahead of pace, the rules say "delegate by default", one mid-session nudge fires, and the draw moved to 70/15/15.
- **The injected rules were persisted, not shown.** From `a87f78b` the SessionStart text (12.6 KB) went past the harness's inline limit: sessions got a ~2 KB preview, and 65 of 68 opened the file with one extra call. Hygiene and delegation rules are now cut to 6.8 KB, 7,404 bytes with the mode line and the `reference.md` pointer, below the 7,925 bytes measured to stay inline. Narrow tips moved to `rules/reference.md`, which the hook names by absolute path.
- **Writing, not reading, grew the long sessions.** 48c1baa2 ended at 275k after one prompt ran from 38k to 266k, and 2a0eae26 reached 210k writing ~60 KB. The item rule now sizes a step by what it writes and asks the handoff to name the step's internal boundary.
- **No idle rebuilds in eleven sessions**, against four (9.8–17.3% each) in the previous fifteen.
- **A decided policy hid its cost.** A fill policy picked without a measurement made one file 59× larger at build time and needed a new picker. Picker options now carry numbers measured on the worst real input.
- **Rendered output needs eyes.** In 63a01e88, 1,084 passing tests and a review APPROVE missed reversed labels in a render. SKILL.md step 5 now asks for one look at a real render and gives the reviewer the PNG.
- **CLI fixes.** `--link` hid a path meant to be committed in the main tree via the shared `.git/info/exclude`, and cleanup then refused: launch now warns, cleanup removes the lines the run added, and links never enter a patch. A 1.4 MB schema would have filled the review patch: per-file diffs over 200 KB now go in as a header and a note. Cursor's `**Pick:**` after a preamble escaped `grep ^Pick`: `ask --agent both` now ends with one `Pick (agent):` line each.
- **Commands.** A closing picker offered `/field-report`, which the model could not invoke (46869c36); it is model-invocable now. `/next` opens with "handoff predates N commits / M dirty files" when the handoff is older than the latest commit (e464ce15).
- **Not adopted:** project-specific tips (SVG hover on painted children, assertions on markup form, post-merge regeneration paths, a `GIT_INDEX_FILE` export) and the triage's "inline is cheaper for ≤5-call rewrites", which the delegate-by-default decision supersedes apart from the <~10-line exception.

## 2026-10-26 to 10-30: twenty sessions, six projects

Each closed with `/field-report`; folded in on 2026-10-30 (`14732b6`). Numbers from `delegate cost --session <id>`. Modes: 12 orchestrator, 2 claude-only, 6 excluded; draw weights 70/15/15 from 2026-10-26. Claude moved to the Max plan on 2026-10-26: Claude 7d is the share left at report time on Max, and is not comparable with the Pro figures in earlier sections.

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---:|
| dedf3bca, audiospylt: fade probes before a design decision | none | 49 | 160k | 1.06M | 21.7k | none | 99 |
| f8cd3c54, this repo: report-design review and tool probes (excluded) | 2 × `ask --agent both`, 1 × `ask` (Codex) | 47 | 124k | 0.83M | 17.6k | none | 94 |
| 2c6e8689, ddt_1_vol_29_30: notation triage and fixes | Codex triage (discarded), 2 × `ask --agent both` | 95 | 195k | 1.97M | 20.8k | none | 94 |
| 81e2256b, this repo: outside-read guard and live checks (excluded) | Codex build, Cursor review, `ask --agent both` | 61 | 157k | 1.22M | 19.9k | none | 94 |
| 91b21d6f, ddt_1_vol_11: regeneration review and release choice | Codex review, Cursor follow-up of an earlier run, `ask --agent both` | 41 | 152k | 0.96M | 23.3k | none | 93 |
| 4999c377, opportunities-crawler: review and report design | 2 × `ask --agent both` | 37 | 146k | 0.80M | 21.5k | none | 90 |
| 502dc788, opportunities-crawler: speed fixes | Cursor build and follow-up, Codex review | 59 | 160k | 1.46M | 24.7k | 241 min (18.9%) | 89 |
| ae326c85, opportunities-crawler: first CI run and bot prompt | none | 33 | 87k | 0.48M | 14.7k | none | 88 |
| d159aab1, opportunities-crawler: connector test and seed-link pruning | 2 × `ask --agent both` | 61 | 129k | 1.19M | 19.5k | 67 min (16.2%) | 87 |
| 2dfb991d, ddt_1_vol_11: release docs and publication | Cursor build, Codex review | 71 | 174k | 1.49M | 21.0k | none | 85 |
| c077328e, audiospylt: tutorial data and checker (claude-only) | none | 52 | 154k | 1.03M | 19.9k | none | 84 |
| 1edad6e3, a private project: pipeline review with a read-only Cursor audit | Cursor read-only audit | 49 | 186k | 1.20M | 24.6k | none | 84 |
| 52fd4251, audiospylt: tutorial notebooks rewritten | Cursor build and follow-up, Codex review | 48 | 180k | 1.19M | 24.8k | none | 83 |
| 9aabc1d7, this repo: cwd-guard fixes and live check (excluded) | 2 × Codex review, 2 × Cursor follow-up of an earlier run | 68 | 153k | 1.26M | 18.5k | none | 83 |
| 5a76a1e0, audiospylt: tutorial review and manual fixes (claude-only) | applied an earlier Cursor run after reading its Codex review; fix round by hand | 65 | 216k | 1.73M | 26.7k | none | 80 |
| 5e3c936f, this repo: main-tree review built and tried on itself (excluded) | Codex review, Cursor follow-up of an earlier run; `review --working-tree` (both vendors) | 63 | 152k | 1.37M | 21.8k | 234 min (17.9%) | 79 |
| a0480816, this repo: preflight warnings designed and built (excluded) | Cursor build and follow-up, Codex review, `ask --agent both` | 58 | 156k | 1.17M | 20.1k | none | 77 |
| 942b7366, this repo: warnings reviewed and applied (excluded) | Codex review of round 2 | 47 | 111k | 0.69M | 14.7k | none | 76 |
| 5b7b3108, a private project: scoring change built by Codex | Codex build, `ask --agent both` | 59 | 158k | 1.15M | 19.5k | none | 68 |
| 1b3948cb, a private project: review and apply | Cursor review | 25 | 111k | 0.49M | 19.7k | none | 68 |

- **Delegation resumed in the drawn orchestrator sessions.** Of the 12, six launched, two reviewed or followed up earlier runs, two only asked, and two used no delegate; the previous section's six from 10-21 launched nothing. The 13 runs touched here comprise eight launches (five Cursor, three Codex), four carried in and one working-tree review: ten applied, one discarded triage, one read-only audit, one review only; across them, 20 rounds and 15 reviews. Calls here: 8 launch, 7 follow-up, 12 review, 13 `ask` (12 both, one Codex). Both claude-only sessions launched nothing; one applied an earlier run and fixed it by hand. This follows the 10-26 delegate-by-default rules and 70/15/15 draw; it does not establish their effect.
- **The twenty were smaller per call, but context guesses still missed the boundary.** They averaged 20.9k units per call (median 58 calls), against 22.4k (median 59) for the eleven before them. One ended above 200k (216k), none above 240k; the eleven had three above 200k and one above 240k. Two audiospylt pickers guessed 95k and ~110k when context was 143k and 205k. `14732b6` makes `hygiene.md` take context from `delegate cost --session latest`, use outlines for large files and diffs, and put the handoff boundary after review.
- **All three idle rebuilds followed picker answers.** 502dc788 resumed after 241 min (18.9%) by choosing the `/clear`, then `/next` option itself; the reply rewrote 138k before clearing. d159aab1 answered a git-steps picker after 67 min (16.2%), adding `/field-report` first; 5e3c936f chose `/field-report` first after 234 min (17.9%). The idle hold sees typed prompts only. `hooks/attention.py` (`e4e5e9c`) now marks the waiting Cursor window in KDE when a picker opens and pops a notice for handoff pickers; it does not extend the idle hold to picker replies.
- **Correct totals did not make the labels or causes correct.** Four audiospylt probes refuted a fade explanation; centring gained at most 0.9 dB. In ddt_1_vol_11, eight removals had the wrong label despite matching counts, and a release split had to be re-measured as 4,753 + 18. A crawler question said six followed links where config said four. `14732b6` makes the rules re-measure handoff numbers, labels and causes; SKILL.md checks brief facts against the spec document and asks for the call that produced them.
- **Acceptance cases need benign inputs and delayed wakeups.** The outside-read guard passed its suite but blocked an ordinary workspace glob with no directory argument. The crawler limiter started two requests 0.27 ms apart under a 30 ms limit when a thread overslept. A cwd-guard fix mistook `2>&1` for backgrounding. SKILL.md (`14732b6`) now chooses adversarial cases by code kind, probes benign guard events through the real agent, and requires neighbouring syntax tests in fix briefs. The working-tree review's live test found a missed peer-review failure after 621 tests; `1810f2c` includes its fix.
- **Review cost needs a stopping rule.** The tutorial review repeated all four findings from the orchestrator's pass; Codex 5h fell from 73% to 57%. The cwd guard's second review listed five forms absent from 95 real sticking calls; the warnings re-review found two forms absent from 88 verify commands. Both stopped with documented limits. SKILL.md (`14732b6`) now starts a costly review after the orchestrator's first pass, lists handled findings in `--focus`, and gives heuristic reviewers frequencies and a stopping rule. Executed notebook outputs go in a text file named in the focus.
- **A checker needs near misses and a working failure path.** A 16-case self-test still missed five false absolute-path hits; a release checker's planted failure raised a traceback before it could print FAIL. SKILL.md's acceptance guidance (`14732b6`) now asks for near misses, FAIL lines for missing elements, worst-case tests for stated bounds, and a `--self` mode when outputs do not exist yet. The recurring zsh traps also moved into `hygiene.md`: `=word`, unmatched globs and `$?` after a pipe. The preflight-warning scan found a real failed test behind a passing pipeline; `a601443` adds launch and log warnings.
- **The CLI now shows the work and inputs the reports missed.** Reports missed live runs because only apply or cleanup logged them. `14732b6` lists launched or touched live runs in the skeleton without duplicating run-log rows, bounds Digest risks lines and reports a missing Digest. It names dirty main-tree paths in launch contracts and reviews after a reviewer rejected a correct uncommitted value. `c9825c9` adds `--include-uncommitted`; `cb6793e` refreshes stale `changes.patch` after each round. SKILL.md records the probed Codex `workspace-write` limit: `--link`ed paths are read-only inside its sandbox, so writes to them go to `--verify`.
- **Not adopted.** The reported control-hook match on heredoc prose did not reproduce in 12 forms on the current tokenizer; positive controls fired. The blocked Bash call remains recorded with its cause unconfirmed. `delegate context` duplicates `cost --session latest`; reading it is now a rule. `review --attach` became the executed-output recipe in SKILL.md. Single-report ideas remain roadmap candidates: output harvesting, an ops-only session tag, a nudge near 100k before a skill load, flagging Cursor sub-agent deltas, and showing verify separately from running. These decisions were checked on 2026-10-30; the rule and recipe changes are in `14732b6`.

## 2026-10-30 to 10-31: four sessions, three projects

Each closed with `/field-report`; folded in on 2026-10-31. All four ran in period 2 and drew orchestrator. Two started before the preregistration's T0 (2026-10-31 00:29:58 UTC); the other two started inside the confirmatory window, and their rows were added on 2026-11-22, after the freeze. Numbers from `delegate cost --session <id>`; the first two ran on after their reports (46 and 36 calls then).

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---:|
| 11468922, eu-pd-composers: award review round | 2 × `ask --agent both` | 50 | 111k | 0.76M | 15.3k | none | 62 |
| dfb8b0e1, egorpol.github.io: Notes post drafted and claim-checked | `review --working-tree` (both vendors) | 41 | 156k | 1.20M | 29.2k | 494 min (20.6%) | 58 |
| f148e743, egorpol.github.io: Notes post picks committed locally, comparison section handed off | 2 × `ask --agent both` | 47 | 130k | 0.85M | 18.0k | none | 56 |
| 7d2e0a08, camat_v2: a viewer comparison checked, an evidence question re-asked with corrected facts | `ask --agent both` | 52 | 127k | 0.90M | 17.2k | none | 55 |

- **Handoff gates and numbers went stale.** A handoff's figures gate (`--dump r020`) failed because that dump had left `data/` one session earlier. Viewer overlap figures in another handoff reproduced only with difflib `autojunk=False`, which the handoff didn't name. Re-measured, two facts were wrong: a path in a handoff and a comparison base in an earlier question. `rules/reference.md` now says to run each gate once before writing it in and to name non-default parameters.
- **A numbered source dump made a prose review checkable.** `review --working-tree` with a 204 KB numbered dump `--link`ed from a gitignored folder: both vendors cited source lines and answered each of five named doubts, and found no wrong number. SKILL.md now has the recipe. The report skeleton printed that review as `claude None, 0 round(s)`; `delegate report` now prints `review (working-tree):` with each reviewer's verdict.
- **A substring match proves what a source says, not that it holds.** 43 of 43 exact-substring claim checks passed, yet one claim matched README while `verified-behaviour.md` qualifies it, and a claim that joined two sources overreached (both reviewers flagged it). The fact sheet had listed the caveat. Now in `rules/reference.md`.
- **Answers that don't arrive as typed prompts.** A push was rejected with "still reading" after content picks and git approval were asked together; the rejection's text held the session's main new request, which the report's "Context at typed prompts" missed. The report now lists rejections with a typed reason, tagged `(rejection)`. `grep -c` on a one-line page counted 1 card where `grep -o … | wc -l` counted 12.
- **The closing picker's `/field-report` answer rebuilt the context.** dfb8b0e1's picker was answered after 494 min, rewriting 123k (20.6% of its cost units). Above ~100k the closing picker now also offers "type `/clear`, then `/field-report --session <id>`", and `/field-report` takes `--session`.
- **Smaller fixes.** `delegate ask` tells the agents to cite tracked files or the question, after a Cursor answer cited `HANDOFF.md` line numbers that went stale while the file was being edited. `/next` says when it found the handoff one folder down (two reports) and offers to move it.
- **Not adopted.** `cost --ctx` (`cost --session latest` already prints the context in 11 lines; the miss was not running it), `delegate handoff-check` and `delegate transcript-grep` (one report each), and a rule for release questions (covered by checking public claims against what is deployed).

## 2026-11-01 to 11-03: seven sessions, three projects

Each closed with `/field-report`; folded in on 2026-11-03. All seven started inside the preregistration's confirmatory window, so the section first carried lessons only. Modes: 6 orchestrator, 1 claude-only. Numbers from `delegate cost --session <id>`, added on 2026-11-22, after the freeze; Claude 7d is the share left at report time, on Max.

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---:|
| 41cb808b, audiospylt: option-gap round, apply and commit | Codex review and Cursor follow-up of an earlier Cursor run | 92 | 160k | 1.58M | 17.2k | none | 49 |
| 6fa4ed37, audiospylt: f0 reading of an analysis file measured and decided, no build | 4 × `ask --agent both` | 47 | 149k | 0.98M | 20.8k | none | 48 |
| 46e58955, audiospylt: curved morph glides built inline with tests and checker (claude-only) | none | 42 | 178k | 1.22M | 29.0k | none | 46 |
| 66a30404, camat_v2: paper figures built, a scan-rights decision | `ask --agent both` | 68 | 162k | 1.47M | 21.6k | 297 min (11.2%) | 39 |
| c44c322b, ddt_1_vol_11: instrument choice reviewed, fixed and applied | Cursor review of an earlier Codex run | 56 | 138k | 1.00M | 17.9k | none | 37 |
| 0b810fdc, camat_v2: figure and caption fact-check, 3 fixes | `ask --agent both` | 53 | 146k | 1.04M | 19.6k | none | 37 |
| 8623b792, ddt_1_vol_11: clash checker and apply brief, build launched | Codex build; an earlier Codex run collected | 38 | 151k | 0.87M | 23.0k | none | 97 |

- **Skill and memory reads at resume were the largest avoidable context costs.** Loading the `delegate` SKILL.md (41 KB) added about 16k tokens, in one session for a single `ask` whose command the rules already give. Three resumes read 9–10 KB of project memory, one file a single running paragraph of history. `rules/reference.md` now says ask-only steps need no skill load and memory files hold the resume pointer and binding facts; `/next` reads only the memory files the handoff names, sizes first.
- **Brief facts went unmeasured in four sessions.** A checker threshold came from a facts file measured on another grid; a fix brief prescribed prose quoting a value the fix changed; "both agents agreed" travelled from a brief into a public plan though only two of three picks had been asked; a staff layout stated for all 17 works did not hold for one, and was probed 41 s after launch. The implement template now asks for the brief's factual claims with the probe behind each, outliers first, and provenance cited by file; SKILL.md's fix rounds read a prescribed helper's docstring first.
- **A requirement without its hot-path invariant caused a regression that every gate passed.** A memory bound led the delegate to free all decoded sounds on each work switch, ~400 ms slower per Play; tests, browser checks and a cross-vendor APPROVE missed it, and a before/after probe found it. The implement template asks for the invariant and its check, the review template for the next use's cost after each new release call.
- **Pickers drew new questions.** Two of three pickers in one session came back as unrelated questions, and a listening picker came back as "open it". The reference tips now count such answers as Q&A, refresh the handoff after the second one, and open the page before a verdict picker. Lasting decisions go out as asks all at once; one sent late cost another wait.
- **Delegation worked where the brief was measured.** Expected values computed before a run pinned its one mismatch in 1 call; a checker tested on three inputs (base, end state, planted row) and a `--preflight` proved the worktree links and gates before a long Codex run, and one probe before launch found a gap in the brief; a reviewer told what was already found came back with a new finding.
- **Smaller fixes.** The cwd guard's denial of a command over 300 characters now says to resend it whole inside `( … )` (a 12 KB heredoc got no wrap). `/field-report` without `--session` says above ~100k that `/clear` first is cheaper. Reference tips: checker self-tests, thresholds, `inspect.signature`, fetch timeouts, notebook greps, the session id for the closing picker.
- **Not adopted.** Auto-wrapping the denied command through the hook's `updatedInput` (it would need an `allow`, which skips the permission prompt), a zsh-trap check in the hook and a PostToolUse note on large outputs (existing rules cover them), a facts list from `launch --preflight`, a `review --dump` flag (the `--link` recipe covers it), tool-result sizes in `delegate report`, and lowering the ~100k pre-picker refresh to ~80k (one idle rebuild at 95k, within "~100k"). Splitting SKILL.md into a short core and on-demand reference sections (two reports) is the next candidate item.

## 2026-11-03 to 11-04: four sessions, three projects

Each closed with `/field-report`; folded in on 2026-11-04. All four started inside the preregistration's confirmatory window, so the section first carried lessons only. Modes: 3 orchestrator, 1 claude-only. Numbers from `delegate cost --session <id>`, added on 2026-11-22, after the freeze; Claude 7d is the share left at report time, on Max.

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---:|
| b8b7f262, ddt_1_vol_11: figure review page for three emendations | Codex print reads (no changes) | 57 | 189k | 1.39M | 24.3k | none | 95 |
| cdd75624, audiospylt: tracking benchmark verified, reviewed and applied (claude-only) | applied an earlier Codex run after its own review | 39 | 143k | 1.03M | 26.4k | 331 min (20.9%) | 90 |
| e485aa04, ddt_1_vol_11: silent samples dropped from an instrument, live browser probe, commit | Codex build, Cursor review | 62 | 156k | 1.16M | 18.8k | none | 89 |
| f15622ef, camat_v2: paper section on AI-assisted editing, fact-check | 2 × `ask --agent both` | 74 | 159k | 1.34M | 18.2k | none | 89 |

- **A hook read heredoc prose as commands, and missed real ones.** One session's report write was denied because `hooks/session-mode.py` split heredoc bodies into shell segments. Checking that showed the opposite error too: an apostrophe in a body flipped the quote state and hid the command after it, and one real `delegate ask` in this repo's own transcripts had passed that way. The hook now reads heredocs as a shell does and blocks when in doubt. The check ran 4,127 generated commands in real bash with stub agents and compared what ran with what the hook said: 315 misses and 545 false blocks before, 0 misses and 210 false blocks after, all 210 on lines that feed a shell or run a substitution's output, the deliberate direction. It caught an escaped-backtick class after the delegate's suite passed, and a reviewer's note filed under known limits (a substitution in command position) proved a regression when measured against the old hook. Over this repo's 5,508 unique real commands, 192 stopped being blocked, none of them a real call by a separate regex strip, and 2 started.
- **Cursor's ask mode is selective about shell.** One session's `git show` was refused, and the docs disagreed with each other. Two live runs settled it: `ls -1` ran, `git show` and a compound command were rejected. SKILL.md, CLAUDE.md and `docs/verified-behaviour.md` now say so, and `rules/reference.md` says to paste evidence at a commit.
- **"Completed" hid a degenerate output.** A smoke run reported success on three excerpts without counts; one produced a single track, past the full gate, the checker and the delegate's own run. A live probe printing per-excerpt counts found it. The implement template asks for one sanity count per output.
- **Handoffs missed what the next session needed.** A gate without its interpreter, a changelog section named by guess, a user's request recorded without its words and a review step with no inline fallback each cost calls, and a review-page step used far more context than the per-step figure the rules assume. `rules/reference.md` now covers all five.
- **Pickers.** A multiselect that left the sum to the user fell short of its target, so the tips ask for single-select combinations. Above ~100k the closing picker lists the `/clear` variant of `/field-report` first, and the git picker can leave the commit to the next session, since an answer after a long break pays for a rebuild.
- **Delegation worked where probes came first.** A probe proven on the unfixed tree and on an independent scratch fix before the run returned checked the result in one call. A brief with invariants, adversarial cases and exact public sentences gave a one-round build. A checker with a planted defect made re-verifying one call. Two second opinions each named a different risk.
- **Not adopted.** Auto-running the cwd guard's wrapped form (two more reports; it would still need an `allow`, which skips the permission prompt), `delegate history --verify-grep` (a grep over `meta.json` covers it), an `ask` warning on `git show` (one report; the docs cover it) and a `--region` flag for screenshot helpers (project tooling, not this repo). The repeat-session quickref one report asks for belongs to the SKILL.md split, still the next candidate item.

## 2026-11-04: field numbers moved out of the delegate reference files

The delegate topic files and brief templates now carry rules and reasons. These measurements were only told there.

- `briefs.md`: When a new query or source changes what the input attracts, check that the verifier's candidate rule still separates targets from the new noise: a licence query pulled in CC-licensed mirrors and papers, and candidates rose from 3 to 35.
- `briefs.md`: Compute expected dry-run numbers yourself by a different code path, and ask for any difference with its cause rather than a tuned rule; Cursor then matched them exactly in both rounds.
- `briefs.md`: Files the brief names outside the worktree, such as another session's scratchpad, may be unreadable in the delegate's sandbox: Cursor's couldn't read 72 screenshots under `/tmp`, so its visual claims were guesses (2026-10-13).
- `launch.md`: In the field it was ready when the notification came, and its planted failure gave 17 FAILs and exit 1.
- `launch.md`: **Duration:** Codex @xhigh built a well-specified 1.6k-line module with 48 tests in 16 min (2026-10-12), against a "30–90 minutes" estimate. (1.6k counts the tests: the module itself was 887 lines, as in the 2026-10-12 section.)
- `launch.md`: On this repo (2026-10-13) the base suite took 32 s and a missing checker failed in under a second.
- `review.md`: A Codex xhigh review costs ~15 points of codex-5h: start it after your own first pass with those findings listed that way (run blind, 4 of its 4 findings repeated the own list, 2026-10-28).
- `quota.md`: Gauges are whole percents, and a 300-label pilot overestimated the per-label cost about 2×.
- `review.md`: Put known issues into `--focus` as "already handled: …, ignore"; listed as things to check, they come back as findings (2 of 4 on 2026-10-13).
- `review.md`: For heuristic code (parsers, scanners, warnings), give real-data frequencies and a stopping rule ("forms that never occur in real input are low"): two reviews of a shell parser each listed 5–6 rarer forms.
- `review.md`: In the field this found two gaps the review did not list.
- `review.md`: Before a fix brief prescribes a helper or option, read its docstring for defaults and clipping, and let the delegate quote the value it prints: a prescribed sentence called a helper's -120 dB floor the resampler's (2026-11-01).
- `review.md`: Field incident: docs said ≤1 request/s while code paced 0.1 s apart.
- `review.md`: For data releases, diff old and new output and check every changed headline value against a source: gates passed on two builds that each carried two false-PD flips.
- `sessions.md`: From 2026-10-13 to 10-26 Codex 7d and Cursor Auto mostly reset unused while Claude 7d ran at 97–99% used on Pro; on Max (since 2026-10-26) Claude may no longer be the scarcest pool.
- `sessions.md`: Field result: one reply settled four design questions.
- `sessions.md`: Four sessions in a row (2026-10-10) ran 3–10 items each up to ~280k; clearing at those boundaries would have saved about 18–33% of each.
- `sessions.md`: Three sessions on 2026-10-11 started from a handoff and stopped at the next decision point: 18–21k cost units per call, against 24–29k for the sprawling ones and 67k for the 13-hour marathon.
- `templates/implement.md`: Three rounds of injected tests missed a header-case bug.
- `templates/research.md`: Scratch outside `.delegate/` flooded the exit packet once: 1016 files, +18.3M lines.
- `templates/research.md`: A 40 KB fact sheet for a 1,000-word note was read in full (~10k tokens); ~15 KB with more sections on request would have done. For public writing, a second count per headline number and a privacy-flags section let the note go out in one pass (2026-10-12).

## 2026-11-04: one session, one project

Closed with `/field-report`; folded in on 2026-11-04. It started inside the preregistration's confirmatory window, so the section first carried lessons only. Mode: claude-only. Numbers from `delegate cost --session <id>`, added on 2026-11-22, after the freeze; Claude 7d is the share left at report time, on Max. A second 11-04 report (a3f58c58, orchestrator) was written 29 minutes before this fold-in and missed by it and by the later ones, which list only reports newer than the last fold-in commit; its row is below, and its lessons were folded in on [2026-12-23](#2026-12-23-two-late-reports).

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---:|
| 72a7c485, camat_v2: referee-style review of a paper draft by Claude alone (claude-only) | none | 26 | 256k | 1.40M | 53.8k | none | 79 |
| a3f58c58, a paper project: revision plan drafted, stopped before its reassessment | none | 19 | 168k | 0.83M | 43.5k | none | 74 |

- **A control session's notice never reached the user.** The hook asked for one line saying delegation was off, and that line stayed in a thinking block, so a user who had asked for a review by outside models learned it had not run only when the findings arrived. `CONTROL_LINE` now asks for a text message before the first tool call that names what won't run, a picker between working alone and Claude subagents on any Claude model, and the reason again at the close. Neither agent picked a notice alone. Codex also wanted a "stop and run it in another session" option and Cursor didn't; the user left it out, since `/clear` redraws at 70/15/15 and so can't promise delegation, and the option would draw work out of the control arm selectively. `DENY_REASON` stays as it was, because vanilla sessions read it too. The session rules now say a status line is a text message.
- **A truncated line became a finding.** `cut -c` dropped the end of a long line, which held the qualifier, and the finding built on it stood until a memory file contradicted it. The session rules now say a claim needs its whole line, and `rules/reference.md` has the tip.
- **Source checks piled up in the main context.** `rules/reference.md` now sends probes and fetches to a subagent past ~120k in a verification-heavy item.
- **`delegate report` hid late input.** Picker answers were missing from "Context at typed prompts", so a session answered near its end read as if the user last spoke at its start. They now appear tagged `(picker)`.
- **Not adopted.** Auto-running the cwd guard's wrapped form (a third report; it would still need an `allow`, which skips the permission prompt).

## 2026-11-05 to 11-06: eight sessions, five projects

Each has a `/field-report`; folded in on 2026-11-10, the first batch under the weekly fold-in rules in CLAUDE.md. All eight started inside the preregistration's confirmatory window, so the section first carried lessons only. Modes: 7 orchestrator, 1 claude-only. Numbers from `delegate cost --session <id>`, added on 2026-11-22, after the freeze; Claude 7d is the share left at report time, on Max. 809928b4 ran on after its report (19 calls then). Lessons from a single report wait in the list below.

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---:|
| 802739f7, a paper project: a plan check adjudicated, final revision plan | Codex build (the plan), Cursor review | 40 | 267k | 1.79M | 44.8k | none | 71 |
| e7397fff, camat_v2: sounding-pitch resolver built, two regressions fixed, PR | Codex build, Cursor review | 50 | 243k | 1.83M | 36.6k | none | 61 |
| 64d45ffe, audiospylt: a held-frame sound added after an author review, commit | none | 23 | 98k | 0.56M | 24.3k | 624 min (13.5%) | 61 |
| e01561dd, camat_v2: PR merged, a sharp-facsimile fix ported | Cursor build, Codex review | 46 | 196k | 1.37M | 29.9k | none | 60 |
| c7aec424, a paper project: two-vendor review of a stream fix, repairs, reruns | 2 × `review --working-tree` (both vendors) | 50 | 176k | 1.27M | 25.5k | none | 59 |
| b7c92b79, ddt_1_vol_11: bracketed signs counted over 181 pages | Codex triage and Cursor blind read (both discarded), `ask` (Cursor) | 64 | 221k | 1.85M | 29.0k | none | 57 |
| 809928b4, eu-pd-composers: the mode draw traced, handed over to a forced session (claude-only) | none | 36 | 129k | 0.77M | 21.3k | none | 57 |
| ab7c82cd, a paper project: two design questions settled | 2 × `review --working-tree` (Codex; Cursor on the first), 2 × `ask --agent both` | 42 | 189k | 1.31M | 31.2k | none | 57 |

- **A launch or a background wait above ~120k is a handoff point.** Four sessions reached a delegate launch or a wait on background jobs above ~120k, and a fifth waited the same way on the author's input. The rules marked only waits over an hour, and the turn after any wait rewrites the whole context. `rules/hygiene.md` now makes either one a handoff point, however short. Two inline sentences that `rules/reference.md` already holds were cut to keep the inline budget.
- **Picker numbers that nobody measured.** Five sessions put an unmeasured figure into a picker: a context size not taken from the tool, a fresh-session start (the context guard's constant "~35k", against 47.5k–48.3k measured in that project), a cost ceiling from the session's own estimate, a scope copied from a candidate text, and a gross rather than net saving from `/clear`. The rule already existed, so the one figure the tooling supplied is now measured: `fresh_start.py` takes the median first-call context of the 5 newest other sessions in the transcript folder, the context guard quotes it, and `delegate cost --session` prints it (52,442 in this repo on 2026-11-10).
- **Review findings stayed outside the packet.** Three sessions re-read `last-message.md` for the findings, two after guessing a `review*.md` glob. Review packets now list up to 5 findings, high first, and count the rest.
- **Green gates passed regressions in moved and ported code.** A Cursor APPROVE with no findings passed a port in which the orchestrator's base-against-build probes found 2 regressions. In another session a green verify passed a stretched PDF page, found by reading the diff, and a retry loop, found by Codex's review. `reference/review.md` now says to run the same adversarial inputs on base and build for moved or ported code and to give each departure the delegate lists one targeted read or probe; an APPROVE doesn't replace that pass.
- **Checkers blind to the failure mode.** Three sessions' checkers missed what went wrong, each in a different way: the corpus lacked the construct; the failure path never ran and the defect sat upstream of the compared output; a control ran on another file. `reference/briefs.md` now asks, before launch, for the failure modes the change risks and a planted case for each; a checker for a target that doesn't exist yet takes its control on the target's previous version.
- **Handoffs over ~10 KB.** Three handoffs ran 9.6–11.0 KB, one with a stale second next-step section. `/next` now gives the size of a handoff over 10 KB and cuts superseded sections first when it refreshes it.
- **Three tool bugs, fixed from one report each.** The verify-log failure check read `signs 10 errors 0` as a failure: its pattern matched `10 errors`, whose 10 is the value of the label before it. `delegate report --session` called quota read at report time "at the end"; from 11 minutes on it now says how long after the last call it was read. `delegate ask` missed a pick written as a bare bold letter, and now reads question-numbered picks too.
- **Reviews and builds.** Two Cursor Auto APPROVEs missed real defects (the 2 regressions above, and a medium bug in another session); a third Cursor Auto review found a real issue. Codex reviews found the retry loop above and 3 real findings in another session. Delegated builds took one round each, two by Codex Sol and one by Cursor Auto.
- **Not adopted.** Known limits of the fixes, kept by decision: two picks on one line (`Q1 Pick: A. Q2 Pick: B`) come back as one, a capitalised `Failures: 1` gives no failure line, and a lag of 10 min 59 s rounds down to 10 and keeps "at the end". The label-first count also flags a data summary such as `errors 1`: one summary line, in 2 of the 250 verify logs on this machine that exited 0.

## 2026-11-11: one session, one project

Closed with `/field-report`; folded in on 2026-11-18, the only field report since the last fold-in. It started inside the preregistration's confirmatory window, so the section first carried lessons only. Mode: claude-only. Numbers from `delegate cost --session <id>`, added on 2026-11-22, after the freeze; Claude 7d is the share left at report time, on Max. Its 3 Claude subagents sit outside the main-thread columns: 206 calls and 5.59M cost units, 86% of the session. The report's hand sum of ~11.2M counted every subagent transcript line (10.29M); `cost --session` counts each `message.id` once. Lessons it alone raised wait in the list below.

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---:|
| 2585024c, a paper project: protocol-to-code crosswalk by 3 Claude subagents (claude-only) | none | 40 | 147k | 0.93M | 23.2k | none | 67 |

- **Subagent cost was out of sight.** The session ran Claude subagents for one item, and its report skeleton showed main-thread figures only: `summarise_session` keeps its historical fields main-only, and nothing printed the rest, so the report's author had to sum the subagent transcripts by hand. `delegate cost --session` now prints a `subagents:` line (transcripts, calls, tokens, peak context, cost units, the ratio to the main thread and the share of the session), the skeleton adds a `Subagents` line to its session paragraph, and the `token_usage.jsonl` row gets a `subagents` object. The main-only fields are unchanged. On a session of this repo with 12 subagent transcripts, the main thread held 247,107 of 13,559,192 cost units (1.8%).
- **Pickers worded in internals.** A picker phrased in the reader's internals came back as "why does it matter?", and the re-ask that led with the consequence was answered at once. With the 2026-10-17 report (a hosting picker came back as a question about how others host) and three pickers in a row in a 2026-11-07 session of this repo, this is now a Decisions tip in `rules/reference.md`: lead with what changes for the user against what runs today.

## 2026-12-23: two late reports

Two reports were written before a fold-in's commit but not read by it, and every later fold-in listed only reports newer than the last such commit: a3f58c58 (2026-11-04; its row has been in since 2026-11-22) and f4a60ac1 (2026-10-26, found by matching session ids). The fold-in rule in `CLAUDE.md` now matches ids. Numbers from `delegate cost --session <id>`. Claude 7d is the share left at report time, on Max.

| session | delegates | calls | context at end | cost units | units per call | idle rebuild | Claude 7d |
|---|---|---:|---:|---:|---:|---|---:|
| f4a60ac1, ddt_1_vol_11: live viewer check, then a lint script (orchestrator) | none | 51 | 148k | 1.04M | 20.3k | none | 99 |

- **Own output filled the context.** a3f58c58 kept its reads small and still passed 120k before its main write. Output was 57% of its context growth, and 56% in 802739f7, whose report says the same. `rules/reference.md` now says to count planned writes when placing a boundary.
- **Slice rewrites drop lines.** f4a60ac1 lost a heading from its handoff, and 2585024c a binding decision. The tip moved from the waiting list into `rules/reference.md`.
- **An input outside the repo with no rebuild command.** a3f58c58's report flagged the file, and 802739f7 found it gone from `/tmp`. Now a tip in `rules/reference.md`.
- **To mechanise: handoffs that point at things that don't work.** Four reports: a venv in a per-session scratchpad (2026-10-19), a gate on data that had been removed (10-30), a script that didn't parse (11-04) and a README that doesn't exist (11-05). The rule that commands run as written exists, and two of the reports ask for the same check, so `delegate handoff-check` (paths named in `HANDOFF.md` exist, scripts parse) is no longer "not adopted". Built 2026-12-24: `/next` runs it at the start and after the refresh. It catches the scratchpad path, the script that doesn't parse and, when a command reads it, the missing file; a missing file named in prose is only listed.
- **Left for the adherence measure: status lines.** a3f58c58 went 11 minutes and 23 tool calls without text, and three 2026-10 reports record misses too. Whether the rule gets a hook or goes is decided there.

## Waiting for a second report

Lessons from a single field report, kept until a second report repeats one (fold-in rules in CLAUDE.md); a repeat moves it into the rules, a topic file or a template.

From the reports of 2026-11-05 to 11-06 (folded in 2026-11-10):

- Briefs: a clause that justifies dropping code ("X only does Y") is a behaviour claim and gets a test row.
- Briefs: a port brief quotes every hunk of the proven diff that touches the behaviour; a paraphrase invites reinvention.
- Briefs: grep each banned phrase of a content checker against the sources the delegate must preserve; one list hit the binding wording.
- Briefs: for visual reads, "read by eye; don't write detectors" (Cursor Auto took 24 min on 76 crops; on a different task Codex took 3 min 55 s on 12 sheets).
- Reviews: run a parse or compile check before a review and write the brief from `--stat`; "parse or execute what you can" as a standard brief line; a known defect left out of the brief serves as a positive control.
- Checks: when a re-measure disagrees with a recorded number, find out why before editing the record.
- Checks: a check of a text against a report is "matches the report", not a pass on the claim.
- Checks: a resource bar taken from another job is a guess; a waiter gets a fallback that asks.
- Checks: a precondition goes in front of the write as a failing test, not as a printed count.
- Checks: a to-do taken from a candidate text gets its cheap reproduction before the picker that agrees to it.
- Second opinions: the `ask` format adds "check cost and worst-case numbers against tracked files; list the numbers you took as given"; a new analysis script gets a one-vendor review before the picker.
- Git: a git option in the decision picker names its paths and conditions (from what worked).
- Shell: `pgrep -f name` matches its own shell, so use `pgrep -f '[n]ame'`; a server started with `( … & )` was gone, so start it in the background and check it with `curl` or `kill -0`.
- `/next`: a `needs: author input` mark on a handoff step.
- CLI: `launch --collect DIR`, with cleanup accepting byte-identical copies and a `collected` state; `apply` names the `--link` excludes and says cleanup restores them; `apply --check` lists added files that were untracked or outside the owned list; working-tree reviews remove their own worktree; `delegate report` counts findings per vendor.
- Experiment: the mode override is hard to find, the control picker has no "needs delegation" option, and the environment variable sticks. Covered until the close by the 2026-11-09 decision (no in-session switch) and the 2026-11-08 crossover amendment.

From the report of 2026-11-11 (folded in 2026-11-18):

- Subagents in place of a delegate: the picker quotes an estimated cost per option; each subagent brief carries the reads rule (outline, `grep -n`, line ranges) and a stop point near ~150k context, and names the model, so a later report can compare accuracy. Three read-only crosswalk subagents each read raw code past 200k context.
- Subagents: copy check scripts a subagent wrote in its scratchpad into a kept folder before they can vanish (from what worked).
- Handoffs: ~10 KB is a soft limit, so don't spend calls trimming a few percent over it.

From the two late reports (folded in 2026-12-23):

- Checks: after copying or transforming a script into the repo, run it, or at least parse it, before a plan or handoff cites it. A `sed` on the way in left an unterminated string in a kept probe. Probes that take their paths as arguments can be kept with a plain `cp`.
- CLI: `cost --session` splits context growth into own output and the rest.
- Shell: zsh reads `$t[ >/]` as an array subscript ("bad math expression", reproduced 2026-12-23); write `${t}[`.
- Headless browser: a loading placeholder counts as text, so wait for the real content; a `goto` that changes only the `#hash` doesn't reload the page, so open a fresh one per route.
- Checks: before writing a lint, tally the elements, attributes and value strings it will meet; tune a noisy check on 7–10 sampled rows while asserting that the known hits stay in.

## Still open

- Re-measure on the next long session with `delegate cost --session latest`.
- Picker replies still bypass the context guard's idle hold. Attention notices may shorten the wait; re-measure picker idle rebuilds as sessions accumulate.
- Orchestrator effort: measured above ([lever 4](cost-analysis.md#4-keep-heavy-reading-and-scripting-out-of-the-main-context-about-4-measured-more-possible)), keep xhigh. For proof, run one routine work item at `high` and compare its thinking tokens and rounds against an xhigh item.
