#!/usr/bin/env python3
"""Checks template folders against FORMAT.md.

Each template's fly-template.toml is first checked against
repo-tools/fly-template.schema.json. A template that fails the schema gets every
schema error and no other check, since the other checks assume its shape.
The rest are the rules a schema can't express: placeholders, files, fly.toml,
containers.json and the README.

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
import posixpath
import re
import shlex
import struct
import sys
import tomllib
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from jsonschema import Draft7Validator, ValidationError, validators

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "repo-tools" / "fly-template.schema.json"

ID = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
PINNED = re.compile(r"@sha256:[0-9a-f]{64}\Z")
PLACEHOLDER = re.compile(r"\$\{([^}]*)\}")
# A ${ with no } after it, which the dashboard leaves as written.
UNCLOSED = re.compile(r"\$\{[^}]*\Z")
# How the dashboard finds each input's table, and so the form's order.
INPUT_HEADER = re.compile(r"^\[inputs\.(\w+)\]", re.M | re.A)
SHELLS = {"sh", "bash", "ash", "dash", "zsh", "ksh", "mksh", "fish"}
# Shell options that take the next word as their value, besides -o and -O, as in `bash -O extglob`.
SHELL_OPTION_VALUE = {"--rcfile", "--init-file"}
# The [vm] sizes flyctl takes, with each one's CPU kind and count, and the memory a Machine
# takes per CPU in MB with the step it goes up in: MachinePresets and MIN_/MAX_MEMORY_MB_PER_*
# in fly-go v0.12.23's machine_types.go. Fly.io's dashboard (Fly.Templates.Catalog in ui-ex)
# checks the same, and leaves out the GPU sizes, which it can't price. `fly config validate
# --strict` doesn't check memory, so a template outside it would fail only at the deploy.
MACHINE_SIZES = {f"shared-cpu-{n}x": ("shared", n) for n in (1, 2, 4, 6, 8)} | {
    f"performance-{n}x": ("performance", n) for n in (1, 2, 4, 6, 8, 10, 12, 14, 16)
}
MEMORY_MB_PER_CPU = {"shared": (256, 2048, 256), "performance": (2048, 8192, 1024)}
# The [vm] keys flyctl copies over the Machine that size and memory make, each with the one it
# overrides (computeToGuest in flyctl v0.5.38). The dashboard labels and prices the Machine from
# size and memory alone, so it refuses them.
VM_OVERRIDES = {"cpus": "size", "cpu_kind": "size", "memory_mb": "memory", "gpus": "size", "gpu_kind": "size"}
# flyctl's other names for [vm] and [mounts], each with the table it reads it as (patchCompute and
# patchMounts in flyctl v0.5.38). flyctl merges them into that table, and the dashboard reads only
# its own name, so a [compute] could set a Machine no check sees, and a [mount] a volume.
TABLE_ALIASES = {"compute": "vm", "computes": "vm", "mount": "mounts"}
# A memory the dashboard reads, such as "512mb" or "2GB".
MEMORY = re.compile(r"(\d+)(mb|gb)", re.I | re.A)
# A volume size the dashboard prices, such as "3gb".
VOLUME_SIZE = re.compile(r"\d+gb", re.I | re.A)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
SVG_INLINE_IMAGE = re.compile(r"data:image/(png|jpeg|gif|webp)[;,]", re.I)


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


# --- Placeholders -------------------------------------------------------------

# The kinds of placeholder that give a secret, and the service each kind needs.
SECRET_KINDS = {"random", "hex", "secrets", "postgres_secret", "redis_secret", "storage_secret"}
SERVICES = {
    "postgres": ("postgres", 'postgres = "dev-256"'),
    "postgres_secret": ("postgres", 'postgres = "dev-256"'),
    "redis_secret": ("redis", 'redis = "fixed-250mb"'),
    "storage": ("storage", 'storage = "tigris"'),
    "storage_secret": ("storage", 'storage = "tigris"'),
}
APP = "${app.name}, ${app.host} and ${app.url}"


def kind(inner: str) -> str | None:
    """The kind of `${inner}`, or None when it isn't a placeholder."""
    prefix, _, rest = inner.partition(":")
    if prefix in ("random", "hex") and re.fullmatch(r"[1-9][0-9]{0,2}", rest):
        return prefix
    group, _, part = inner.partition(".")
    if group == "app" and part in ("name", "host", "url"):
        return "app"
    if group == "secrets" and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", part):
        return "secrets"
    if group == "postgres" and part in ("url", "password"):
        return "postgres_secret"
    if group == "postgres" and part in ("host", "port", "user", "database"):
        return "postgres"
    if group == "redis" and part == "url":
        return "redis_secret"
    if group == "storage" and part in ("access_key_id", "secret_access_key"):
        return "storage_secret"
    if group == "storage" and part in ("bucket", "endpoint", "region"):
        return "storage"
    return None


def strings(value, path: list):
    """Every string in a parsed TOML value, with its path."""
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from strings(item, path + [key])
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from strings(item, path + [i])


# The fix for a placeholder where nothing is filled in, by the table it is in.
UNFILLED_FIX = {
    "inputs": "Only an input's default is filled in. Write the value out, or move it into a step's copy.",
    "steps": "Move the value into the step's copy, or into a new step's copy if this one has a link.",
}
SHOWN_FIX = "Write the value out: only [secrets], [env], an input's default and a step's copy and link are filled in."


def filled(path: list) -> tuple[set[str] | None, str | None] | None:
    """(kinds allowed, fix) where the dashboard fills placeholders in, or None where it shows the text as written.

    Kinds None means [env], which takes every kind that isn't secret.
    """
    if len(path) == 2 and path[0] == "secrets":
        return {"random", "hex", "app"} | set(SERVICES), "In [secrets], use any placeholder but ${secrets.NAME}."
    if len(path) == 2 and path[0] == "env":
        return None, None
    if len(path) == 3 and path[0] == "inputs" and path[2] == "default":
        return {"random", "hex"}, "An input's default can hold only ${random:N} and ${hex:N}."
    if len(path) == 3 and path[0] == "steps" and path[2] == "copy":
        return {"app", "secrets"}, f"A step's copy can hold {APP}, or be one ${{secrets.NAME}}."
    if len(path) == 3 and path[0] == "steps" and path[2] == "link":
        return {"app"}, f"A step's link can hold only {APP}."
    return None


def check_placeholders(spec: dict, result: Result) -> None:
    """Placeholders go only where the dashboard fills them in. Every other string is shown as written."""
    file = "fly-template.toml"
    names = set(spec.get("secrets", {})) | set(spec.get("inputs", {}))

    # (where, value, kinds allowed there, the fix that says what is allowed)
    places = []
    for path, value in strings(spec, []):
        place = filled(path)
        if place is None:
            # Text like ${HOME} that isn't a placeholder is shown as written, which is what the author wants.
            for match in PLACEHOLDER.finditer(value):
                if kind(match.group(1)) is not None:
                    result.fail(file, f"{where(spec, path)}: {match.group(0)} isn't filled in here", UNFILLED_FIX.get(path[0], SHOWN_FIX))
            continue
        places.append((where(spec, path), value, *place))

    used = set()
    for at, value, allowed, fix in places:
        unclosed = UNCLOSED.search(value)
        if unclosed:
            start = unclosed.group(0).split()[0][:40]
            result.fail(file, f"{at}: {start} has no closing }}", "End the placeholder with }, or write the value out.")
        for match in PLACEHOLDER.finditer(value):
            placeholder, k = match.group(0), kind(match.group(1))
            if k is None:
                result.fail(file, f"{at}: {placeholder} isn't a placeholder", "Use one from the list in FORMAT.md's Values section.")
                continue
            if allowed is None:  # [env]
                if k in SECRET_KINDS:
                    name = at.split(" ", 1)[1]
                    result.fail(file, f"{at}: {placeholder} is secret, so it can't go in [env]", f"Move {name} to [secrets].")
                    continue
            elif k not in allowed:
                result.fail(file, f"{at}: {placeholder} can't go here", fix)
                continue
            used.add(k)
            if k == "secrets":
                if value != placeholder:
                    result.fail(file, f"{at}: ${{secrets.NAME}} must be the whole copy", "Put the placeholder alone in copy, and any words in text.")
                name = match.group(1).split(".", 1)[1]
                if name not in names:
                    result.fail(file, f"{at}: {placeholder} names no secret or input", f"Add {name} to [secrets] or [inputs], or fix the name.")

    for k in sorted(used & set(SERVICES)):
        service, example = SERVICES[k]
        if service not in spec:
            result.fail(file, f"${{{service}.*}} needs {service}", f"Add {example}, or remove the placeholders.")


def inside(folder: Path, relative) -> bool:
    """A relative path, with no `..`, to a regular file in the folder."""
    if not isinstance(relative, str) or not relative or relative.startswith("/") or "\\" in relative:
        return False
    if any(part in ("", ".", "..") for part in relative.split("/")):
        return False
    return (folder / relative).is_file()


# The fix for a placeholder in a file the dashboard sends as it is.
COPIED_FIX = "Set the value in fly-template.toml's [secrets] or [env]: placeholders are filled in only in fly-template.toml."
SETUP_FIX = "Use $PUBLIC_URL, or an input's variable: the setup script gets those, and its placeholders aren't filled in."


def check_copied_placeholders(folder: Path, spec: dict, result: Result) -> None:
    """The dashboard sends fly.toml, the files it names and a Sprite's setup script as they are, so a placeholder there reaches the app as written.

    Only the dashboard's own placeholders fail. Shell text such as ${HOME} or ${PORT:-8080} isn't one.
    """
    fly = {}
    if (folder / "fly.toml").is_file():
        try:
            fly = tomllib.loads((folder / "fly.toml").read_bytes().decode("utf-8"))
        except (tomllib.TOMLDecodeError, UnicodeDecodeError):
            pass  # The fly.toml checks report it.
        for path, value in strings(fly, []):
            for match in PLACEHOLDER.finditer(value):
                if kind(match.group(1)) is not None:
                    result.fail("fly.toml", f"{where(fly, path)}: {match.group(0)} isn't filled in here", COPIED_FIX)

    files = fly.get("files", [])
    named = [(fly.get("machine_config"), COPIED_FIX)]
    named += [(entry.get("local_path"), COPIED_FIX) for entry in (files if isinstance(files, list) else [files]) if isinstance(entry, dict)]
    sprite = spec["targets"].get("sprite")
    if sprite:
        named.append((sprite["setup"], SETUP_FIX))
    for name, fix in named:
        if not inside(folder, name):
            continue  # The file checks report it.
        text = (folder / name).read_bytes().decode("utf-8", errors="replace")
        for match in PLACEHOLDER.finditer(text):
            if kind(match.group(1)) is not None:
                result.fail(name, f"{name} holds {match.group(0)}, which isn't filled in there", fix)


def check_spec_rules(spec: dict, text: str, result: Result) -> None:
    """The rules for fly-template.toml that the schema can't express."""
    file = "fly-template.toml"
    inputs = spec.get("inputs", {})
    headers = Counter(INPUT_HEADER.findall(text))
    for name in inputs:
        if not headers[name]:
            result.fail(file, f"input {name} isn't written as an [inputs.{name}] table", f"Give it its own [inputs.{name}] header at the start of a line, with no spaces inside the brackets.")
    for name, count in sorted(headers.items()):
        if count > (name in inputs):
            result.fail(file, f"a line inside a string starts with [inputs.{name}]", f"Reword it: only the input's own header may start a line with [inputs.{name}].")

    check_placeholders(spec, result)

    for name in sorted(set(spec.get("secrets", {})) & set(inputs)):
        result.fail(file, f"{name} is both a secret and an input", "Remove the secret or rename one: an input already becomes a secret with its name.")

    for name, input in inputs.items():
        values = [o["value"] for o in input.get("options", [])]
        if input.get("type") == "select" and "default" in input and input["default"] not in values:
            result.fail(file, f"[inputs.{name}] default {json.dumps(input['default'])} isn't one of its options", "Set default to one of the option values, or remove it.")


# --- Files --------------------------------------------------------------------


def as_written(value) -> str:
    """A string as it is, and any other value as TOML writes it."""
    return value if isinstance(value, str) else toml_text(value)


def bare_file(folder: Path, name) -> bool:
    """A file name with no folder part, for a regular file next to fly.toml."""
    return isinstance(name, str) and name not in ("", ".", "..") and "/" not in name and "\\" not in name and (folder / name).is_file()


def symlinks(folder: Path) -> list[str]:
    """Every symlink in the folder, relative to it, without following any. "" is the folder itself."""
    if folder.is_symlink():
        return [""]
    found = []
    # os.walk lists a symlink to a folder in dirnames, and doesn't go into it.
    for dirpath, dirnames, filenames in os.walk(folder):
        for name in dirnames + filenames:
            if Path(dirpath, name).is_symlink():
                found.append(Path(dirpath, name).relative_to(folder).as_posix())
    return sorted(found)


# A namespace prefix, such as svg: in <svg:script>. An XML name holds letters, digits, -, . and _,
# Unicode letters included. This takes any run of characters other than space, markup and a colon,
# which covers every name.
SVG_PREFIX = r"""(?:[^\s<>/:="']+:)?"""
# A tag's attributes, up to the > that ends it. A quoted value may hold > and />.
SVG_ATTRIBUTES = r"""(?:[^>"']|"[^"]*"|'[^']*')*"""
# What follows <!DOCTYPE in the W3C's own declaration for SVG 1.0 or SVG 1.1, up to the > that ends it.
# The names and URLs are case-sensitive in XML, so they are here too.
SVG_W3C_DOCTYPE = (
    r'(?-i:\s+svg\s+PUBLIC\s+(?:'
    r'"-//W3C//DTD SVG 20010904//EN"\s+"http://www\.w3\.org/TR/2001/REC-SVG-20010904/DTD/svg10\.dtd"'
    r'|"-//W3C//DTD SVG 1\.1//EN"\s+"http://www\.w3\.org/Graphics/SVG/1\.1/DTD/svg11\.dtd"'
    r')\s*>)'
)
# (pattern, what the logo does, fix) for SVG that can run code or load something.
SVG_RULES = [
    (re.compile(rf"<{SVG_PREFIX}script", re.I), "holds a <script> element", "Remove the script, or take the logo from another source."),
    (re.compile(r"\son[a-z]+\s*=", re.I), "has an on… event attribute", "Remove each on… attribute, such as onload."),
    # The W3C's own DOCTYPE, which potrace and many editors write, declares nothing in the file.
    (
        re.compile(rf"<!(ENTITY|DOCTYPE(?!{SVG_W3C_DOCTYPE}))", re.I | re.A),
        "declares an entity or a DOCTYPE of its own",
        "Remove the declaration: a logo needs at most SVG 1.1's own DOCTYPE.",
    ),
    # Illustrator writes an empty one, which holds nothing to show. A tag that ends in /> holds nothing either.
    (
        re.compile(rf"<{SVG_PREFIX}foreignObject\b{SVG_ATTRIBUTES}(?<!/)>(?![ \t\r\n]*</{SVG_PREFIX}foreignObject[ \t\r\n]*>)", re.I),
        "holds a <foreignObject> element with content",
        "Remove it, and draw the logo with SVG shapes alone.",
    ),
    (re.compile(r"@import", re.I), "has a CSS @import", "Remove the @import, and put the styles in the file."),
    (
        re.compile(rf"""<{SVG_PREFIX}(animate\w*|set)\b{SVG_ATTRIBUTES}?\battributeName\s*=\s*["']\s*{SVG_PREFIX}href\s*["']""", re.I),
        "animates a link",
        "Remove the <animate> or <set> element that changes href.",
    ),
    # The XML parser turns &#117; into u before the browser reads the value, so a reference
    # could hide url(, @import, href or a CSS escape from the rules here.
    (re.compile(r"&#"), "has a numeric character reference, such as &#117;", "Write the character itself."),
]
SVG_STYLES = re.compile(rf"""<{SVG_PREFIX}style\b[^>]*>.*?(?:</{SVG_PREFIX}style\s*>|\Z)|\bstyle\s*=\s*("[^"]*"|'[^']*')""", re.I | re.S)
SVG_LINKS = re.compile(r"""\b(?:href|src)\s*=\s*["']([^"']*)["']|url\(\s*["']?([^)"']*)""", re.I)


def check_logo(folder: Path, logo: str, result: Result) -> None:
    path = folder / logo
    if not path.is_file():
        result.fail("fly-template.toml", f"logo {logo} isn't a file in the folder", "Add the logo next to fly-template.toml, or fix its name.")
        return
    if logo.endswith(".png"):
        head = path.read_bytes()[:24]
        if len(head) < 24 or head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
            result.fail(logo, f"{logo} isn't a PNG file", "Save it as PNG, or use an SVG.")
            return
        width, height = struct.unpack(">II", head[16:24])
        if min(width, height) < 256:
            result.fail(logo, f"{logo} is {width}x{height} px, under 256 px", "Use a PNG at least 256 px wide and high, or an SVG.")
        return
    try:
        svg = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        # In UTF-16, say, a <script> element has a zero byte between its letters, which the rules below don't match.
        result.fail(logo, f"{logo} isn't UTF-8 text", "Save it as UTF-8.")
        return
    for pattern, does, fix in SVG_RULES:
        if pattern.search(svg):
            result.fail(logo, f"{logo} {does}", fix)
    if any("\\" in style.group(0) for style in SVG_STYLES.finditer(svg)):
        result.fail(logo, f"{logo} has a backslash in its CSS", "Write the CSS without \\ escapes.")
    for match in SVG_LINKS.finditer(svg):
        link = match.group(1) if match.group(1) is not None else match.group(2)
        if not (link.startswith("#") or SVG_INLINE_IMAGE.match(link)):
            result.fail(logo, f"{logo} loads {link[:60]}, outside the file", "Remove the link, or embed the image as a PNG or JPEG data: URL.")


def allowed_files(spec: dict, fly: dict | None) -> set[str]:
    """fly-template.toml, the README, the logo, the setup script, fly.toml and what it names.

    Each is a path as os.walk gives it, so ./sprite/setup.sh and sprite/setup.sh/ are sprite/setup.sh.
    """
    allowed = {"fly-template.toml", "README.md", "fly.toml", spec["logo"]}
    sprite = spec["targets"].get("sprite")
    if sprite:
        allowed.add(sprite["setup"])
    if fly is not None:
        if isinstance(fly.get("machine_config"), str):
            allowed.add(fly["machine_config"])
        for entry in as_list(fly.get("files")):
            if isinstance(entry, dict) and isinstance(entry.get("local_path"), str):
                allowed.add(entry["local_path"])
    return {posixpath.normpath(name) for name in allowed}


def check_files(folder: Path, spec: dict, fly: dict | None, result: Result) -> None:
    check_logo(folder, spec["logo"], result)

    sprite = spec["targets"].get("sprite")
    if sprite and not inside(folder, sprite["setup"]):
        result.fail("fly-template.toml", f"[targets.sprite] setup {sprite['setup']} isn't a file in the folder", 'Add the setup script, or fix its path, such as "sprite/setup.sh".')

    machine = "machine" in spec["targets"]
    has_fly = (folder / "fly.toml").is_file()
    if machine and not has_fly:
        result.fail("fly-template.toml", "[targets.machine] needs fly.toml in the folder", "Add fly.toml, or remove [targets.machine].")
    if has_fly and not machine:
        result.fail("fly.toml", "fly.toml is here, but there's no [targets.machine]", "Add [targets.machine], or remove fly.toml.")

    readme = folder / "README.md"
    if not readme.is_file():
        result.fail("README.md", "README.md is missing", "Add README.md, with the sections CONTRIBUTING.md lists.")
    # Bytes, not text: the dashboard reads the file as it is, so "## Last tested\r\n" isn't the heading.
    elif not re.search(r"^## Last tested$", readme.read_bytes().decode("utf-8", errors="replace"), re.M):
        result.fail("README.md", 'README.md has no "## Last tested" heading', 'Add a "## Last tested" section, as CONTRIBUTING.md describes.')

    if has_fly and fly is None:
        return  # fly.toml didn't parse, so the files it names aren't known.
    allowed = allowed_files(spec, fly)
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames.sort()
        for name in sorted(filenames):
            relative = Path(dirpath, name).relative_to(folder).as_posix()
            if relative not in allowed:
                result.fail(relative, f"{relative} isn't a file a template holds", "Remove it. Rule 8 in FORMAT.md lists what a template folder holds.")


# --- fly.toml and containers.json ---------------------------------------------


def as_list(value) -> list:
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def runs_shell(command: str | list) -> bool:
    """True when the command starts a shell that runs a string, such as `sh -c "…"`.

    After the shell's name it reads options up to the first word that isn't one,
    so `bash -O extglob -c "…"` counts and `bash script.sh -c` doesn't.
    """
    try:
        words = shlex.split(command) if isinstance(command, str) else [str(w) for w in command]
    except ValueError:
        words = command.split()
    for i, word in enumerate(words):
        shell = os.path.basename(word)
        if shell not in SHELLS:
            continue
        options = iter(words[i + 1:])
        for option in options:
            if option == "--" or len(option) < 2 or option[0] not in "-+":
                break
            if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*", option) or option.split("=")[0] in ("--command", "--init-command"):
                return True
            if shell == "fish" and option == "-C":
                return True
            if option in SHELL_OPTION_VALUE or re.fullmatch(r"[-+][A-Za-z]*[oO]", option):
                next(options, None)
    return False


def normal(path: str) -> str:
    """The path with `.`, `..` and repeated slashes resolved: //data/./x -> /data/x."""
    path = posixpath.normpath(path)
    # POSIX keeps a leading //, which Linux reads as /.
    return "/" + path.lstrip("/") if path.startswith("/") else path


def check_fly_toml(folder: Path, fly: dict, result: Result) -> None:
    file = "fly.toml"
    for key in ("app", "primary_region"):
        if key in fly:
            result.fail(file, f"fly.toml sets {key}", f"Remove {key}: the launch sets it.")
    # The dashboard adds the template's [env] to this table, so it must be one.
    if "env" in fly and not isinstance(fly["env"], dict):
        result.fail(file, "env must be an [env] table", 'Write it as one [env] table, with a NAME = "value" line for each variable.')

    build = fly.get("build") if isinstance(fly.get("build"), dict) else {}
    extra = sorted(set(build) - {"image"})
    if extra:
        names = ", ".join(extra)
        result.fail(file, f"[build] holds {names}", f"Remove {names}: nothing is built, so [build] holds only image.")
    image = build.get("image")
    if not isinstance(image, str):
        result.fail(file, "[build] has no image", 'Add image = "<name>:<tag>@sha256:<digest>" to [build].')
    elif not PINNED.search(image):
        result.fail(file, f"[build] image {image} isn't pinned by digest", "Add @sha256:<digest> after the tag: `docker buildx imagetools inspect <image>` prints it.")

    for name, table in TABLE_ALIASES.items():
        if name in fly:
            result.fail(file, f"fly.toml sets [{name}], flyctl's other name for [{table}]", f"Write it as [[{table}]] instead.")
    check_vm(fly, result)
    check_volumes(fly, result)

    if isinstance(fly.get("experimental"), dict) and "entrypoint" in fly["experimental"]:
        result.fail(file, "fly.toml sets [experimental] entrypoint", "Remove it, and run the image's own entrypoint.")

    processes = fly.get("processes") if isinstance(fly.get("processes"), dict) else {}
    for name, command in processes.items():
        if not isinstance(command, (str, list)):
            result.fail(file, f"[processes] {name} must be a command, not {type_word(command)}", f'Write the command as a string, such as {name} = "server --port 8080".')
        elif runs_shell(command):
            result.fail(file, f"[processes] {name} runs a shell", "Run the program directly with its arguments, and put settings in [env].")

    destinations = [
        normal(m["destination"])
        for m in as_list(fly.get("mounts"))
        if isinstance(m, dict) and isinstance(m.get("destination"), str)
    ]
    for entry in as_list(fly.get("files")):
        if not isinstance(entry, dict):
            continue
        if "local_path" in entry and not bare_file(folder, entry["local_path"]):
            result.fail(file, f"[[files]] local_path {as_written(entry['local_path'])} isn't a file name in the folder", 'Put the file next to fly.toml and give its name alone, such as local_path = "config.yaml".')
        guest = entry.get("guest_path")
        if not isinstance(guest, str) or not guest:
            continue
        for destination in destinations:
            if normal(guest) == destination or normal(guest).startswith(destination.rstrip("/") + "/"):
                result.fail(file, f"[[files]] guest_path {guest} is inside the volume at {destination}", "Write the file to a path outside the volume.")

    if "machine_config" in fly:
        name = fly["machine_config"]
        if not bare_file(folder, name):
            result.fail(file, f"machine_config {as_written(name)} isn't a file name in the folder", 'Put the file next to fly.toml and give its name alone, such as machine_config = "containers.json".')
        else:
            check_containers(folder, name, result)


def vm_tables(fly: dict) -> list[tuple[str, dict]]:
    """Each [vm] table with the name a message gives it: [vm] when there's one, else its number and its process groups, such as [[vm]] 2 (worker)."""
    vms = [vm if isinstance(vm, dict) else {} for vm in as_list(fly.get("vm"))]
    if len(vms) <= 1:
        return [("[vm]", vms[0] if vms else {})]
    tables = []
    for n, vm in enumerate(vms, 1):
        groups = vm.get("processes")
        named = isinstance(groups, list) and groups and all(isinstance(g, str) for g in groups)
        tables.append((f"[[vm]] {n} ({', '.join(groups)})" if named else f"[[vm]] {n}", vm))
    return tables


def check_vm(fly: dict, result: Result) -> None:
    """Each [vm] or [[vm]] has a size flyctl takes and a memory that fits it, as the dashboard reads them, and nothing that overrides them.

    So does [deploy] release_command_vm, which flyctl reads as it reads a [[vm]] table to size the Machine that runs the release command.
    """
    for label, vm in vm_tables(fly):
        check_vm_table(label, vm, result)
    deploy = fly.get("deploy")
    if isinstance(deploy, dict) and "release_command_vm" in deploy:
        vm = deploy["release_command_vm"]
        check_vm_table("[deploy] release_command_vm", vm if isinstance(vm, dict) else {}, result)


def check_vm_table(label: str, vm: dict, result: Result) -> None:
    for key, overridden in VM_OVERRIDES.items():
        if key in vm:
            result.fail("fly.toml", f"{label} sets {key}, which overrides {overridden}", "Set the Machine with size and memory only.")
    size, memory = vm.get("size"), vm.get("memory")
    match = MEMORY.fullmatch(memory) if isinstance(memory, str) else None
    if match is None or not isinstance(size, str):
        rule = "[vm] or [[vm]] needs a size and memory" if label == "[vm]" else f"{label} needs a size and memory"
        if "size" not in vm and "memory" not in vm:
            fix = 'Add [[vm]] with a size and memory' if label == "[vm]" else "Give it a size and memory"
            result.fail("fly.toml", rule, f'{fix}, such as size = "shared-cpu-1x" and memory = "512mb".')
            return
        fixes = []
        if "size" not in vm:
            fixes.append('Add a size, such as size = "shared-cpu-1x".')
        elif not isinstance(size, str):
            fixes.append('Write size as a string, such as size = "shared-cpu-1x".')
        if "memory" not in vm:
            fixes.append('Add a memory, such as memory = "512mb".')
        elif match is None:
            fixes.append('Write memory as a string in MB or GB, such as memory = "512mb".')
        result.fail("fly.toml", rule, " ".join(fixes))
        return
    if size not in MACHINE_SIZES:
        result.fail("fly.toml", f"{label} size {json.dumps(size, ensure_ascii=False)} isn't a shared-cpu or performance size flyctl takes", f"Use one of {', '.join(MACHINE_SIZES)}.")
        return
    kind, cpus = MACHINE_SIZES[size]
    low, high, step = MEMORY_MB_PER_CPU[kind]
    low, high = low * cpus, high * cpus
    mb = int(match[1]) * (1024 if match[2].lower() == "gb" else 1)
    if not (low <= mb <= high and mb % step == 0):
        nearest = min(max(round(mb / step) * step, low), high)
        result.fail("fly.toml", f"{label} memory {json.dumps(memory, ensure_ascii=False)} doesn't fit {size}, which takes {low} to {high} MB in steps of {step} MB", f'Set memory in that range, such as memory = "{nearest}mb", or pick a size that takes it.')


def check_volumes(fly: dict, result: Result) -> None:
    """Each volume's initial_size is in GB, as the dashboard prices it."""
    for mount in as_list(fly.get("mounts")):
        size = mount.get("initial_size", "1gb") if isinstance(mount, dict) else "1gb"
        if not isinstance(size, str):
            result.fail("fly.toml", "a volume's initial_size must be a string", 'Quote it, in whole GB, such as initial_size = "1gb".')
        elif not VOLUME_SIZE.fullmatch(size):
            result.fail("fly.toml", f"a volume's initial_size is in GB, not {json.dumps(size, ensure_ascii=False)}", 'Write it in whole GB, such as initial_size = "1gb".')


def is_public(fly: dict) -> bool:
    """True when fly.toml has [http_service], or a service with ports, as the dashboard reads it."""
    return "http_service" in fly or any(
        isinstance(service, dict) and as_list(service.get("ports")) for service in as_list(fly.get("services"))
    )


def check_ipv4(spec: dict, fly: dict, result: Result) -> None:
    if spec.get("ipv4") == "dedicated" and not is_public(fly):
        result.fail("fly-template.toml", "a dedicated ipv4 needs a public service", "Add an [http_service], or a [[services]] with ports, to fly.toml, or remove ipv4.")


def check_containers(folder: Path, name: str, result: Result) -> None:
    try:
        config = json.loads((folder / name).read_text())
    except (json.JSONDecodeError, UnicodeDecodeError) as err:
        result.fail(name, f"{name} isn't valid JSON: {err}", "Fix the syntax at the place shown.")
        return
    if not isinstance(config, dict) or not isinstance(config.get("containers"), list):
        result.fail(name, f'{name} must be a JSON object with a "containers" list', 'Write it as { "containers": [ … ] }, with an object for each container.')
        return
    for container in config["containers"]:
        if not isinstance(container, dict) or "image" not in container or container["image"] == ".":
            continue
        image = container["image"]
        if not isinstance(image, str) or not PINNED.search(image):
            result.fail(name, f"container {container.get('name')} image {image} isn't pinned by digest", "Add @sha256:<digest> after the tag: `docker buildx imagetools inspect <image>` prints it.")


# --- Template IDs --------------------------------------------------------------


def is_template_id(name: str) -> bool:
    """Lowercase letters, digits and single hyphens. /templates/<id>/deploy is the deploy page."""
    return bool(ID.fullmatch(name)) and name != "deploy"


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
    links = symlinks(folder)
    for link in links:
        what = f"{link} is a symlink" if link else f"the folder {folder.name} is a symlink"
        result.fail(link, what, SYMLINK_FIX)
    if links:
        return result
    spec, text = load_toml(folder, "fly-template.toml", result)
    if spec is None:
        return result
    result.failures.extend(check_schema(schema, spec))
    if result.failures:
        return result

    if not is_template_id(folder.name):
        result.fail("fly-template.toml", f"the folder name {folder.name} isn't a template ID", 'Rename the folder with lowercase letters, digits and single hyphens. "deploy" is reserved.')

    check_spec_rules(spec, text, result)
    check_copied_placeholders(folder, spec, result)

    fly = None
    if (folder / "fly.toml").is_file():
        fly, _ = load_toml(folder, "fly.toml", result)
    check_files(folder, spec, fly, result)
    if fly is None or "machine" not in spec["targets"]:
        return result

    check_fly_toml(folder, fly, result)
    check_ipv4(spec, fly, result)
    return result


# --- Which folders ------------------------------------------------------------


def every_folder(root: Path) -> list[Path]:
    return sorted(p.parent for p in root.glob("*/fly-template.toml"))


SYMLINK_FIX = "Replace the link with a copy of what it points to: a template holds no symlinks."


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
