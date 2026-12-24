# claude-orchestrator

User-level Claude Code skills for running Claude as orchestrator with Codex CLI and Cursor's headless agent as workers. Two skills: `delegate`, and `field-report`, a thin wrapper around `delegate report`. README.md covers why the repo exists, what it achieved and how to install it. `skills/*/SKILL.md` is the text other sessions load. Versions are in CHANGELOG.md (SemVer 0.x, first tag v0.1.0).

**This checkout is live.** `~/.claude/skills/delegate` is a symlink into `skills/delegate/`, so every edit here immediately changes how delegation behaves in every project on this machine. Don't leave the scripts broken between edits.

## Layout

- `skills/delegate/reference/`: workflow topics read on demand from the short `skills/delegate/SKILL.md` core (commands, sessions, briefs, quota, launch, review and agents).
- `skills/delegate/scripts/delegate`: argparse entry point (no `.py` extension), dispatching to:
  - `quota.py`: pools from `codex app-server`, `claude -p /usage` and, when opted in, `cursor-agent`'s interactive `/usage` screen
  - `monitor.py`: closed-window unused share (`quota --unused`) and per-job pool costs / rounds left
  - `ratings.py`: Artificial Analysis free API only; key from `ARTIFICIAL_ANALYSIS_API_KEY` or `~/.config/claude-orchestrator/aa-api-key` (`XDG_CONFIG_HOME` respected), cached 24h
  - `route.py`: per-task score = ratings × weights × quota; quota only without a key or usable ratings cache
  - `runs.py`: worktree/launch/followup/review/verify/status/wait/diff/apply/cleanup, `meta.json`, environment scrubbing
  - `checks.py`: launch warnings (a `--verify` pipe that masks the exit code, brief paths outside the worktree) and the failure-line check on verify logs that exited 0
  - `cost.py`, `ask.py`, `report.py`: session and run-log cost, read-only questions, field-report skeletons and JSONL rows
  - `fresh_start.py`: median first-call context of the 5 newest other sessions in a transcript folder; shared by `hooks/context-guard.py` (via importlib) and `cost --session`
  - `rate.py`: `delegate rate`, the blinded item rater (rubric v2), and the item columns of `cost --by-mode`
  - `prereg.py`: `delegate prereg`, counts-only progress and frozen confirmatory analysis, with the early-look guard
  - `blinding.py`: arm-guess calls for the preregistration blinding check (`prereg --prepare`)
  - `calibrate.py`: `cost --calibrate`, pool points per USD and per token class from pairs of quota readings; `--save` writes the dated rates that `cost --by-mode` estimates Claude pool points with
  - `handoff.py`: `delegate handoff-check`, dead paths in a handoff (`fail` = a command would break, exit 1; `check` = listed only); reads files, runs nothing but `git` listings
  - `catalog.py`: load `catalog.json`, merge optional personal `catalog.local.json` (JSON Merge Patch + delegates-by-id)
- `skills/delegate/scripts/catalog.json`: shipped delegates, pools, task weights, `min_quota_pct`, subagent penalty (personal tuning goes in `catalog.local.json`).
- `install.sh`: links or copies skills into `~/.claude/skills` and `commands/next.md` into `~/.claude/commands`; `--uninstall` removes this product's registrations, imports, links and timer units and backs up recorded copies; `--check` checks prerequisites and the private-name deny list; `--hooks` registers `hooks/context-guard.py` and `hooks/secret-guard.py`; `--attention` registers `hooks/attention.py` for Cursor/KDE desktop alerts; `--git-hook=DIR` links `secret-guard.py` as that repo's git pre-commit and pre-push hooks; `--rules` imports `rules/orchestrator.md` into the user-level `CLAUDE.md`, unless session-mode is registered; `--experiment` registers `hooks/session-mode.py`, removes that import and installs the systemd user timer for hourly default `delegate rate` (stdout discarded, stderr kept); `--timer` installs the one for `delegate quota --snapshot --if-active` (test both with a scratch `XDG_CONFIG_HOME` and a fake `systemctl`).
- `hooks/context-guard.py`: a UserPromptSubmit hook. From about 120k context tokens, it asks Claude to hand off before starting a new work item. After 60 min idle at 100k+ context, the prompt cache has expired, so it holds the first typed prompt once and suggests `/clear`. Tested in `tests/test_context_guard.py`.
- `hooks/attention.py`: optional Stop, PreToolUse (AskUserQuestion) and permission/elicitation Notification hook. Marks the matching Cursor window in KDE Plasma; handoffs and picker/permission fallbacks use `notify-send`. Skips pending background tasks, recursive Stop and headless SDK runs; `ATTENTION_DISABLE=1` turns it off. Tested with isolated fake desktop tools in `tests/test_attention.py`.
- `hooks/secret-guard.py`: PreToolUse (Bash), git pre-commit/pre-push and `--check`. Catches API tokens, private keys, home paths, key/env files, deny-listed private names and added working files at commit/push time; also denies a sticking `cd`/`pushd` into a project subdirectory, notices a drifted shell `cwd`, and asks before `delegate launch --unsandboxed` or a `followup` of such a run (`SANDBOX_GUARD_DISABLE=1` turns that off). Tested in `tests/test_secret_guard.py`.
- `commands/next.md`: `/next`, "continue from HANDOFF.md" after `/clear` (a command can't run `/clear`, tested 2026-10-13). Runs `delegate handoff-check` at the start and after the end-of-item refresh.
- `rules/hygiene.md` (every session) and `rules/delegation.md` (when to delegate): short rules; `rules/orchestrator.md` imports both. SKILL.md only reaches sessions that invoke the skill, and the sessions that sprawl often don't.
- `skills/field-report/SKILL.md`: `/field-report [topic]` from any project; calls `delegate report`, then Claude writes the narrative.
- `docs/`:
  - `cost-analysis.md`: the frozen 2026-10-09 baseline and the eight levers;
  - `field-results.md`: append-only per-session measurements, the public evidence for the README's numbers;
  - `preregistration.md`: the control-session experiment's analysis rules, frozen by its first commit; later changes go under Amendments with a date and a reason;
  - `verified-behaviour.md`: dated facts tested live;
  - `auto-field-reports.md`: the design for automatic field reports (2026-10-26) and its two failed trials; shelved 2026-10-27;
  - `related-projects.md`: survey of similar tools.
- `feedback/`: field reports from real use (Markdown plus `token_usage.jsonl` and `runs.jsonl`). **Gitignored since 0.1.0**, so it exists only in this checkout (Nextcloud syncs it). Read it before changing the workflow. `HANDOFF.md` is gitignored too.

## Checking a change

```bash
python3 -m unittest discover -s tests   # fake agents, no quota; TMPDIR outside the checkout
bash -n install.sh
```

- **What the tests cover:**
  - `tests/_env.py` isolates every `unittest` run (temp `HOME`/XDG, agent stubs, closed proxies, in-process network guard); every `test*.py` must `import _env` first, and `test_hermetic_env.py` guards that plus planted leak/network controls.
  - `tests/test_lifecycle.py` drives launch, the exit packet, followup, review, status, diff, apply, the run log and cleanup, using the fake `codex`/`cursor-agent` in `tests/fake_agents/`.
  - `test_route.py`, `test_cost.py`, `test_calibrate.py`, `test_ask.py` and `test_monitor.py` cover routing preferences, cost accounting, pool calibration, `ask`, and quota windows / per-job costs.
- **Real-data checks** (read-only, maintainer's machine only):
  - `delegate status <run>` against the old records in `~/.cache/claude-delegate/runs/PublicDomainSheetMusicFinder/`;
  - `delegate cost --session 762dc86f` must print 389 calls and cache_read 174,522,404. The session was resumed for 3 calls after the 2026-10-09 analysis, so older docs quote 386.
- **Keep TMPDIR outside this checkout.** Nextcloud syncs `.delegate/tmp/` and flagged 912 test files there as having invalid modification times (2026-10-13).
- **Real agent runs spend quota.** Use a throwaway repo in the scratchpad.
- **Installer:** test it against `CLAUDE_CONFIG_DIR=<scratch>`, never the real `~/.claude`.
- **Docs:** after a behaviour change, update the matching topic in `skills/delegate/reference/` (or the SKILL.md core for always-needed rules), plus `docs/verified-behaviour.md` with the date when the fact was tested live, plus a line under `[Unreleased]` in CHANGELOG.md.

## Rules that must not regress

- **Never pass `--force` to `cursor-agent`.** It silently disables `--sandbox enabled` (tested 2026-10-09). Only `--unsandboxed` adds it, and that flag needs the user's OK.
- **Cursor defaults to `--model auto`**, which is the user's preference: Auto pool, SpaceX in-house models. Named Grok and Composer bill "Cursor Models", which shares the Auto pool; other named models bill premium.
- **Delegates never commit, and nothing auto-commits.** `apply` puts the patch into the main tree uncommitted. `cleanup` refuses unapplied worktree or branch changes and failed comparisons; `--force` discards them.
- **Reviews are read-only and use the other vendor by default.** Cursor `--mode ask` runs `ls` but rejects `git show` and compound commands (2026-11-04) and can't be relied on to run `git diff`, so the diff goes in as `wt/.delegate/review-N.patch`.
- **Delegates get a scrubbed environment:** no Cursor AppImage `LD_LIBRARY_PATH` or `/tmp/.mount_*` PATH entries, no `VSCODE_*`/`CURSOR_*`/`CLAUDE_CODE_*`, no foreign venvs. Claude Code here runs inside Cursor and inherits all of these.
- **Stdlib-only Python 3.9+**, so a fresh machine needs nothing beyond `install.sh`.

## Environment notes

- **Shell:** the Bash tool runs zsh, although the user's terminal is fish. In zsh, `$args` doesn't word-split and a bare `====` is expanded as `=cmd`.
- **Nextcloud:** the maintainer's checkout lives in Nextcloud, so `.git` syncs too. On each other machine, use either the synced folder or a `gh repo clone`, never both.
- **Git:** remote `egorpol/claude-orchestrator` was public from 2026-10-13 and private from 2026-11-07; on 2026-11-20 it was deleted and recreated from the rewritten history (old commits no longer served) and made public again. Commit messages are imperative, e.g. "Add review, followup and verify rounds; …". Commit and push only when asked.

## Field reports, releases, open items

- **Folding in field reports:** once a week, list the reports whose session id isn't in `docs/field-results.md` (command below). Don't go by date: a report written while a fold-in was under way is older than its commit, and two were missed that way until 2026-12-23. Add a report's row and its lessons in the same fold-in. For each lesson:
  - a new tip needs 2+ reports. A rule for every session goes into `rules/hygiene.md`, or into `rules/delegation.md` if it is about delegating; delegate workflow goes into the matching topic file in `skills/delegate/reference/` or `templates/`;
  - a lesson from one report waits in the dated list in `docs/field-results.md` until a second report repeats it;
  - a rule that already exists and is broken in 2+ reports gets mechanised (a hook, a CLI check or a printed figure), not reworded;
  - a CLI or hook bug becomes a fix plus a test, from one report.

  ```bash
  # prints id and path; the 2026-10-09 identity report has no id and is in as 4994250f
  for f in feedback/20*.md; do id=$(grep -oE 'session[^`]{0,30}`[0-9a-f]{8}' "$f" | head -1 | tail -c 9); grep -q "${id:-no-id}" docs/field-results.md || echo "${id:-no-id} $f"; done
  ```

  Adherence to the rules is measured once after the experiment's freeze, on orchestrator sessions only; a rule that isn't followed is then dropped or mechanised (picked 2026-11-10).

  Append a dated section with the sessions' numbers to `docs/field-results.md`, with `delegate cost --session <id>` as the source, and refresh the overview table there; sessions that started inside the experiment's confirmatory window get lessons only, and their numbers wait for the freeze (no by-arm look). If a headline number in README changes, re-check it against that table. Reports name other projects' private details; carry lessons over, not quotes.
- **Releases:** move `[Unreleased]` to `## [X.Y.Z] - date` and update the compare links. The tag (`git tag -a vX.Y.Z`) and the push are outward steps, so bundle them into the end-of-item approval.
- **Open items:** README's Roadmap lists them, and `HANDOFF.md` (local) has the next step.
