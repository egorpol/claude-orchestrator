import _env  # noqa: F401
import argparse
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock
import warnings


SCRIPTS = Path(__file__).resolve().parents[1] / "skills/delegate/scripts"
sys.path.insert(0, str(SCRIPTS))

import handoff


class TestHandoff(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "project"
        self.root.mkdir()
        self.file = self.root / "HANDOFF.md"

    def write(self, name, content=""):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")
        return path

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], check=True,
                              capture_output=True)

    def cli(self, *args, cwd=None, timeout=5):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / "delegate"), "handoff-check", *args],
            cwd=cwd or self.root, capture_output=True, text=True, timeout=timeout,
        )

    def check(self, doc):
        return handoff._check(doc, handoff.Project(self.file.parent))

    def assertFindings(self, doc, *expected, confirmed=None):
        count, findings = self.check(doc)
        self.assertEqual(findings, [dict(line=line, level=level, kind=kind, path=path)
                                    for line, level, kind, path in expected])
        if confirmed is not None:
            self.assertEqual(count, confirmed)

    def test_only_code_and_link_targets_are_read(self):
        self.write("docs/guide.md")
        self.assertFindings(
            "Plain docs/plain.md. [docs/label.md](docs/guide.md#start)\n"
            "See ``docs/span.md:3-9`` and [plan](docs/link.md#later \"Title\").\n"
            "[URL](https://example.test/docs/a.md) [anchor](#part)\n"
            "An unclosed `docs/ignored.md\n",
            (2, "check", "missing", "docs/span.md"),
            (2, "check", "missing", "docs/link.md"),
            confirmed=1,
        )

    def test_tilde_indented_fences_and_matching_close(self):
        self.assertFindings(
            "  ~~~~bash\n"
            "cat work/gone.md\n"
            "  ~~~\n"
            "cat work/still-in-fence.md\n"
            "  ~~~~~\n"
            "    ```python\n"
            "p = 'work/not-written.md'\n"
            "    ```\n"
            "work/ignored.md",
            (2, "fail", "missing", "work/gone.md"),
            (4, "fail", "missing", "work/still-in-fence.md"),
            (7, "check", "missing", "work/not-written.md"),
        )

    def test_fence_tags_and_console_prompt(self):
        for shell in ("", "sh", "bash", "zsh", "fish", "shell", "console", "BASH opts"):
            with self.subTest(tag=shell):
                self.assertFindings(f"```{shell}\n$ cat a/missing.txt\n"
                                    "$ mkdir a/new.md\n```",
                                    (2, "fail", "missing", "a/missing.txt"),
                                    (3, "check", "missing", "a/new.md"))
        for prose in ("json", "python", "text", "diff", "inline", "link"):
            with self.subTest(tag=prose):
                body = '{"path":"a/missing.txt"}' if prose == "json" else "cat a/missing.txt"
                self.assertFindings(f"```{prose}\n{body}\n```",
                                    (2, "check", "missing", "a/missing.txt"))
        self.assertFindings('```json\n"path" may be a/missing.txt\n```',
                            (2, "check", "missing", "a/missing.txt"))

    def test_inline_command_classification(self):
        self.write("tools/bin")
        self.assertFindings(
            "`python3 a/gone.py` `node a/gone.js` `(tools/bin a/gone.txt)`\n"
            "`python3.9 a/versioned.py` `( FOO=one BAR=two python a/wrapped.py )`\n"
            "`a/alone.txt` `remember a/later.txt` `python`",
            (1, "fail", "missing", "a/gone.py"),
            (1, "fail", "missing", "a/gone.js"),
            (1, "fail", "missing", "a/gone.txt"),
            (2, "fail", "missing", "a/versioned.py"),
            (2, "fail", "missing", "a/wrapped.py"),
            (3, "check", "missing", "a/alone.txt"),
            (3, "check", "missing", "a/later.txt"),
        )

    def test_redirection_negative_tests_and_command_boundaries(self):
        self.write("out/present.log")
        self.assertFindings(
            "```sh\n"
            "cat <out/input.log >out/new.log 2>>out/error.log && cat out/present.log\n"
            "test ! -e out/missing.log && [ ! -f out/missing.log ] || [ ! -d out/missing.log ]\n"
            "test -e out/required.log && [ -f out/other.log ] # out/comment.log\n"
            "```",
            (2, "fail", "missing", "out/input.log"),
            (4, "fail", "missing", "out/required.log"),
            (4, "fail", "missing", "out/other.log"),
            confirmed=1,
        )

    def test_creation_arguments_are_checks(self):
        self.write("out/keep")
        self.assertFindings(
            "`mkdir out/cache && touch out/log.txt; git clone ./out out/clone; "
            "git worktree add out/worktree; cat out/required.log`",
            (1, "fail", "missing", "out/required.log"),
            (1, "check", "missing", "out/cache"),
            (1, "check", "missing", "out/log.txt"),
            (1, "check", "missing", "out/clone"),
            (1, "check", "missing", "out/worktree"),
            confirmed=1,
        )

    def test_existing_and_absent_session_paths(self):
        scratch = tempfile.TemporaryDirectory(prefix="claude-handoff-test-", dir="/tmp")
        self.addCleanup(scratch.cleanup)
        present = Path(scratch.name) / "venv/bin/python"
        present.parent.mkdir(parents=True)
        present.touch()
        absent = present.with_name("pip")
        self.assertFindings(
            f"`{present}` `{absent}` `{scratch.name}` `/tmp`",
            (1, "fail", "scratchpad", str(present)),
            (1, "fail", "scratchpad", str(absent)),
            (1, "fail", "scratchpad", scratch.name),
            confirmed=0,
        )

    def test_python_uses_bytes_and_suppresses_warnings(self):
        self.write("src/valid.py", b"# coding: latin-1\nx = '\xe9'\n")
        self.write("src/warning.py", r"x = '\q'" + "\n")
        self.write("src/broken.py", "def unfinished(:\n")
        self.write("src/bad-bytes.py", b"\x00")
        self.write("src/broken.txt", "def unfinished(:\n")
        with warnings.catch_warnings(record=True) as seen:
            warnings.simplefilter("always")
            self.assertFindings(
                "`src/valid.py` `src/warning.py` `src/broken.py:12` "
                "`src/bad-bytes.py::test_import` `src/broken.txt`",
                (1, "fail", "syntax", "src/broken.py"),
                (1, "fail", "syntax", "src/bad-bytes.py"),
                confirmed=3,
            )
        self.assertEqual(seen, [])
        with mock.patch.object(handoff.ast, "parse", side_effect=ValueError("invalid source")):
            self.assertFindings("`src/valid.py`", (1, "fail", "syntax", "src/valid.py"))

    def test_bare_and_partial_python_need_a_unique_suffix(self):
        self.write("one/reference/probe.py", "x = (\n")
        self.write("one/reference/shared.py", "x = (\n")
        self.write("two/reference/shared.py", "x = 1\n")
        self.assertFindings(
            "`probe.py` `reference/probe.py:4` `reference/shared.py` `shared.py`",
            (1, "fail", "syntax", "probe.py"),
            (1, "fail", "syntax", "reference/probe.py"),
            confirmed=2,
        )

    def test_root_then_handoff_folder(self):
        self.git("init", "-q")
        self.write("src/preferred.py", "x = 1\n")
        self.write("notes/src/preferred.py", "x = (\n")
        self.write("notes/src/local.txt")
        file = self.write("notes/handoff-note.md", "`src/preferred.py` `src/local.txt`")
        result = self.cli(str(file), "--json", cwd=file.parent)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout),
                         dict(file=str(file), root=str(self.root), confirmed=2, findings=[]))

    def test_suffix_matches_whole_components_and_directories_without_git(self):
        self.write("skills/delegate/reference/quota.md")
        self.write("skills/delegate/reference/assets/keep")
        self.assertFindings(
            "`reference/quota.md:11` `reference/assets/` `erence/quota.md` "
            "`lone.py` `skill-backups/`",
            (1, "check", "missing", "erence/quota.md"),
            confirmed=2,
        )
        self.assertEqual(handoff.Project(self.root).root, self.root)

    def test_git_lists_tracked_ignored_and_unusual_names(self):
        self.git("init", "-q")
        self.write(".gitignore", "data/\n")
        self.write("data/reference/report with space.md")
        self.write("data/reference/report\nwith newline.md")
        self.write("data/reference/" + os.fsdecode(b"raw-\xff.py"), "x = (\n")
        self.write("deep/docs/kept.md")
        self.write("deep/docs/removed.md")
        self.git("add", "deep")
        (self.root / "deep/docs/removed.md").unlink()
        self.assertFindings(
            "[space](<reference/report with space.md>) "
            "[newline](reference/report%0Awith%20newline.md) "
            "[byte](reference/raw-%FF.py)\n"
            "`docs/kept.md` `docs/removed.md`",
            (1, "fail", "syntax", "reference/raw-%FF.py"),
            (2, "check", "missing", "docs/removed.md"),
            confirmed=3,
        )

    def test_shell_and_inline_names_with_spaces(self):
        self.write("data/has space.py", "x = (\n")
        self.assertFindings(
            "`cat 'data/has space.py' data/not\\ here.txt`\n`data/has space.py`",
            (1, "fail", "syntax", "data/has space.py"),
            (2, "fail", "syntax", "data/has space.py"),
        )

    def test_code_and_regex_words_are_silent_unless_the_file_exists(self):
        self.write("docs/is^literal.py", "x = (\n")
        self.write("docs/has(parens).py", "x = (\n")
        self.assertFindings(
            "`bash -c \"cat docs/code.py\"` `python3 -c 'open(\"docs/code.py\")'`\n"
            "`git commit -m 'Fix docs/missing.py handling'`\n"
            "`cat 'docs/a|b.py' 'docs/regex\\.py' docs/no^file.py "
            "'docs/missing(x).py' docs/is^literal.py 'docs/has(parens).py' docs/input.py`\n"
            "```sh\npython3 -c '\ncat docs/multiline.py\n'\n```",
            (3, "fail", "syntax", "docs/is^literal.py"),
            (3, "fail", "syntax", "docs/has(parens).py"),
            (3, "fail", "missing", "docs/input.py"),
        )

    def test_shell_substitutions_stay_opaque_in_quoted_and_unquoted_words(self):
        doc = (
            "`python3 $(pwd)/docs/gone.py docs/input.py`\n"
            "`cat \"$(printf \"%s\" \"docs/nested.py\")/docs/outer.py\" docs/other.py`\n"
            "``cat `pwd`/docs/legacy.py docs/input.py``\n"
            "```sh\ncat $(cat $(pwd)/docs/inner.txt)/docs/dead.py && cat docs/right.py\n```"
        )
        self.assertFindings(
            doc,
            (1, "fail", "missing", "docs/input.py"),
            (2, "fail", "missing", "docs/other.py"),
            (3, "fail", "missing", "docs/input.py"),
            (5, "fail", "missing", "docs/right.py"),
        )
        self.assertEqual(list(handoff._words("cat $(pwd)/docs/dead.py")), [
            ("cat", False, 0), ("$(pwd)/docs/dead.py", False, 0),
        ])

    def test_search_and_edit_patterns_are_silent_and_input_files_are_checked(self):
        self.assertFindings(
            "`grep -A 2 docs/pattern.py docs/input1.py` "
            "`rg -re docs/expression.py docs/input2.py`\n"
            "`sed -i '' docs/edit.py docs/input3.py` "
            "`awk -F : -v key=docs/assignment.py docs/program.py docs/input4.py`\n"
            "`grep -f docs/patterns.txt docs/input5.py` "
            "`rg --regexp=docs/expr.py --glob docs/filter.py docs/input6.py`\n"
            "`rg --type py --ignore-file docs/ignore.txt docs/pattern.py docs/input7.py`",
            (1, "fail", "missing", "docs/input1.py"),
            (1, "fail", "missing", "docs/input2.py"),
            (2, "fail", "missing", "docs/input3.py"),
            (2, "fail", "missing", "docs/input4.py"),
            (3, "fail", "missing", "docs/patterns.txt"),
            (3, "fail", "missing", "docs/input5.py"),
            (3, "fail", "missing", "docs/input6.py"),
            (4, "fail", "missing", "docs/ignore.txt"),
            (4, "fail", "missing", "docs/input7.py"),
        )

    def test_output_options_and_commands_only_check_destinations(self):
        self.write("docs/broken.py", "x = (\n")
        self.assertFindings(
            "`python -o docs/o.json -O=docs/O.json --out-dir docs/out.json "
            "--output-file=docs/output.json --log-format docs/log.json "
            "--destination=docs/dest.json --save-as docs/save.json --brief docs/input.md`\n"
            "`rm docs/obsolete.py docs/broken.py; tee docs/log.txt <docs/stdin.txt`\n"
            "`cp docs/source.md docs/copied.md; mv docs/in.md docs/moved.md; "
            "ln -s docs/start.md docs/linked.md; rsync -av docs/send.md docs/sent.md`",
            (1, "fail", "missing", "docs/input.md"),
            (2, "fail", "missing", "docs/stdin.txt"),
            (3, "fail", "missing", "docs/source.md"),
            (3, "fail", "missing", "docs/in.md"),
            (3, "fail", "missing", "docs/start.md"),
            (3, "fail", "missing", "docs/send.md"),
            (1, "check", "missing", "docs/o.json"),
            (1, "check", "missing", "docs/O.json"),
            (1, "check", "missing", "docs/out.json"),
            (1, "check", "missing", "docs/output.json"),
            (1, "check", "missing", "docs/log.json"),
            (1, "check", "missing", "docs/dest.json"),
            (1, "check", "missing", "docs/save.json"),
            (2, "check", "missing", "docs/obsolete.py"),
            (2, "check", "missing", "docs/log.txt"),
            (3, "check", "missing", "docs/copied.md"),
            (3, "check", "missing", "docs/moved.md"),
            (3, "check", "missing", "docs/linked.md"),
            (3, "check", "missing", "docs/sent.md"),
        )

    def test_wrappers_and_git_preserve_the_underlying_command_class(self):
        self.write("work/patches/here.patch")
        self.assertFindings(
            "`sudo -u root mkdir docs/new.md; command touch docs/touched.md; "
            "env -i SET=value time -p rm docs/removed.md`\n"
            "`git -C work log -- patches/old.patch; sudo git -C work clone . docs/clone.md; "
            "git -C work apply patches/here.patch patches/gone.patch; "
            "git am docs/input.patch; gh pr diff docs/ignored.patch`",
            (2, "fail", "missing", "patches/gone.patch"),
            (2, "fail", "missing", "docs/input.patch"),
            (1, "check", "missing", "docs/new.md"),
            (1, "check", "missing", "docs/touched.md"),
            (1, "check", "missing", "docs/removed.md"),
            (2, "check", "missing", "patches/old.patch"),
            (2, "check", "missing", "docs/clone.md"),
        )
        self.write("patches/root.patch")
        self.assertFindings(
            "`git -C work apply patches/root.patch; cat patches/root.patch`",
            (1, "fail", "missing", "patches/root.patch"),
            confirmed=2,
        )

    def test_cd_scopes_and_suffix_matching(self):
        self.write("work/tools/here.py", "x = 1\n")
        self.write("work/tools/broken.py", "x = (\n")
        self.write("deep/refs/only.md")
        self.assertFindings(
            "`(cd work && cat tools/here.py && cat refs/only.md); cat tools/here.py`\n"
            "```bash\n(cd work\npython tools/broken.py\n)\n"
            "cat tools/here.py\ncd work\ncat tools/here.py\n```\n"
            "`cat refs/only.md`",
            (1, "fail", "missing", "refs/only.md"),
            (4, "fail", "syntax", "tools/broken.py"),
        )
        # A suffix can make a root reference present, but not a reference after cd.
        self.assertFindings("`cd work && python ../work/../missing/input.py`",
                            (1, "fail", "missing", "../work/../missing/input.py"))

    def test_cd_in_a_brace_group_applies_like_a_plain_cd(self):
        self.write("sub/tools/there.py")
        self.write("top/here.py")
        self.assertFindings(
            "`{ cd sub && python3 tools/there.py; }`\n"
            "`{ cd sub && python3 top/here.py; }`\n"
            "`{ cd sub; }; python3 tools/there.py`\n",
            (2, "fail", "missing", "top/here.py"),
        )

    def test_scratchpad_fails_in_every_command_class(self):
        path = "/tmp/claude-1000/s/old"
        self.assertFindings(
            f"`rm -rf {path}`\n`mkdir {path}`\n`git log -- {path}`\n`python3 x.py --out {path}`\n",
            *((line, "fail", "scratchpad", path) for line in range(1, 5)),
        )

    def test_python_optimize_flag_leaves_the_script_an_input(self):
        self.write("docs/bad.py", "x = '\n")
        self.assertFindings(
            "`python3 -O docs/gone.py`\n`python3 -O docs/bad.py`\n"
            "`python3 docs/bad.py -O docs/new.json`\n`wget -O docs/page.html https://example.test/`\n",
            (1, "fail", "missing", "docs/gone.py"),
            (2, "fail", "syntax", "docs/bad.py"),
            (3, "fail", "syntax", "docs/bad.py"),
            (3, "check", "missing", "docs/new.json"),
            (4, "check", "missing", "docs/page.html"),
        )

    def test_unresolved_cd_suppresses_relative_paths_until_scope_is_restored(self):
        self.write("work/existing.txt")
        absolute = self.root / "work/absolute.txt"
        self.assertFindings(
            f"`(cd work/missing && cat work/relative.py {absolute}); cat work/after.py`\n"
            "`cd <CLONE> && cat work/relative.py` `cd $UNKNOWN_DIR && cat work/again.py`\n"
            "`git -C work/missing apply work/in.patch && cat work/after.py`",
            (1, "fail", "missing", "work/missing"),
            (1, "fail", "missing", str(absolute)),
            (1, "fail", "missing", "work/after.py"),
            (3, "fail", "missing", "work/missing"),
            (3, "fail", "missing", "work/after.py"),
        )

    def test_pwd_uses_the_project_root_then_the_cd_folder(self):
        self.git("init", "-q")
        self.write("work/ok.py", "x = 1\n")
        self.write("root.py", "x = 1\n")
        self.file = self.write(
            "notes/HANDOFF.md",
            "`python $PWD/root.py`\n`cd work && python ${PWD}/ok.py && cat $PWD/gone.txt`",
        )
        with mock.patch.dict(os.environ, {"PWD": str(self.root / "notes")}):
            root = self.cli(str(self.file), "--json", cwd=self.root)
            elsewhere = self.cli(str(self.file), "--json", cwd=self.root.parent)
        self.assertEqual(root.returncode, 1, root.stderr)
        self.assertEqual(root.stdout, elsewhere.stdout)
        output = json.loads(root.stdout)
        self.assertEqual(output["confirmed"], 3)
        self.assertEqual(output["findings"], [
            dict(line=2, level="fail", kind="missing", path="$PWD/gone.txt"),
        ])

    def test_heredoc_bodies_are_silent_until_each_delimiter(self):
        self.assertFindings(
            "  ```sh\n"
            "  cat >| out/new.sh <<'FIRST' <<-SECOND\n"
            "  cd missing/folder.md && python docs/one.py\n"
            "  FIRST\n"
            "  \tpython docs/two.py\n"
            "  \tSECOND\n"
            "  python docs/after.py\n"
            "  # cat <<BROKEN\n"
            "  cat docs/later.py\n"
            "  ```",
            (7, "fail", "missing", "docs/after.py"),
            (9, "fail", "missing", "docs/later.py"),
        )

    def test_globs_are_scoped_and_incomplete_walks_are_silent(self):
        external = self.root.parent / "outside"
        external.mkdir()
        (external / "keep.md").touch()
        (self.root / "link").symlink_to(external, target_is_directory=True)
        self.write("out/sub/keep.md")
        self.assertFindings(
            f"`{external}/**/gone.md` `../outside/*.md` `link/**/gone.md` "
            "`/tmp/claude-*` `out/**/*.md` `out/**/no.txt`\n"
            f"`cd {external} && cat ./*.md ./gone*.md`",
            (2, "fail", "missing", "./gone*.md"),
            (1, "check", "missing", "out/**/no.txt"),
            confirmed=3,
        )
        with mock.patch.object(handoff, "_glob_matches", side_effect=AssertionError):
            self.assertFindings(f"`{external}/**/gone.md` `link/**/gone.md`", confirmed=0)
        with mock.patch.object(handoff, "_GLOB_BUDGET", 2):
            self.assertFindings("`out/**/no.txt`", confirmed=0)

    def test_directory_suffix_can_match_an_empty_gitignored_folder(self):
        self.git("init", "-q")
        self.write(".gitignore", "work/\n")
        (self.root / "work/reference/empty").mkdir(parents=True)
        self.write("work/reference/file.txt")
        self.assertFindings(
            "`reference/empty/` `reference/empty` `reference/file.txt/`",
            (1, "check", "missing", "reference/file.txt/"),
            confirmed=2,
        )

    def test_relative_path_shape_extensions_and_dots(self):
        self.write(".delegate/keep")
        self.write("bin/live")
        self.assertFindings(
            "`cat .delegate/gone.sh bin/gone ./explicit docs/gone.md "
            "origin/main and/or 19/19 3/4.5 abc123/def456 sessions.jsonl skill-backups/ bin/live`",
            (1, "fail", "missing", ".delegate/gone.sh"),
            (1, "fail", "missing", "bin/gone"),
            (1, "fail", "missing", "./explicit"),
            (1, "fail", "missing", "docs/gone.md"),
            confirmed=1,
        )

    def test_absolute_routes_and_urls(self):
        abs_path = self.root / "gone/yes.txt"
        unknown_root = "/handoff-check-nonexistent-first-component"
        self.assertFindings(
            f"`{abs_path}` `/next` `{unknown_root}/v2/gone.json` "
            "`https://example.test/docs/gone.html`",
            (1, "check", "missing", str(abs_path)),
        )

    def test_globs_require_an_existing_prefix(self):
        self.write("out/first.txt")
        self.write("out/sub/match.py")
        self.assertFindings(
            "`out/*.txt` `out/[fg]irst.txt` `out/f?rst.txt` "
            "`out/**/*.py` `out/[rz]*.txt` `out/*/gone.py` "
            "`out/no-prefix/*.py` `unknown/*.py` `[Unreleased]`",
            (1, "check", "missing", "out/[rz]*.txt"),
            (1, "check", "missing", "out/*/gone.py"),
            confirmed=4,
        )

    def test_variables_tilde_assignments_and_path_lists(self):
        self.write("data/present.txt")
        with mock.patch.dict(os.environ, {"HOME": str(self.root), "HANDOFF_DATA": "data"}):
            os.environ.pop("HANDOFF_UNSET", None)
            self.assertFindings(
                "`ENV=data/a.txt cat --input=${HANDOFF_DATA}/b.txt $HANDOFF_DATA/present.txt`\n"
                "`~/data/c.txt` `$HANDOFF_UNSET/data/gone.txt` `${HANDOFF_UNSET}/gone.txt`\n"
                "`PATH=data/one.txt:data/two.txt:$PATH cat ~/data/present.txt`",
                (1, "fail", "missing", "data/a.txt"),
                (1, "fail", "missing", "${HANDOFF_DATA}/b.txt"),
                (2, "check", "missing", "~/data/c.txt"),
                confirmed=2,
            )

    def test_braces_placeholders_and_reference_suffixes(self):
        self.write("runs/README.md")
        self.write("runs/HANDOFF.md")
        self.write("runs/CHANGELOG.md")
        self.write("runs/LICENSE")
        self.write("runs/result-one.txt")
        self.assertFindings(
            "`runs/result-{one,{two,three}}.txt` `runs/result-{one,two}.txt:12`\n"
            "`runs/<name>/meta.json` `runs/NAME/meta.json` `runs/…/meta.json` "
            "`runs/.../meta.json` `runs/README.md#anchor` `runs/HANDOFF.md:3-9` "
            "`runs/CHANGELOG.md::test` `runs/LICENSE` `runs/real.json,`",
            (1, "check", "missing", "runs/result-two.txt"),
            (1, "check", "missing", "runs/result-three.txt"),
            (2, "check", "missing", "runs/real.json"),
            confirmed=5,
        )

    def test_deduplicates_and_keeps_strongest_level_on_each_line(self):
        self.assertFindings(
            "`docs/gone.md` `cat docs/gone.md:4 docs/gone.md`\n[gone](docs/gone.md)",
            (1, "fail", "missing", "docs/gone.md"),
            (2, "check", "missing", "docs/gone.md"),
        )

    def test_default_does_not_build_a_file_list_for_direct_paths(self):
        self.git("init", "-q")
        self.write("scripts/ok.py", "x = 1\n")
        self.write("HANDOFF.md", "`python scripts/ok.py`")
        args = argparse.Namespace(file=None, json=False)
        output = StringIO()
        with mock.patch.object(Path, "cwd", return_value=self.root), redirect_stdout(output):
            with mock.patch.object(handoff, "_repo_entries", side_effect=AssertionError):
                with self.assertRaises(SystemExit) as caught:
                    handoff.cmd_handoff_check(args)
        self.assertEqual(caught.exception.code, 0)
        self.assertEqual(output.getvalue(), "1 confirmed, 0 failed, 0 to check\n")

    def test_default_file_and_single_visible_child(self):
        self.write(".hidden/HANDOFF.md", "`python irrelevant/hidden.py`")
        nested = self.write("notes/HANDOFF.md", "`drafts/future.md`")
        result = self.cli("--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["file"], str(nested))
        self.write("HANDOFF.md")
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "0 confirmed, 0 failed, 0 to check\n")

    def test_no_file_multiple_files_unreadable_file_and_usage(self):
        self.write(".hidden/HANDOFF.md")
        result = self.cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("no HANDOFF.md", result.stderr)
        self.write("one/HANDOFF.md")
        self.write("two/HANDOFF.md")
        result = self.cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("several HANDOFF.md", result.stderr)
        for args in (("absent.md",), ("one",), ("--unknown-option",), ("one", "two")):
            with self.subTest(args=args):
                result = self.cli(*args)
                self.assertEqual(result.returncode, 2)
                self.assertTrue(result.stderr)
                self.assertNotIn("Traceback", result.stderr)
        with mock.patch.object(Path, "read_text", side_effect=PermissionError("permission denied")):
            with mock.patch("sys.stderr", new_callable=StringIO) as error:
                with self.assertRaises(SystemExit) as caught:
                    handoff.cmd_handoff_check(argparse.Namespace(file=self.root / "one/HANDOFF.md",
                                                                  json=False))
            self.assertEqual(caught.exception.code, 2)
            self.assertIn("permission denied", error.getvalue())

    def test_text_orders_fails_before_checks_and_replaces_invalid_utf8(self):
        self.write("src/broken.py", "x = (\n")
        self.write("HANDOFF.md", b"\xff `plans/later.md`\n`cat plans/now.md`\n`src/broken.py`\n")
        result = self.cli()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.stdout.splitlines(), [
            "line 2: fail missing plans/now.md in a command",
            "line 3: fail syntax src/broken.py",
            "line 1: check missing plans/later.md",
            "0 confirmed, 2 failed, 1 to check",
        ])

    def test_does_not_run_commands_or_import_python(self):
        marker = self.root / "output-marker"
        self.write("probe.py", f"open({str(marker)!r}, 'w')\n")
        self.write("HANDOFF.md", f"`python ./probe.py`\n`touch {shlex.quote(str(marker))}`")
        scripts = self.root.parent / "scripts"
        shutil.copytree(SCRIPTS, scripts, ignore=shutil.ignore_patterns("__pycache__"))
        env = os.environ.copy()
        env.pop("PYTHONDONTWRITEBYTECODE", None)
        before = sorted(self.root.iterdir())
        result = subprocess.run([sys.executable, str(scripts / "delegate"), "handoff-check"],
                                cwd=self.root, env=env, capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(sorted(self.root.iterdir()), before)

    def test_large_unclosed_markup_and_bounded_brace_expansion(self):
        doc = ("`" + "x" * 51_000 + "`\n"
               + "``" + "{a," * 19_000 + "\n"
               + "`" + "{a," * 20_000 + "`\n"
               + "`paths/" + "{a,b}" * 30 + ".txt`\n"
               + "`" + "::" * 14_000 + "/ambiguous.txt`\n"
               + "`x/y.txt`")
        self.write("HANDOFF.md", doc)
        start = time.monotonic()
        result = self.cli("--json", timeout=2)
        self.assertLess(time.monotonic() - start, 2)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["findings"], [
            dict(line=6, level="check", kind="missing", path="x/y.txt"),
        ])
