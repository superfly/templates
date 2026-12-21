#!/usr/bin/env python3
"""Checks template folders against FORMAT.md.

Each template's fly-template.toml is checked against
repo-tools/fly-template.schema.json.

Every failure prints as `<file>: <rule>. Fix: <one line>`. In GitHub Actions
it is also an annotation and a line in the job summary. The script checks
every folder before it exits, non-zero when any check failed.

    python repo-tools/check.py                    # every template
    python repo-tools/check.py n8n ghost          # these folders
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from jsonschema import Draft7Validator, ValidationError, validators

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "repo-tools" / "fly-template.schema.json"


def ecma(pattern: str) -> str:
    """The schema pattern for Python to read as ECMA-262 does: `$` outside a character class becomes `\\Z`.

    JSON Schema patterns are ECMA-262, where `$` matches only at the end. Python's `$`
    also matches before a final newline, so "dev-256\\n" would pass ^[a-z0-9-]+$.
    """
    out, i, in_class = [], 0, False
    while i < len(pattern):
        c = pattern[i]
        if c == "\\":
            out.append(pattern[i:i + 2])
            i += 2
            continue
        if c == "[":
            in_class = True
        elif c == "]":
            in_class = False
        elif c == "$" and not in_class:
            c = r"\Z"
        out.append(c)
        i += 1
    return "".join(out)


def ecma_pattern(validator, value, instance, schema):
    if validator.is_type(instance, "string") and not re.search(ecma(value), instance):
        yield ValidationError(f"{instance!r} does not match {value!r}")


# TOML keeps 72 and 72.0 apart, and the dashboard takes only an integer where the schema says integer.
Validator = validators.extend(
    Draft7Validator,
    {"pattern": ecma_pattern},
    type_checker=Draft7Validator.TYPE_CHECKER.redefine(
        "integer", lambda _, value: isinstance(value, int) and not isinstance(value, bool)
    ),
)


@dataclass(frozen=True)
class Failure:
    """One broken rule. `file` is relative to the template folder."""

    file: str
    rule: str
    fix: str

    def __str__(self) -> str:
        return f"{self.file}: {self.rule}. Fix: {self.fix}"


@dataclass
class Result:
    failures: list[Failure] = field(default_factory=list)
    warnings: list[Failure] = field(default_factory=list)

    def fail(self, file: str, rule: str, fix: str) -> None:
        failure = Failure(file, rule, fix)
        if failure not in self.failures:
            self.failures.append(failure)

    def warn(self, file: str, rule: str, fix: str) -> None:
        warning = Failure(file, rule, fix)
        if warning not in self.warnings:
            self.warnings.append(warning)


# --- The schema ---------------------------------------------------------------

TYPE_WORDS = {
    "string": "a string",
    "integer": "an integer",
    "boolean": "true or false",
    "array": "a list",
    "object": "a table",
}


def type_word(value) -> str:
    for kind, word in (
        (bool, "true or false"),
        (int, "an integer"),
        (float, "a number"),
        (str, "a string"),
        (list, "a list"),
        (dict, "a table"),
    ):
        if isinstance(value, kind):
            return word
    return "a time" if isinstance(value, datetime.time) else "a date"


def toml_text(value) -> str:
    """Writes a value the way TOML does, such as "data", 2, 2024-01-01 or { plan = "dev-256" }."""
    if isinstance(value, (datetime.date, datetime.time)):
        return value.isoformat()
    if isinstance(value, list):
        return "[" + ", ".join(toml_text(v) for v in value) + "]"
    if isinstance(value, dict):
        pairs = [f"{toml_key(k)} = {toml_text(v)}" for k, v in value.items()]
        return "{ " + ", ".join(pairs) + " }" if pairs else "{}"
    # TOML writes strings, numbers and booleans as JSON does.
    return json.dumps(value)


def toml_key(name: str) -> str:
    """A key as TOML writes it: bare, or quoted when it has other characters."""
    return name if re.fullmatch(r"[A-Za-z0-9_-]+", name) else json.dumps(name)


def where(data: dict, path: list) -> str:
    """Names a place in fly-template.toml the way TOML writes it.

    ['summary'] -> 'summary', ['targets'] -> '[targets]', ['inputs', 'KEY'] -> '[inputs.KEY]',
    ['inputs', 'KEY', 'type'] -> '[inputs.KEY] type', ['steps', 0] -> '[[steps]] 1',
    ['targets', 'recommended'] -> '[targets] recommended'.
    """
    if len(path) == 1:
        # A table written with its own header, unlike postgres = { … }.
        header = path[0] in ("secrets", "env", "inputs", "targets")
        return f"[{path[0]}]" if header else str(path[0])
    head, second = path[0], path[1]
    rest = [str(p + 1) if isinstance(p, int) else str(p) for p in path[2:]]
    if isinstance(second, int):
        table = f"[[{head}]] {second + 1}"
    elif isinstance(data.get(head), dict) and isinstance(data[head].get(second), dict):
        table = f"[{head}.{second}]"
    else:
        table, rest = f"[{head}]", [str(second)] + rest
    return " ".join([table] + rest)


def deref(schema: dict, node):
    """Follows `$ref` to the definition it names."""
    while isinstance(node, dict) and "$ref" in node:
        target = schema
        for part in node["$ref"].removeprefix("#/").split("/"):
            target = target[part]
        node = target
    return node


def rule_node(schema: dict, schema_path) -> dict | None:
    """The deepest node on the error's schema path that has an `x-rule`."""
    node, found = schema, None
    for part in list(schema_path)[:-1]:
        try:
            node = deref(schema, node)[part]
        except (KeyError, IndexError, TypeError):
            break
        if isinstance(node, dict) and "x-rule" in node:
            found = node
    return found


def is_required(schema: dict, schema_path) -> bool:
    """True when the error's field is one its table must have, such as a step's title."""
    parts = list(schema_path)
    if len(parts) < 3 or parts[-3] != "properties":
        return False
    node = schema
    for part in parts[:-3]:
        node = deref(schema, node)[part]
    return parts[-2] in deref(schema, node).get("required", [])


def schema_failure(schema: dict, data: dict, err) -> Failure:
    """Turns a jsonschema error into a rule and a fix.

    A node with `x-rule` names the rule itself, with its `x-fix`. Otherwise
    the message comes from the keyword that failed, and the fix from that
    node's `x-fix` when it has one.
    """
    file = "fly-template.toml"
    path = list(err.absolute_path)
    own = err.schema if isinstance(err.schema, dict) else {}
    fix = own.get("x-fix")
    node = rule_node(schema, err.absolute_schema_path)
    if node:
        if "propertyNames" in err.absolute_schema_path:
            # A name TOML can't write bare, such as "EXTRA\n", is shown quoted.
            name = toml_key(err.instance)
            at = f"[inputs.{name}]" if path == ["inputs"] else f"[{path[0]}] {name}"
            return Failure(file, f"{at}: {node['x-rule']}", node["x-fix"])
        rule = node["x-rule"] if len(path) < 2 else f"{where(data, path[:2])}: {node['x-rule']}"
        return Failure(file, rule, node["x-fix"])

    at = where(data, path) if path else None
    kw = err.validator
    if kw == "required":
        missing = next(m for m in err.validator_value if m not in err.instance)
        if at:
            return Failure(file, f"{at} needs {missing}", f"Add {missing}. FORMAT.md describes it.")
        return Failure(file, f"{missing} is required", f"Add {missing}. FORMAT.md describes it.")
    if kw == "additionalProperties":
        extra = ", ".join(sorted(set(err.instance) - set(own.get("properties", {}))))
        rule = f"{at} has an unknown key {extra}" if at else f"unknown field {extra}"
        return Failure(file, rule, fix or "Remove it, or fix its spelling.")
    if kw == "dependencies":
        have = next(
            k for k, needs in err.validator_value.items()
            if k in err.instance and not set(needs) <= set(err.instance)
        )
        need = next(k for k in err.validator_value[have] if k not in err.instance)
        return Failure(file, f"{at}: {have} needs {need}", f"Add {need}, or remove {have}.")
    if kw == "maxLength":
        limit = err.validator_value
        return Failure(file, f"{at} is {len(err.instance)} characters, over {limit}", fix or f"Shorten it to {limit} characters.")
    if kw in ("minLength", "minItems"):
        required = is_required(schema, err.absolute_schema_path)
        return Failure(file, f"{at} is empty", fix or ("Fill it in." if required else "Fill it in, or remove it."))
    if kw in ("enum", "const"):
        return Failure(file, f"{at} = {toml_text(err.instance)} isn't allowed", fix or "Use a value FORMAT.md lists.")
    if kw == "type" and path[0] == "inputs" and len(path) == 2:
        name = path[1]
        return Failure(file, f"{at} must be a table, not {type_word(err.instance)}", f"Give it its own [inputs.{name}] header, with label and type on the lines below.")
    if kw == "type":
        want = TYPE_WORDS.get(err.validator_value, err.validator_value)
        return Failure(file, f"{at} must be {want}, not {type_word(err.instance)}", fix or f"Write it as {want}.")
    if kw == "minimum":
        return Failure(file, f"{at} must be at least {err.validator_value}", fix or f"Use {err.validator_value} or more.")
    return Failure(file, f"{at or 'top level'}: {err.message}", fix or "See FORMAT.md.")


def check_schema(schema: dict, data: dict) -> list[Failure]:
    errors = Validator(schema).iter_errors(data)
    failures = []
    for err in sorted(errors, key=lambda e: [str(p) for p in e.absolute_path]):
        failure = schema_failure(schema, data, err)
        if failure not in failures:
            failures.append(failure)
    return failures


# --- One template -------------------------------------------------------------


def load_toml(folder: Path, name: str, result: Result) -> tuple[dict | None, str]:
    try:
        text = (folder / name).read_bytes().decode("utf-8")
        return tomllib.loads(text), text
    except tomllib.TOMLDecodeError as err:
        # Only the place: the wording of tomllib's messages differs between Python versions.
        at = re.search(r"line \d+, column \d+", str(err))
        place = f" at {at.group(0)}" if at else ""
        result.fail(name, f"{name} isn't valid TOML{place}", "Fix the syntax there; `taplo check` or an editor with Even Better TOML shows it.")
    except UnicodeDecodeError:
        result.fail(name, f"{name} isn't UTF-8 text", "Save it as UTF-8.")
    return None, ""


def check_template(folder: Path, schema: dict) -> Result:
    """Every check for one template folder. Paths in the result are relative to it."""
    result = Result()
    spec, _ = load_toml(folder, "fly-template.toml", result)
    if spec is None:
        return result
    result.failures.extend(check_schema(schema, spec))
    return result


# --- Which folders ------------------------------------------------------------


def every_folder(root: Path) -> list[Path]:
    return sorted(p.parent for p in root.glob("*/fly-template.toml"))


# --- Output -------------------------------------------------------------------


def escape(text: str, property: bool = False) -> str:
    text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    if property:
        text = text.replace(":", "%3A").replace(",", "%2C")
    return text


def show(failures: list[Failure], warnings: list[Failure], github: bool) -> None:
    """Prints one template's results at once, so a job cancelled later still shows them."""
    for level, items in (("warning", warnings), ("error", failures)):
        for item in items:
            if github:
                print(f"::{level} file={escape(item.file, True)}::{escape(str(item))}", flush=True)
            else:
                print(f"{level}: {item}" if level == "warning" else str(item), flush=True)


def report(failures: list[Failure], warnings: list[Failure], checked: int, summary: str | None) -> None:
    verdict = f"{len(failures)} failure{'s' if len(failures) != 1 else ''}" if failures else "all pass"
    line = f"Checked {checked} template{'s' if checked != 1 else ''}: {verdict}."
    print(line, flush=True)
    if summary:
        with open(summary, "a") as out:
            out.write(f"## Template checks\n\n{line}\n\n")
            for title, items in (("Failures", failures), ("Warnings", warnings)):
                if items:
                    body = "\n".join(str(i) for i in items)
                    # A fence longer than any run of ~ in the body, so no line of it ends the block.
                    fence = "~" * max(4, max(map(len, re.findall("~+", body)), default=0) + 1)
                    out.write(f"### {title}\n\n{fence}\n{body}\n{fence}\n\n")


def shown(path: Path) -> str:
    """The path as the failure prints it: relative to the working folder when it's inside it."""
    return os.path.relpath(path, Path.cwd()) if path.is_relative_to(Path.cwd()) else str(path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("folders", nargs="*", type=Path, help="template folders; default every one")
    args = parser.parse_args(argv)

    if args.folders:
        # abspath, not resolve: a symlinked folder must stay a symlink for its check.
        folders = [Path(os.path.abspath(f)) for f in args.folders]
        missing = [str(f) for f in folders if not (f / "fly-template.toml").is_file()]
        if missing:
            parser.error(f"no fly-template.toml in {', '.join(missing)}")
    else:
        folders = every_folder(ROOT)

    schema = json.loads(SCHEMA.read_text())
    Validator.check_schema(schema)
    github = os.environ.get("GITHUB_ACTIONS") == "true"
    failures, warnings = [], []
    for folder in folders:
        try:
            result = check_template(folder, schema)
        except Exception as err:  # One template's surprise mustn't hide the other templates' results.
            result = Result()
            result.fail("", f"the check stopped with {type(err).__name__}: {err}", "Report it as a bug in repo-tools/check.py, with this template's files.")
        prefix = shown(folder)
        own_failures = [Failure(f"{prefix}/{f.file}" if f.file else prefix, f.rule, f.fix) for f in result.failures]
        own_warnings = [Failure(f"{prefix}/{f.file}" if f.file else prefix, f.rule, f.fix) for f in result.warnings]
        show(own_failures, own_warnings, github)
        failures.extend(own_failures)
        warnings.extend(own_warnings)

    report(failures, warnings, len(folders), os.environ.get("GITHUB_STEP_SUMMARY"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
