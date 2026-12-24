"""Check paths named in a Markdown handoff without running its commands."""
import ast
from bisect import bisect_right
from fnmatch import fnmatchcase
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote_to_bytes
import warnings

_FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
_SHELL_TAGS = {"", "sh", "bash", "zsh", "fish", "shell", "console"}
_COMMANDS = frozenset("""
    python python2 python3 bash sh zsh fish git cd source . make node npm npx pnpm
    yarn uv uvx pytest cat ls find rg grep sed awk head tail less more jq curl wget
    echo printf export unset set env pip pip3 go cargo ruby perl rsync cp mv ln rm
    mkdir touch test [ [[ chmod tee wc sort cut diff tar unzip command sudo
    delegate claude codex cursor-agent gh pwd pushd popd read stat realpath true false
""".split())
_COMMAND_PREFIXES = {"{", "}", "if", "elif", "then", "else", "do", "while", "until", "!"}
_WRAPPER_VALUES = {
    "sudo": {"-u", "--user", "-g", "--group", "-h", "--host", "-p", "--prompt",
             "-C", "--close-from", "-D", "--chdir", "-R", "--chroot"},
    "env": {"-u", "--unset", "-C", "--chdir"},
    "command": set(),
    "time": {"-f", "--format", "-o", "--output"},
}
_PATTERN_FILES = {"--file", "--exclude-from", "--ignore-file", "--include"}
_PATTERN_OPTIONS = {
    "grep": {"-A", "-B", "-C", "-D", "-d", "-m", "--after-context", "--before-context",
             "--context", "--devices", "--directories", "--max-count", "--binary-files",
             "--include", "--exclude", "--exclude-dir", "--label"},
    "rg": {"-A", "-B", "-C", "-E", "-g", "-m", "-r", "-t", "-T", "--after-context",
           "--before-context", "--context", "--encoding", "--glob", "--iglob", "--max-count",
           "--replace", "--type", "--type-not", "--type-add", "--type-clear"},
    "sed": {"-l", "--line-length"},
    "awk": {"-F", "-v", "--assign", "--field-separator"},
}
_ASSIGNMENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*=")
_VALUE = re.compile(r"(?:[A-Za-z_][A-Za-z0-9_]*|--[\w-]+|-[oO])=")
_OUTPUT_OPTION = re.compile(r"^(?:-[oO]|--(?:out|log|dest|save)[\w-]*)$")
_SCRATCHPAD = re.compile(r"^/tmp/claude-[^/]+(?:/|$)")
_VARIABLE = re.compile(r"\$([A-Za-z_][A-Za-z0-9_]*)|\$\{([A-Za-z_][A-Za-z0-9_]*)\}")
_SHELL_PARAMETER = re.compile(r"\$[0-9?@*#$!{(]")
_COMMAND_LITERAL = re.compile(r"""[\s\\|^()'"]""")
_LOCATION = re.compile(r":\d+(?:-\d+)?$")
_EXTENSION = re.compile(r"\.[a-zA-Z][^.]*$")
_URL = re.compile(r"^(?:[a-z][a-z0-9+.-]*://|mailto:|data:|//)", re.I)
_CAPS_WORD = re.compile(r"[A-Z][A-Z_0-9]*$")
_NAMED_FILES = {"README", "HANDOFF", "CHANGELOG", "LICENSE", "COPYING", "Makefile", "Dockerfile"}
_PLACEHOLDER = re.compile(r"<[^<>]*>")
_BRACE_MARKER = re.compile(r"\$\{[^{}]*\}|[{},]")
_BRACE_LIMIT = 64
_GLOB_BUDGET = 4096

# These are word fragments, so a quoted or escaped space stays in its path.
_LEX = re.compile(r"""
    (?P<space>[^\S\n]+)
    | (?P<newline>\n)
    | (?P<quote>["'])
    | (?P<substitution>\$\(|`)
    | (?P<escaped>\\[\s\S])
    | (?P<placeholder><[^<>\s](?:[^<>\n]*[^<>\s])?>)
    | (?P<operator>&&|\|\||>>|>\||<<<|<<-|<<|[();<>|&])
    | (?P<plain>[^\s"'\\$`();<>|&]+)
    | .
""", re.VERBOSE)
_BOUNDARIES = {"&&", "||", ";", "|", "&", "(", ")", "\n"}
_LINK_TARGET = re.compile(
    r'''[ \t]*(?:<([^<>\n]+)>|((?:\\[^\n]|\([^()\s]*\)|[^()\s\\<>])+))'''
    r'''(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?[ \t]*\)'''
)
_JSON_STRING = re.compile(r'"(?:[^"\\]|\\.)*"')
_MARKUP = re.compile(r"`+|\]\(|[\[\]]")
_GLOB = re.compile(r"[*?\[]")


def _escaped(text, offset):
    start = offset
    while start and text[start - 1] == "\\":
        start -= 1
    return (offset - start) % 2


def _inline(lines, first_line):
    """Find inline spans and link destinations, using a single pass over tick runs."""
    text = "\n".join(lines)
    starts = [0]
    for line in lines:
        starts.append(starts[-1] + len(line) + 1)
    marks = list(_MARKUP.finditer(text))
    next_tick = {}
    closing = {}
    for i in range(len(marks) - 1, -1, -1):
        mark = marks[i]
        if text[mark.start()] == "`":
            size = mark.end() - mark.start()
            if size in next_tick:
                closing[i] = next_tick[size]
            next_tick[size] = i

    brackets = 0
    i = 0
    while i < len(marks):
        mark = marks[i]
        i += 1
        if _escaped(text, mark.start()):
            continue
        line = first_line + bisect_right(starts, mark.start()) - 1
        if i - 1 in closing:
            i = closing[i - 1]
            yield line, "inline", text[mark.end():marks[i].start()]
            i += 1
        elif mark[0] == "[":
            brackets += 1
        elif mark[0].startswith("]") and brackets:
            brackets -= 1
            if mark[0] == "](":
                target = _LINK_TARGET.match(text, mark.end())
                if target:
                    yield line, "link", target[1] or target[2]
                    while i < len(marks) and marks[i].start() < target.end():
                        i += 1


def _regions(document):
    prose = []
    fence = None
    shell_lines = []
    for line, text in enumerate(document.split("\n"), 1):
        if fence:
            marker, mode, indentation = fence
            stripped = text.strip()
            if len(stripped) >= len(marker) and stripped.rstrip(marker[0]) == "":
                if shell_lines:
                    yield line - len(shell_lines), "shell", "\n".join(shell_lines)
                    shell_lines.clear()
                fence = None
            elif mode == "shell":
                shell_lines.append(text.removeprefix(indentation))
            else:
                yield line, mode, text
            continue
        opening = _FENCE.match(text)
        if opening and not (opening[1][0] == "`" and "`" in opening[2]):
            yield from _inline(prose, line - len(prose))
            prose.clear()
            info = opening[2].lower().split()
            tag = info[0] if info else ""
            mode = "shell" if tag in _SHELL_TAGS else "json" if tag == "json" else "prose"
            fence = opening[1], mode, text[:opening.start(1)]
        else:
            prose.append(text)
    if prose:
        yield from _inline(prose, line - len(prose) + 1)
    if shell_lines:
        yield line - len(shell_lines) + 1, "shell", "\n".join(shell_lines)


def _compound_end(text, start):
    """Find a quote or substitution's end without interpreting its contents."""
    substitution = text.startswith("$(", start)
    ends = [")" if substitution else text[start]]
    i = start + (2 if substitution else 1)
    while i < len(text):
        char = text[i]
        end = ends[-1]
        if char == "\\" and end != "'":
            i += 2
            continue
        if char == end:
            ends.pop()
            if not ends:
                return i + 1
        elif end in {'"', ")"}:
            if text.startswith("$(", i):
                ends.append(")")
                i += 2
                continue
            if char == "`" or (end == ")" and char in "\"'("):
                ends.append(")" if char == "(" else char)
        i += 1
    return None


def _words(text, heredocs=None):
    """Yield (word, operator, newline offset) without evaluating shell syntax."""
    parts = []
    pos = line = word_line = 0
    while pos < len(text):
        if heredocs is not None and not parts and text[pos] == "#":
            newline = text.find("\n", pos)
            pos = len(text) if newline == -1 else newline
            continue
        piece = _LEX.match(text, pos)
        kind = piece.lastgroup
        end = piece.end()
        if kind in {"space", "operator", "newline"}:
            if parts:
                yield "".join(parts), False, word_line
                parts.clear()
            if kind == "operator":
                yield piece[0], True, line
            elif kind == "newline" and heredocs is not None:
                yield "\n", True, line
                for delimiter, strip_tabs in heredocs:
                    while end < len(text):
                        newline = text.find("\n", end)
                        if newline == -1:
                            newline = len(text)
                        body = text[end:newline]
                        end = min(newline + 1, len(text))
                        if (body.lstrip("\t") if strip_tabs else body) == delimiter:
                            break
                heredocs.clear()
        else:
            if not parts:
                word_line = line
            if kind == "escaped":
                if piece[0] != "\\\n":
                    parts.append(piece[0][1:])
            elif kind in {"quote", "substitution"}:
                closing = _compound_end(text, pos)
                end = closing if closing is not None else len(text)
                if kind == "quote" and closing is not None:
                    contents = text[pos + 1:end - 1]
                    if piece[0] == '"':
                        contents = re.sub(r'\\(["\\`$])', r"\1", contents)
                    parts.append(contents)
                else:
                    parts.append(text[pos:end])
            else:
                parts.append(piece[0])
        line += text.count("\n", pos, end)
        pos = end
    if parts:
        yield "".join(parts), False, word_line


def _command_start(words):
    i = 0
    while i < len(words):
        word = words[i][0]
        if word in _COMMAND_PREFIXES or word in {"(", "$"} or _ASSIGNMENT.match(word):
            i += 1
            continue
        wrapper = _WRAPPER_VALUES.get(os.path.basename(word))
        if wrapper is None:
            break
        i += 1
        while i < len(words) and words[i][0].startswith("-") and words[i][0] != "-":
            option, equals, _ = words[i][0].partition("=")
            i += 2 if not equals and option in wrapper else 1
            if option == "--":
                break
    return min(i, len(words))


def _inline_command(words):
    if sum(not operator for _, operator, _ in words) < 2:
        return False
    start = _command_start(words)
    if start == len(words):
        return False
    name = words[start][0]
    return name in _COMMANDS or "/" in name or bool(re.fullmatch(r"python3\.\d+", name))


def _command_tokens(project, region):
    """Carry the shell directory through a span or fence, restoring it after a subshell."""
    folder = project.root
    scopes, words, inputs, heredocs = [], [], [], []
    redirect = None
    for word, operator, line in _words(region, heredocs):
        if operator and word in _BOUNDARIES:
            new_folder = yield from _segment_tokens(project, words, inputs, folder)
            if word not in {"|", "&"}:
                folder = new_folder
            if word == "(":
                scopes.append(folder)
            elif word == ")" and scopes:
                folder = scopes.pop()
            words.clear()
            inputs.clear()
            redirect = None
        elif operator:
            redirect = word
        elif redirect:
            if redirect in {"<<", "<<-"}:
                heredocs.append((word, redirect == "<<-"))
            elif redirect == "<":
                inputs.append((word, line))
            redirect = None
        else:
            words.append((word, False, line))
    yield from _segment_tokens(project, words, inputs, folder)


def _pattern_words(command, args):
    """Identify a search/edit program's expressions, leaving pattern files as inputs."""
    silent = set()
    first = None
    explicit = False
    i = 0
    options = True
    while i < len(args):
        word = args[i]
        if options and word == "--":
            options = False
        elif options and word.startswith("-") and word != "-":
            name, equals, _ = word.partition("=")
            short = re.match(r"-[rRiEinvwlcsqxzo]*([ef])(.*)", word)
            if name in {"--regexp", "--expression", "--source", "--file"} or short:
                explicit = True
                pattern_file = name == "--file" or (short and short[1] == "f")
                if not pattern_file:
                    silent.add(i)
                if not equals and not (short and short[2]) and i + 1 < len(args):
                    i += 1
                    if not pattern_file:
                        silent.add(i)
            elif name in _PATTERN_OPTIONS[command]:
                silent.add(i)
                if not equals and i + 1 < len(args):
                    i += 1
                    silent.add(i)
            elif name in _PATTERN_FILES and not equals and i + 1 < len(args):
                i += 1
            elif command == "sed" and name == "-i" and args[i + 1:i + 2] == [""]:
                i += 1
        elif first is None:
            first = i
        i += 1
    if not explicit and first is not None:
        silent.add(first)
    return silent


def _argument_roles(command, args):
    patterns = command in {"grep", "rg", "sed", "awk"}
    silent = _pattern_words(command, args) if patterns else set()
    advisory = set()
    positional = []
    options = True
    target_option = False
    i = 0
    while i < len(args):
        word = args[i]
        if i in silent:
            i += 1
            continue
        if options and word == "--":
            options = False
        elif options and word.startswith("-") and word != "-":
            name, equals, _ = word.partition("=")
            optimize = name == "-O" and not equals and command.startswith("python") and not positional
            output = (_OUTPUT_OPTION.fullmatch(name) and not optimize
                      and not (patterns and name in {"-o", "-O"}))
            target_dir = command in {"cp", "mv", "ln"} and name in {"-t", "--target-directory"}
            code = ((command.startswith("python") and name == "-c")
                    or (command in {"bash", "sh", "zsh", "fish"} and re.fullmatch(r"-[a-z]*c", name))
                    or (command == "node" and name in {"-e", "--eval", "-p", "--print"}))
            if target_dir:
                target_option = True
            if output or target_dir or code:
                roles = silent if code else advisory
                roles.add(i)
                if not equals and i + 1 < len(args):
                    i += 1
                    roles.add(i)
        else:
            positional.append(i)
        i += 1
    if command in {"cp", "mv", "ln", "rsync"} and positional and not target_option:
        advisory.add(positional[-1])
    return silent, advisory


def _segment_tokens(project, words, inputs, folder):
    for word, line in inputs:
        yield word, line, "input", folder
    start = _command_start(words)
    prefix = words[:start]
    _, prefix_outputs = _argument_roles("", [word for word, _, _ in prefix])
    for i, (word, _, line) in enumerate(prefix):
        if i in prefix_outputs:
            yield word, line, "advisory", folder
        elif _ASSIGNMENT.match(word) or ("/" in word and os.path.basename(word) in _WRAPPER_VALUES):
            yield word, line, "input", folder
    if start == len(words):
        return folder
    word, _, line = words[start]
    command = os.path.basename(word)
    yield word, line, "input", folder
    args = words[start + 1:]
    scope = folder
    git_subcommand = None
    if command == "git":
        i = 0
        while i < len(args) and args[i][0].startswith("-"):
            option = args[i][0]
            i += 1
            if option == "-C" and i < len(args):
                target, _, line = args[i]
                yield target, line, "input", scope
                scope = project.change_directory(target, scope)
                i += 1
            elif option in {"-c", "--config-env", "--git-dir", "--work-tree", "--namespace"}:
                i += 1
        if i < len(args):
            git_subcommand = args[i][0]
        args = args[i + 1:]
    if command == "gh":
        return folder
    values = [word for word, _, _ in args]
    silent, advisory = _argument_roles(command, values)
    if command in {"test", "[", "[["} and values[:2] in (["!", "-e"], ["!", "-f"], ["!", "-d"]):
        silent.add(2)
    all_advisory = (command in {"mkdir", "touch", "rm", "tee"}
                    or (command == "git" and git_subcommand not in {"apply", "am"}))
    for i, (word, _, line) in enumerate(args):
        if i not in silent:
            role = "advisory" if all_advisory or i in advisory else "input"
            yield word, line, role, scope
    if command == "cd":
        target = next((arg for arg in values if not arg.startswith("-") or arg == "-"), "~")
        return project.change_directory(target, folder)
    return folder


def _brace_group(token):
    """Return the leftmost brace with alternatives, or reject malformed nesting."""
    stack = []
    group = None
    for marker in _BRACE_MARKER.finditer(token):
        mark = marker[0]
        if mark == "{":
            stack.append([marker.start()])
            if len(stack) > _BRACE_LIMIT:
                raise ValueError
        elif mark == "," and stack:
            stack[-1].append(marker.start())
            if len(stack[-1]) > _BRACE_LIMIT:
                raise ValueError
        elif mark == "}":
            if not stack:
                raise ValueError
            cuts = stack.pop()
            if len(cuts) > 1 and (group is None or cuts[0] < group[0]):
                group = cuts + [marker.start()]
    if stack:
        raise ValueError
    return group


def _expand_braces(token):
    pending = [token]
    expanded = []
    while pending:
        word = pending.pop()
        try:
            cuts = _brace_group(word)
        except ValueError:
            return []
        if cuts is None:
            expanded.append(word)
            continue
        if len(pending) + len(expanded) + len(cuts) - 1 > _BRACE_LIMIT:
            return []
        pending.extend(word[:cuts[0]] + word[left + 1:right] + word[cuts[-1] + 1:]
                       for left, right in reversed(list(zip(cuts, cuts[1:]))))
    return expanded


def _paths(word, link, folder):
    if "$(" in word or "`" in word:
        return
    value = _VALUE.match(word) if not link else None
    if value:
        word = word[value.end():]
    if _URL.match(word):
        return
    word = word.partition("#")[0].rstrip(".,;:!")
    path, selector, test = word.partition("::")
    if selector:
        if "/" in test:
            return
        word = path
    location = _LOCATION.search(word)
    if location:
        word = word[:location.start()]
    if not word or word in {"[", "]", "[[", "]]"} or ":" in word or "\x00" in word:
        return
    for written in _expand_braces(word):
        if _PLACEHOLDER.search(written):
            continue
        def expand(match):
            name = match[1] or match[2]
            if name == "PWD":
                return str(folder) if folder is not None else match[0]
            return os.environ.get(name, match[0])

        target = _VARIABLE.sub(expand, written)
        if _VARIABLE.search(target) or _SHELL_PARAMETER.search(target) or ":" in target:
            continue
        if link:
            target = os.fsdecode(unquote_to_bytes(target))
            target = re.sub(r"\\([^\w\s])", r"\1", target)
        target = os.path.expanduser(target)
        if (not target or target.startswith("~") or "..." in target or "…" in target
                or "\x00" in target):
            continue
        parts = target.split("/")
        if any(part not in _NAMED_FILES and _CAPS_WORD.fullmatch(part)
               and sum(c.isalpha() for c in part) >= 3 for part in parts):
            continue
        yield written, target


def _git(folder, *args):
    try:
        result = subprocess.run(
            ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", str(folder), *args],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout


def _exists(path):
    try:
        return path.exists()
    except (OSError, ValueError):
        return False


def _is_dir(path):
    try:
        return path.is_dir()
    except (OSError, ValueError):
        return False


def _glob_matches(folder, parts, directory):
    """Return None when a traversal is incomplete, so a budget cannot cause a miss."""
    pending = [(folder, 0, False)]
    seen = set()
    budget = _GLOB_BUDGET
    complete = True
    exists = _is_dir if directory else _exists
    while pending and budget:
        budget -= 1
        current, i, descend = pending.pop()
        if (current, i, descend) in seen:
            continue
        seen.add((current, i, descend))
        if i == len(parts):
            if exists(current):
                return True
            continue
        part = parts[i]
        if not _GLOB.search(part):
            child = current / part
            if i + 1 == len(parts):
                if exists(child):
                    return True
            elif child.is_symlink():
                complete = False
            elif _is_dir(child):
                pending.append((child, i + 1, False))
            continue
        if part == "**" and not descend:
            if i + 1 == len(parts):
                return True
            pending.append((current, i, True))
            pending.append((current, i + 1, False))
            continue
        try:
            with os.scandir(current) as entries:
                for entry in entries:
                    if not budget:
                        return None
                    budget -= 1
                    if entry.name.startswith(".") and not part.startswith("."):
                        continue
                    if part != "**" and not fnmatchcase(entry.name, part):
                        continue
                    if i + 1 == len(parts):
                        if exists(Path(entry.path)):
                            return True
                    elif entry.is_symlink():
                        complete = False
                    elif entry.is_dir(follow_symlinks=False):
                        pending.append((Path(entry.path), i if part == "**" else i + 1, False))
        except OSError:
            complete = False
    return False if complete and not pending else None


def _repo_entries(root, in_git):
    listing = _git(root, "ls-files", "-co", "-z") if in_git else None
    if listing is None:
        for folder, dirs, files in os.walk(root):
            for name in dirs + files:
                yield (Path(folder) / name).relative_to(root)
        return
    seen = set()
    for raw in listing.split(b"\0"):
        if not raw:
            continue
        path = Path(os.fsdecode(raw))
        if path in seen:
            continue
        for entry in (path, *path.parents):
            if entry in seen or entry == Path("."):
                break
            seen.add(entry)
            yield entry


class Project:
    def __init__(self, folder):
        root = _git(folder, "rev-parse", "--show-toplevel")
        self.root = Path(os.fsdecode(root[:-1])) if root else folder
        self.folder = folder
        self.roots = (self.root,) if self.root == folder else (self.root, folder)
        self.in_git = bool(root)
        self.by_name = None
        self.folders_by_name = None

    def bases(self, folder):
        if folder == self.root:
            return self.roots
        return (folder,) if folder is not None else ()

    def direct(self, path, folder, directory=False, literal_file=False):
        if literal_file:
            exists = Path.is_file
        else:
            exists = _is_dir if directory else _exists
        bases = (self.root,) if path.is_absolute() else self.bases(folder)
        for base in bases:
            candidate = base / path
            try:
                if exists(candidate):
                    return candidate
            except (OSError, ValueError):
                continue

    def change_directory(self, word, folder):
        if word == "-":
            return None
        if word.rsplit("/", 1)[-1] in {".", ".."}:
            word += "/"
        targets = [target for _, target in _paths(word, False, folder)]
        if len(targets) != 1 or _GLOB.search(targets[0]):
            return None
        path = self.direct(Path(targets[0]), folder, directory=True)
        if path is not None:
            try:
                return path.resolve()
            except (OSError, RuntimeError):
                pass

    def suffix_matches(self, parts, directory):
        if self.by_name is None:
            self.by_name = {}
            for entry in _repo_entries(self.root, self.in_git):
                self.by_name.setdefault(entry.name, []).append(entry)
        exists = _is_dir if directory else _exists
        matches = [self.root / entry for entry in self.by_name.get(parts[-1], ())
                   if entry.parts[-len(parts):] == parts and exists(self.root / entry)]
        if matches or not self.in_git:
            return matches

        # Git lists files, so an empty directory may be absent from the index.
        if self.folders_by_name is None:
            self.folders_by_name = {}
            for folder, dirs, _ in os.walk(self.root):
                if ".git" in dirs:
                    dirs.remove(".git")
                for name in dirs:
                    entry = (Path(folder) / name).relative_to(self.root)
                    self.folders_by_name.setdefault(name, []).append(entry)
        return [self.root / entry for entry in self.folders_by_name.get(parts[-1], ())
                if entry.parts[-len(parts):] == parts]

    def resolve(self, target, folder, literal_file=False):
        """Return (confirmed, missing, Python file to parse)."""
        path = Path(target)
        parts = path.parts
        if not parts or target in {".", ".."}:
            return False, False, None
        if path.is_absolute():
            if len(parts) < 3 or not _is_dir(Path(parts[0]) / parts[1]):
                return False, False, None
        elif folder is None:
            return False, False, None
        slashed = "/" in target.rstrip("/")
        directory = target.endswith("/")
        if not literal_file and _GLOB.search(target):
            present, missing = self._glob(path, directory, folder)
            return present, slashed and missing, None
        direct = self.direct(path, folder, directory, literal_file)
        if direct is not None:
            return True, False, direct if path.suffix == ".py" else None
        if literal_file:
            return False, False, None
        if path.is_absolute():
            return False, True, None

        extension = _EXTENSION.search(path.name)
        if folder in self.roots and (slashed or extension or directory or path.name in _NAMED_FILES):
            matches = self.suffix_matches(parts, directory)
            if matches:
                python_files = [match for match in matches if match.is_file()] if path.suffix == ".py" else []
                return True, False, python_files[0] if len(python_files) == 1 else None
        first = target.split("/", 1)[0]
        return False, bool(slashed and (extension or _exists(folder / first))), None

    def _glob(self, path, directory, folder):
        first_glob = next(i for i, part in enumerate(path.parts) if _GLOB.search(part))
        prefix = Path(*path.parts[:first_glob])
        suffix = path.parts[first_glob:]
        if ".." in suffix:
            return False, False
        roots = self.roots + ((folder,) if folder is not None else ())
        found_prefix = False
        complete = True
        bases = (self.root,) if path.is_absolute() else self.bases(folder)
        for base in bases:
            try:
                search = (base / prefix).resolve()
                inside = any(search.is_relative_to(root.resolve()) for root in roots)
            except (OSError, RuntimeError):
                continue
            if not inside or not _is_dir(search):
                continue
            found_prefix = True
            match = _glob_matches(search, suffix, directory)
            if match:
                return True, False
            if match is None:
                complete = False
        return False, found_prefix and complete


def _bad_python(path):
    try:
        if not path.is_file():
            return False
        source = path.read_bytes()
    except OSError:
        return False
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            ast.parse(source, filename=str(path))
    except (SyntaxError, ValueError):
        return True
    except RecursionError:
        return False
    return False


def _tokens(project, mode, region):
    if mode == "shell":
        yield from _command_tokens(project, region)
        return
    if mode == "link":
        yield region, 0, "prose", project.root
        return
    if mode == "json":
        end = 0
        for string in _JSON_STRING.finditer(region):
            for word, operator, line in _words(region[end:string.start()]):
                if not operator:
                    yield word, line, "prose", project.root
            end = string.end()
            try:
                yield json.loads(string[0]), 0, "prose", project.root
            except ValueError:
                continue
        region = region[end:]
    words = list(_words(region))
    if mode == "inline" and len(words) > 1:
        whole = region.strip()
        # A Markdown span can name a single file with spaces, without shell quotes.
        if not any(operator for _, operator, _ in words) and "\n" not in whole:
            if " " in whole and project.direct(Path(whole), project.root) is not None:
                yield whole, 0, "prose", project.root
                return
    if mode == "inline" and _inline_command(words):
        yield from _command_tokens(project, region)
    else:
        for word, operator, line in words:
            if not operator:
                yield word, line, "prose", project.root


def _check(document, project):
    findings = {}
    confirmed = set()
    syntax = {}
    resolved = {}
    for start_line, mode, region in _regions(document):
        for word, offset, role, folder in _tokens(project, mode, region):
            line = start_line + offset
            for written, target in _paths(word, mode == "link", folder):
                literal = role != "prose" and bool(_COMMAND_LITERAL.search(target))
                scratchpad = bool(_SCRATCHPAD.match(target)) and not _GLOB.search(target)
                if scratchpad and not literal:
                    present, missing, python_file = False, False, None
                else:
                    location = (target, folder, literal)
                    if location not in resolved:
                        resolved[location] = project.resolve(*location)
                    present, missing, python_file = resolved[location]
                    if literal and not present:
                        continue
                if python_file is not None and role != "advisory" and python_file not in syntax:
                    syntax[python_file] = _bad_python(python_file)
                if scratchpad:
                    kind, severity = "scratchpad", "fail"
                elif role != "advisory" and syntax.get(python_file, False):
                    kind, severity = "syntax", "fail"
                elif missing:
                    kind, severity = "missing", "fail" if role == "input" else "check"
                else:
                    if present:
                        confirmed.add((line, written))
                    continue
                key = (line, kind, written)
                if key not in findings or severity == "fail":
                    findings[key] = dict(line=line, level=severity, kind=kind, path=written)
    ordered = sorted(findings.values(), key=lambda item: (item["level"] != "fail", item["line"]))
    return len(confirmed), ordered


def _handoff_file(file):
    if file is not None:
        return Path(file).expanduser().absolute()
    cwd = Path.cwd()
    default = cwd / "HANDOFF.md"
    if os.path.lexists(default):
        return default
    candidates = [child / "HANDOFF.md" for child in cwd.iterdir()
                  if not child.name.startswith(".") and (child / "HANDOFF.md").is_file()]
    if not candidates:
        raise ValueError("no HANDOFF.md found")
    if len(candidates) > 1:
        raise ValueError("several HANDOFF.md files found. Specify FILE.")
    return candidates[0]


def cmd_handoff_check(args):
    try:
        file = _handoff_file(args.file)
        if not file.is_file():
            raise ValueError(f"expected a readable regular file at {file}")
        document = file.read_text(encoding="utf-8", errors="replace")
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"handoff-check: {exc}", file=sys.stderr)
        sys.exit(2)

    project = Project(file.parent)
    confirmed, findings = _check(document, project)
    failed = sum(finding["level"] == "fail" for finding in findings)
    if args.json:
        print(json.dumps(dict(file=str(file), root=str(project.root),
                              confirmed=confirmed, findings=findings)))
    else:
        for item in findings:
            command = " in a command" if item["level"] == "fail" and item["kind"] == "missing" else ""
            path = item["path"].replace("\r", r"\r").replace("\n", r"\n")
            print(f"line {item['line']}: {item['level']} {item['kind']} {path}{command}")
        print(f"{confirmed} confirmed, {failed} failed, {len(findings) - failed} to check")
    sys.exit(1 if failed else 0)


def register(subparsers):
    parser = subparsers.add_parser("handoff-check", help="check the paths named in a handoff")
    parser.add_argument("file", nargs="?", metavar="FILE", help="handoff file (default: HANDOFF.md)")
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    parser.set_defaults(fn=cmd_handoff_check)
