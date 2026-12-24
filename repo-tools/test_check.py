"""Tests for repo-tools/check.py. Run from the repository root:

    python -m unittest discover -s repo-tools
"""

import datetime
import functools
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import struct
import threading
import time
import tomllib
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "repo-tools"))

import build_cases  # noqa: E402
import check  # noqa: E402

# The folder setUpModule builds the broken examples in.
BROKEN = Path()
# A fly.toml that passes check_fly_toml, for the specs to add to.
FLY_TOML = {"build": {"image": "a:1@sha256:" + "0" * 64}, "vm": [{"size": "shared-cpu-1x", "memory": "512mb"}]}
SCHEMA = json.loads(check.SCHEMA.read_text())


def setUpModule():
    global BROKEN
    # CI builds the examples with the command, and names their folder here.
    if folder := os.environ.get("BROKEN_EXAMPLES"):
        BROKEN = Path(folder).resolve()
        return
    built = tempfile.TemporaryDirectory()
    unittest.addModuleCleanup(built.cleanup)
    BROKEN = Path(built.name).resolve()
    build_cases.build(BROKEN)


def copy_example(name: str, into: str) -> Path:
    folder = Path(into, name)
    shutil.copytree(BROKEN / name, folder, symlinks=True)
    return folder


def copy_base(into: str) -> Path:
    return Path(shutil.copytree(build_cases.BASE, Path(into, "base")))


class BrokenExamples(unittest.TestCase):
    def setUp(self):
        self.cases = build_cases.cases()

    def test_each_example_says_what_refuses_it_or_that_it_passes_and_has_no_unknown_key(self):
        for name, case in self.cases.items():
            with self.subTest(name):
                if "passes" in case:
                    self.assertIs(case["passes"], True)
                    self.assertFalse({"script", "warning", "dashboard"} & set(case))
                else:
                    self.assertTrue({"script", "dashboard"} & set(case))
                self.assertLessEqual(set(case), {"script", "warning", "dashboard", "passes", "files", "remove", "symlinks"})

    def test_the_base_passes(self):
        self.assertEqual(check.check_template(build_cases.BASE, SCHEMA), check.Result())

    def test_each_file_in_an_example_differs_from_the_base(self):
        for name, case in self.cases.items():
            for path, value in case.get("files", {}).items():
                with self.subTest(name, path=path):
                    base = build_cases.BASE / path
                    self.assertFalse(base.is_file() and base.read_bytes() == build_cases.content(value))

    def test_each_example_gets_exactly_its_failure_and_its_warning(self):
        for name, case in self.cases.items():
            with self.subTest(name):
                result = check.check_template(BROKEN / name, SCHEMA)
                self.assertEqual([str(f) for f in result.failures], [case["script"]] if "script" in case else [])
                self.assertEqual([str(w) for w in result.warnings], [case["warning"]] if "warning" in case else [])

    def test_each_service_with_no_machine_target_is_named_in_one_warning(self):
        sprite, machine = {"recommended": "sprite", "sprite": {}}, {"recommended": "machine", "machine": {}}
        for services, targets, want in (
            ({"storage": "tigris"}, sprite, ["the template sets storage with no Machine target"]),
            ({"redis": "fixed-250mb", "postgres": "dev-256"}, sprite, ["the template sets postgres and redis with no Machine target"]),
            ({"postgres": "dev-256"}, machine, []),
        ):
            with self.subTest(services=services, targets=targets):
                result = check.Result()
                check.warn_undeployable({**services, "targets": targets}, result)
                self.assertEqual([w.rule.split(",")[0] for w in result.warnings], want)

    def test_a_single_mounts_or_vm_table_checks_as_a_list_of_one(self):
        # flyctl reads [mounts] and [vm] as [[mounts]] and [[vm]] with one entry.
        cases = (
            (ROOT, "uptime-kuma", []),
            (BROKEN, "files-in-volume", [self.cases["files-in-volume"]["script"]]),
        )
        with tempfile.TemporaryDirectory() as tmp:
            for parent, name, want in cases:
                with self.subTest(name):
                    folder = Path(tmp, name)
                    shutil.copytree(parent / name, folder, symlinks=True)
                    fly_toml = folder / "fly.toml"
                    single = re.sub(r"^\[\[(mounts|vm)\]\]$", r"[\1]", fly_toml.read_text(), flags=re.M)
                    self.assertRegex(single, r"(?ms)^\[mounts\]$.*^\[vm\]$")
                    fly_toml.write_text(single)
                    result = check.check_template(folder, SCHEMA)
                    self.assertEqual([str(f) for f in result.failures], want)

    def test_the_base_isnt_checked_as_one_of_the_repositorys_templates(self):
        self.assertNotIn(build_cases.BASE, check.every_folder(ROOT))


class Schema(unittest.TestCase):
    def nodes(self, node, path="#"):
        """Every subschema that describes a value, with its path."""
        if not isinstance(node, dict):
            return
        yield path, node
        for key in ("properties", "definitions"):
            for name, child in node.get(key, {}).items():
                yield from self.nodes(child, f"{path}/{key}/{name}")
        for key in ("items", "additionalProperties", "propertyNames"):
            yield from self.nodes(node.get(key), f"{path}/{key}")
        for key in ("oneOf",):
            for i, child in enumerate(node.get(key, [])):
                yield from self.nodes(child, f"{path}/{key}/{i}")

    def test_is_a_valid_draft_07_schema(self):
        self.assertEqual(SCHEMA["$schema"], "http://json-schema.org/draft-07/schema#")
        check.Draft7Validator.check_schema(SCHEMA)

    def test_every_field_has_a_description(self):
        for path, node in self.nodes(SCHEMA):
            if "$ref" not in node:
                with self.subTest(path):
                    self.assertIn("description", node)

    def test_every_x_rule_has_an_x_fix(self):
        def walk(node):
            if isinstance(node, dict):
                yield node
                for child in node.values():
                    yield from walk(child)
            elif isinstance(node, list):
                for child in node:
                    yield from walk(child)

        rules = [node for node in walk(SCHEMA) if "x-rule" in node]
        self.assertTrue(rules)
        for node in rules:
            with self.subTest(node["x-rule"]):
                self.assertIn("x-fix", node)

    def test_a_schema_failure_reports_every_schema_error_and_skips_the_other_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = copy_example("password-needs-max-bytes", tmp)
            (folder / "NOTES.md").write_text("A file no template holds.\n")
            spec = folder / "fly-template.toml"
            spec.write_text(spec.read_text().replace('"self-hosted"', '"database"'))
            failures = [f.rule for f in check.check_template(folder, SCHEMA).failures]
        self.assertEqual(failures, [
            'category = "database" isn\'t allowed',
            "[inputs.ADMIN_PASSWORD]: a password input needs max_bytes",
        ])


    def test_an_empty_field_is_filled_in_and_only_an_optional_one_removed(self):
        spec = tomllib.loads((build_cases.BASE / "fly-template.toml").read_text())
        spec["targets"]["machine"]["why"] = ""
        spec["steps"] = [{"title": ""}]
        spec["inputs"] = {"MODE": {"label": "", "type": "select", "options": []}}
        self.assertEqual([str(f) for f in check.check_schema(SCHEMA, spec)], [
            "fly-template.toml: [inputs.MODE] label is empty. Fix: Fill it in.",
            "fly-template.toml: [inputs.MODE] options is empty. Fix: Fill it in, or remove it.",
            "fly-template.toml: [[steps]] 1 title is empty. Fix: Fill it in.",
            "fly-template.toml: [targets.machine] why is empty. Fix: Fill it in.",
        ])

    def test_patterns_read_dollar_as_the_end_as_json_schema_does_so_a_final_newline_is_refused(self):
        # One value that matches each pattern. Python's $ also matches before a final newline; ECMA-262's, Taplo's and the dashboard's don't.
        valid = {
            "#/properties/logo": "logo.svg",
            "#/properties/website": "https://example.com",
            "#/properties/source": "https://github.com/example/demo",
            "#/properties/postgres/oneOf/0": "dev-256",
            "#/properties/postgres/oneOf/1/properties/plan": "dev-256",
            "#/properties/postgres/oneOf/1/properties/extensions/items": "vector",
            "#/properties/redis/oneOf/0": "fixed-250mb",
            "#/properties/redis/oneOf/1/properties/plan": "fixed-250mb",
            "#/properties/secrets/propertyNames": "SECRET_KEY",
            "#/properties/env/propertyNames": "APP_URL",
            "#/properties/inputs/propertyNames": "ADMIN_EMAIL",
            "#/definitions/input/properties/link": "https://example.com/keys",
            "#/definitions/step/properties/link": "${app.url}/setup",
        }
        patterns = {path: node["pattern"] for path, node in self.nodes(SCHEMA) if "pattern" in node}
        self.assertEqual(set(patterns), set(valid))
        for path, pattern in patterns.items():
            validator = check.Validator({"pattern": pattern})
            with self.subTest(path):
                self.assertTrue(validator.is_valid(valid[path]))
                self.assertEqual(validator.is_valid(valid[path] + "\n"), not pattern.endswith("$"))
        self.assertTrue(check.Validator({"pattern": r"^[$]\$$"}).is_valid("$$"))
        self.assertFalse(check.Validator({"pattern": r"^[$]\$$"}).is_valid("$$\n"))

    def test_a_link_is_an_http_or_https_url_or_starts_with_the_apps_url(self):
        cases = {
            "https://example.com/keys": True,
            "http://localhost:9119": True,
            "javascript:alert(1)": False,
            "JavaScript:alert(1)": False,
            " https://example.com": False,
            "data:text/html,<script>alert(1)</script>": False,
            "//example.com": False,
            "http:example.com": False,
            "${app.host}/setup": False,
        }
        # The dashboard fills ${app.url} in a step's link, and shows an input's link as written.
        for table, app_url in (("input", False), ("step", True)):
            validator = check.Validator(SCHEMA["definitions"][table]["properties"]["link"])
            for link, ok in {**cases, "${app.url}/setup": app_url}.items():
                with self.subTest(table=table, link=link):
                    self.assertEqual(validator.is_valid(link), ok)

    def test_an_input_written_as_a_value_gets_its_own_header(self):
        spec = tomllib.loads((build_cases.BASE / "fly-template.toml").read_text())
        spec["inputs"] = {"FOO": "x"}
        self.assertEqual([str(f) for f in check.check_schema(SCHEMA, spec)], [
            "fly-template.toml: [inputs] FOO must be a table, not a string. Fix: Give it its own [inputs.FOO] header, with label and type on the lines below.",
        ])

    def test_a_date_or_time_is_shown_as_toml_writes_it(self):
        spec = tomllib.loads((build_cases.BASE / "fly-template.toml").read_text())
        cases = {
            "category = 2024-01-01": "category = 2024-01-01 isn't allowed",
            "category = { since = 2024-01-01 }": "category = { since = 2024-01-01 } isn't allowed",
            '[inputs.FOO]\nlabel = "Foo"\ntype = 2024-01-01': "[inputs.FOO] type = 2024-01-01 isn't allowed",
            "ipv4 = 07:30:00": "ipv4 = 07:30:00 isn't allowed",
            "ipv4 = [07:30:00]": "ipv4 = [07:30:00] isn't allowed",
            "format = 2024-01-01T07:30:00Z": "format = 2024-01-01T07:30:00+00:00 isn't allowed",
            "summary = 07:30:00": "summary must be a string, not a time",
            "summary = 2024-01-01": "summary must be a string, not a date",
        }
        for toml, want in cases.items():
            with self.subTest(toml):
                failures = check.check_schema(SCHEMA, {**spec, **tomllib.loads(toml)})
                self.assertEqual([f.rule for f in failures], [want])


class TemplateId(unittest.TestCase):
    def test_is_template_id(self):
        cases = {
            "uptime-kuma": True,
            "n8n": True,
            "deploy": False,
            "Uptime-Kuma": False,
            "uptime_kuma": False,
            "uptime--kuma": False,
            "-kuma": False,
            "kuma-": False,
        }
        self.assertEqual({c: check.is_template_id(c) for c in cases}, cases)


class Placeholders(unittest.TestCase):
    def test_every_placeholder_in_format_md_is_known_with_its_secrecy(self):
        rows = [
            line for line in (ROOT / "FORMAT.md").read_text().splitlines()
            if line.startswith("| `${")
        ]
        self.assertTrue(rows)
        for row in rows:
            cells = [c.strip() for c in row.strip("|").split("|")]
            secret = cells[-1] == "yes"
            for placeholder in re.findall(r"`\$\{([^}]+)\}`", cells[0]):
                inner = placeholder.replace(":N", ":8")
                with self.subTest(placeholder):
                    kind = check.kind(inner)
                    self.assertIsNotNone(kind)
                    self.assertEqual(kind in check.SECRET_KINDS, secret)

    def test_each_place_takes_only_its_kinds_of_placeholder(self):
        examples = {
            "random": "${random:8}", "hex": "${hex:8}", "app": "${app.url}", "secrets": "${secrets.S}",
            "postgres": "${postgres.host}", "postgres_secret": "${postgres.url}", "redis_secret": "${redis.url}",
            "storage": "${storage.bucket}", "storage_secret": "${storage.access_key_id}",
        }
        services = {"random", "hex", "postgres", "postgres_secret", "redis_secret", "storage", "storage_secret"}
        # Every string field FORMAT.md lists. Only the places the dashboard fills take any kind.
        allowed = {
            ("secrets", "V"): {"app"} | services,
            ("env", "V"): {"app", "postgres", "storage"},
            ("inputs", "I", "default"): {"random", "hex"},
            ("steps", 0, "copy"): {"app", "secrets"},
            ("steps", 0, "link"): {"app"},
            ("name",): set(),
            ("summary",): set(),
            ("website",): set(),
            ("source",): set(),
            ("postgres", "plan"): set(),
            ("postgres", "extensions", 0): set(),
            ("redis", "plan"): set(),
            ("targets", "machine", "why"): set(),
            ("targets", "sprite", "why"): set(),
            ("targets", "sprite", "setup"): set(),
            ("inputs", "I", "label"): set(),
            ("inputs", "I", "help"): set(),
            ("inputs", "I", "link"): set(),
            ("inputs", "I", "link_text"): set(),
            ("inputs", "I", "options", 0, "label"): set(),
            ("inputs", "I", "options", 0, "value"): set(),
            ("steps", 0, "title"): set(),
            ("steps", 0, "text"): set(),
            ("steps", 0, "link_text"): set(),
        }
        for path, kinds in allowed.items():
            for kind, placeholder in examples.items():
                spec = {
                    "postgres": {"plan": "dev-256", "extensions": ["vector"]}, "redis": {"plan": "fixed-250mb"}, "storage": "tigris",
                    "secrets": {"S": "x"}, "inputs": {"I": {"options": [{"label": "L", "value": "v"}]}},
                    "targets": {"machine": {}, "sprite": {}}, "steps": [{"title": "T"}],
                }
                table = spec
                for part in path[:-1]:
                    table = table.setdefault(part, {}) if isinstance(part, str) else table[part]
                table[path[-1]] = placeholder
                result = check.Result()
                check.check_placeholders(spec, result)
                with self.subTest(path=path, placeholder=placeholder):
                    self.assertEqual(result.failures == [], kind in kinds, result.failures)
                    if not kinds:
                        self.assertEqual([f.rule for f in result.failures], [f"{check.where(spec, list(path))}: {placeholder} isn't filled in here"])

    def test_text_that_isnt_a_placeholder_is_refused_only_where_placeholders_are_filled(self):
        for path, refused in ((("name",), False), (("steps", 0, "text"), False), (("inputs", "I", "help"), False), (("env", "V"), True), (("steps", 0, "copy"), True)):
            spec = {"inputs": {"I": {}}, "steps": [{"title": "T"}], "name": "N"}
            table = spec
            for part in path[:-1]:
                table = table.setdefault(part, {}) if isinstance(part, str) else table[part]
            table[path[-1]] = "cd ${HOME}"
            result = check.Result()
            check.check_placeholders(spec, result)
            with self.subTest(path=path):
                self.assertEqual([f.rule.split(": ", 1)[1] for f in result.failures], ["${HOME} isn't a placeholder"] if refused else [])

    def test_an_unclosed_placeholder_is_refused_where_placeholders_are_filled(self):
        filled = {("secrets", "V"), ("env", "V"), ("inputs", "I", "default"), ("steps", 0, "copy"), ("steps", 0, "link")}
        shown = {("name",), ("steps", 0, "text"), ("inputs", "I", "help")}
        values = {"${random:64": "${random:64", "https://x/${hex:8 y": "${hex:8", "a ${": "${", "${random:8}${hex:8": "${hex:8"}
        for path in filled | shown:
            for value, start in values.items():
                spec = {"inputs": {"I": {}}, "steps": [{"title": "T"}], "name": "N"}
                table = spec
                for part in path[:-1]:
                    table = table.setdefault(part, {}) if isinstance(part, str) else table[part]
                table[path[-1]] = value
                result = check.Result()
                check.check_placeholders(spec, result)
                rules = [f.rule for f in result.failures if "random:8}" not in f.rule]
                with self.subTest(path=path, value=value):
                    self.assertEqual(rules, [f"{check.where(spec, list(path))}: {start} has no closing }}"] if path in filled else [])

    def test_a_placeholder_in_about_md_or_a_file_the_dashboard_sends_as_it_is_fails_and_shell_text_passes(self):
        placeholders = ["${app.url}", "${random:8}", "${secrets.S}", "${postgres.url}", "${storage.bucket}"]
        shell = 'echo "$HOME ${HOME} ${PORT:-8080} ${app} ${random} ${hex:x} ${APP_URL}"\n'
        spec = {"targets": {"machine": {}, "sprite": {"setup": "sprite/setup.sh"}}}
        fly = 'machine_config = "containers.json"\n[[files]]\nlocal_path = "app.conf"\n'
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "sprite").mkdir()
            for name in ("containers.json", "app.conf", "sprite/setup.sh", "about.md"):
                (folder / name).write_text(shell)
            (folder / "fly.toml").write_text(fly + f"[env]\nSHELL = {json.dumps(shell)}\n")
            result = check.Result()
            check.check_copied_placeholders(folder, spec, result)
            self.assertEqual(result.failures, [])

            for placeholder in placeholders:
                with self.subTest(placeholder):
                    for name in ("containers.json", "app.conf", "sprite/setup.sh", "about.md"):
                        (folder / name).write_text(f"x {placeholder} y\n")
                    (folder / "fly.toml").write_text(fly + f'[env]\nURL = "{placeholder}"\n')
                    result = check.Result()
                    check.check_copied_placeholders(folder, spec, result)
                    self.assertEqual([(f.file, f.rule, f.fix) for f in result.failures], [
                        ("fly.toml", f"[env] URL: {placeholder} isn't filled in here", check.COPIED_FIX),
                        ("containers.json", f"containers.json holds {placeholder}, which isn't filled in there", check.COPIED_FIX),
                        ("app.conf", f"app.conf holds {placeholder}, which isn't filled in there", check.COPIED_FIX),
                        ("sprite/setup.sh", f"sprite/setup.sh holds {placeholder}, which isn't filled in there", check.SETUP_FIX),
                        ("about.md", f"about.md holds {placeholder}, which isn't filled in there", check.ABOUT_FIX),
                    ])

    def test_a_placeholder_anywhere_in_fly_toml_fails_not_only_in_env(self):
        fly = '[build.args]\nURL = "${app.url}"\n[[services]]\nprocesses = ["app", "${app.name}"]\n'
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "fly.toml").write_text(fly)
            result = check.Result()
            check.check_copied_placeholders(Path(tmp), {"targets": {"machine": {}}}, result)
        self.assertEqual([(f.file, f.rule, f.fix) for f in result.failures], [
            ("fly.toml", "[build.args] URL: ${app.url} isn't filled in here", check.COPIED_FIX),
            ("fly.toml", "[[services]] 1 processes 2: ${app.name} isn't filled in here", check.COPIED_FIX),
        ])

    def test_a_fly_toml_comment_or_a_file_outside_the_folder_isnt_read_for_placeholders(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp, "t")
            folder.mkdir()
            Path(tmp, "outside.json").write_text("${app.url}\n")
            (folder / "fly.toml").write_text('# URL = "${app.url}"\nmachine_config = "../outside.json"\n')
            result = check.Result()
            check.check_copied_placeholders(folder, {"targets": {"machine": {}}}, result)
            self.assertEqual(result.failures, [])

    def test_random_and_hex_lengths_run_from_1_to_999_in_ascii_digits(self):
        self.assertEqual(
            [check.kind(f"random:{n}") for n in ("0", "1", "999", "1000", "x", "1\u0663", "\uff11")],
            [None, "random", "random", None, None, None, None],
        )


class Shell(unittest.TestCase):
    def test_runs_shell(self):
        cases = {
            "sh -c 'exec app'": True,
            "/bin/bash -lc 'exec app'": True,
            "bash -ec 'exec app'": True,
            "sh -e -c 'exec app'": True,
            "bash --login -c 'exec app'": True,
            "bash -O extglob -c 'exec app'": True,
            "bash -eo pipefail -c 'exec app'": True,
            "/usr/bin/env bash -c 'exec app'": True,
            "ksh -c 'exec app'": True,
            "mksh -c 'exec app'": True,
            "fish -c 'exec app'": True,
            "fish --command='exec app'": True,
            "fish -C 'exec app'": True,
            "bash -C script.sh": False,
            "app serve --port 8080": False,
            "bash script.sh": False,
            "bash script.sh -c": False,
            "bash -- -c": False,
            "ssh -c aes128-ctr host": False,
            "postgres -c config_file=/etc/postgresql.conf": False,
            "docker-entrypoint.sh postgres -c shared_buffers=128MB": False,
        }
        self.assertEqual({c: check.runs_shell(c) for c in cases}, cases)

    def test_a_command_as_a_list(self):
        self.assertTrue(check.runs_shell(["sh", "-c", "exec app"]))
        self.assertFalse(check.runs_shell(["app", "-c", "x"]))

    def test_a_command_that_isnt_a_string_or_a_list_is_its_own_failure(self):
        result = check.Result()
        check.check_fly_toml(Path("."), FLY_TOML | {"processes": {"app": 5}}, result)
        self.assertEqual([f.rule for f in result.failures], ["[processes] app must be a command, not an integer"])


class Files(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name, "demo")
        self.folder.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def logo_rules(self, name, data):
        path = self.folder / name
        path.write_bytes(data if isinstance(data, bytes) else data.encode())
        result = check.Result()
        check.check_logo(self.folder, name, result)
        return [f.rule.removeprefix(f"{name} ") for f in result.failures]

    def test_svg(self):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">{}</svg>'
        doctype = '<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">'
        doctype_1_0 = '<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 20010904//EN" "http://www.w3.org/TR/2001/REC-SVG-20010904/DTD/svg10.dtd">'
        png = "data:image/png;base64,iVBORw0KGgo="
        reference = "has a numeric character reference, such as &#117;"
        cases = {
            '<rect width="4" height="4"/>': [],
            '<use href="#a"/><use xlink:href="#b"/>': [],
            '<rect style="fill:url(#g)"/><style>.a{fill:url( "#g" )}</style>': [],
            '<set attributeName="fill" to="red"/>': [],
            '<foreignObject requiredExtensions="http://ns.adobe.com/AdobeIllustrator/10.0/" width="1">\n</foreignObject>': [],
            '<foreignObject width="1"/>': [],
            '<foreignObject width="1" />': [],
            '<foreignObject title="a > b"/>': [],
            '<foreignObject title="a/>b"><div>hi</div></foreignObject>': ["holds a <foreignObject> element with content"],
            "<foreignObject title='/>'>hi</foreignObject>": ["holds a <foreignObject> element with content"],
            '<foreignObject width="1">\u00a0</foreignObject>': ["holds a <foreignObject> element with content"],
            "<script>alert(1)</script>": ["holds a <script> element"],
            "<SCRIPT>alert(1)</SCRIPT>": ["holds a <script> element"],
            "<svg:script>alert(1)</svg:script>": ["holds a <script> element"],
            "<a-b:script>alert(1)</a-b:script>": ["holds a <script> element"],
            "<a.b:script>alert(1)</a.b:script>": ["holds a <script> element"],
            "<_é1:script>alert(1)</_é1:script>": ["holds a <script> element"],
            '<a-b:foreignObject width="1"></a-b:foreignObject>': [],
            '<a.b:foreignObject width="9"><div>hi</div></a.b:foreignObject>': ["holds a <foreignObject> element with content"],
            "<a-b:style>.a{fill:u\\72l(x)}</a-b:style>": ["has a backslash in its CSS"],
            '<a-b:set attributeName="x.y:href" to="https://example.com/x.png"/>': ["animates a link"],
            '<set to="a>b" attributeName="href"/>': ["animates a link"],
            '<set to="attributeName=\'href\'" attributeName="fill"/>': [],
            # The style ends at its closing tag, prefix and all, so the backslash after it is text, not CSS.
            "<a-b:style>.a{fill:red}</a-b:style><text>a\\b</text>": [],
            "<style>.a{fill:red}</style><text>a\\b</text>": [],
            '<rect onload="alert(1)"/>': ["has an on… event attribute"],
            '<rect ONCLICK = "alert(1)"/>': ["has an on… event attribute"],
            '<foreignObject width="9"><div>hi</div></foreignObject>': ["holds a <foreignObject> element with content"],
            "<style>@import 'x.css';</style>": ["has a CSS @import"],
            "<style>.a{fill:u\\72l(x)}</style>": ["has a backslash in its CSS"],
            '<rect style="fill:u\\72l(x)"/>': ["has a backslash in its CSS"],
            '<animate attributeName="href" values="https://example.com/x.png"/>': ["animates a link"],
            "<set attributeName='xlink:href' to='https://example.com/x.png'/>": ["animates a link"],
            '<image src="https://example.com/x.png"/>': ["loads https://example.com/x.png, outside the file"],
            '<image href="https://example.com/x.png"/>': ["loads https://example.com/x.png, outside the file"],
            '<image xlink:href="https://example.com/x.png"/>': ["loads https://example.com/x.png, outside the file"],
            '<rect style="fill:url(https://example.com/p.svg#p)"/>': ["loads https://example.com/p.svg#p, outside the file"],
            # The XML parser decodes each of these before the browser reads it.
            '<rect style="fill:&#117;rl(https://example.com/p.svg#p)"/>': [reference],
            "<style>&#64;import 'x.css';</style>": [reference],
            '<set attributeName="&#x68;ref" to="https://example.com/x.png"/>': [reference],
            "<style>.a{fill:u&#92;72l(x)}</style>": [reference],
            "<text>&#169; Example</text>": [reference],
            "<text>&lt;&amp;&gt;</text>": [],
        }
        for body, want in cases.items():
            with self.subTest(body):
                self.assertEqual(self.logo_rules("logo.svg", svg.format(body)), want)
        declarations = {
            doctype + svg.format(""): [],
            doctype_1_0 + svg.format(""): [],
            doctype.replace(" svg PUBLIC ", "\nsvg\n  PUBLIC\n").replace(">", "\n>") + svg.format(""): [],
            doctype_1_0.replace('" "', '"\r\n\t"') + svg.format(""): [],
            # No spec has these: a made-up SVG 1.0 name, one version's name with the other's URL, and another case.
            doctype.replace("1.1", "1.0").replace("svg11", "svg10") + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
            doctype.replace("SVG 1.1", "SVG 20010904") + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
            doctype_1_0.replace("SVG 20010904", "SVG 1.1") + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
            doctype.replace("W3C", "w3c") + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
            '<!DOCTYPE svg [<!ENTITY a "aaaa">]>' + svg.format("&a;"): ["declares an entity or a DOCTYPE of its own"],
            '<!DOCTYPE svg SYSTEM "https://example.com/x.dtd">' + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
            doctype.replace(">", ' [<!ENTITY a "aaaa">]>') + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
            doctype.replace(">", " []>") + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
            doctype_1_0.replace(">", " []>") + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
            doctype.replace(" svg ", "\u00a0svg ") + svg.format(""): ["declares an entity or a DOCTYPE of its own"],
        }
        for text, want in declarations.items():
            with self.subTest(text):
                self.assertEqual(self.logo_rules("logo.svg", text), want)

    def test_svg_data_urls_may_hold_only_raster_images(self):
        cases = {
            "data:image/png;base64,iVBO": True,
            "data:image/jpeg;base64,/9j/": True,
            "data:image/gif;base64,R0lG": True,
            "data:image/webp;base64,UklG": True,
            "DATA:IMAGE/PNG,x": True,
            "data:image/svg+xml;base64,PHN2Zz4=": False,
            "data:text/html,<script>alert(1)</script>": False,
            "data:,hello": False,
            "data:image/pngx,x": False,
        }
        for url, ok in cases.items():
            with self.subTest(url):
                rules = self.logo_rules("logo.svg", f'<svg><image href="{url}"/></svg>')
                self.assertEqual(rules == [], ok, rules)

    def test_png(self):
        def png(width, height):
            return check.PNG_SIGNATURE + b"\x00\x00\x00\rIHDR" + struct.pack(">II", width, height) + b"\x08\x02\x00\x00\x00"

        small = "is {}x{} px, under 256 px"
        cases = {
            png(256, 256): [],
            png(4096, 300): [],
            png(255, 256): [small.format(255, 256)],
            png(256, 255): [small.format(256, 255)],
            png(1000, 10): [small.format(1000, 10)],
            b"GIF89a" + png(256, 256)[6:]: ["isn't a PNG file"],
            png(256, 256).replace(b"IHDR", b"IDAT"): ["isn't a PNG file"],
        }
        for data, want in cases.items():
            with self.subTest(data[16:24]):
                self.assertEqual(self.logo_rules("logo.png", data), want)
        for length in range(0, 24):
            with self.subTest(length=length):
                self.assertEqual(self.logo_rules("logo.png", png(256, 256)[:length]), ["isn't a PNG file"])

    def test_a_setup_path_names_a_file_inside_the_folder(self):
        (self.folder / "sprite").mkdir()
        (self.folder / "sprite" / "setup.sh").write_text("echo\n")
        Path(self.tmp.name, "setup.sh").write_text("echo\n")
        cases = {
            "sprite/setup.sh": True,
            "../setup.sh": False,
            "sprite/../../setup.sh": False,
            "sprite/../sprite/setup.sh": False,
            "./sprite/setup.sh": False,
            "sprite//setup.sh": False,
            "/sprite/setup.sh": False,
            "sprite\\setup.sh": False,
            "sprite/missing.sh": False,
            "sprite": False,
        }
        self.assertEqual({c: check.inside(self.folder, c) for c in cases}, cases)

    def test_a_file_the_template_names_by_another_spelling_of_its_path_isnt_one_to_remove(self):
        example = copy_example("setup-missing", self.tmp.name)
        (example / "sprite").mkdir()
        (example / "sprite" / "setup.sh").write_text("echo\n")
        fly_template = (example / "fly-template.toml").read_text()
        for setup in ("./sprite/setup.sh", "sprite/../sprite/setup.sh", "sprite/setup.sh/", "sprite//setup.sh"):
            with self.subTest(setup):
                (example / "fly-template.toml").write_text(fly_template.replace('"sprite/setup.sh"', json.dumps(setup)))
                self.assertEqual([f.rule for f in check.check_template(example, SCHEMA).failures], [
                    f"[targets.sprite] setup {setup} isn't a file in the folder",
                ])
        fly = {"machine_config": "./containers.json", "files": [{"local_path": "conf/../app.conf"}, {"local_path": "data.json/"}]}
        self.assertEqual(check.allowed_files({"logo": "logo.svg", "targets": {}}, fly), {
            "fly-template.toml", "README.md", "about.md", "fly.toml", "logo.svg", "containers.json", "app.conf", "data.json",
        })

    def test_a_fly_toml_that_isnt_utf8_skips_only_the_unexpected_file_check(self):
        example = copy_example("fly-toml-invalid", self.tmp.name)
        fly = (example / "fly.toml").read_text().replace("5204\n", '5204"\n', 1)
        (example / "fly.toml").write_bytes(fly.encode().replace(b"[[vm]]", b"# \xff\n[[vm]]"))
        (example / "logo.svg").unlink()
        self.assertEqual([f.rule for f in check.check_template(example, SCHEMA).failures], [
            "fly.toml isn't UTF-8 text",
            "logo logo.svg isn't a file in the folder",
        ])

    def link(self, name, target):
        os.symlink(target, self.folder / name)

    def test_symlinks_are_refused_before_anything_is_read(self):
        example = copy_example("svg-script", self.tmp.name)
        shutil.move(example / "logo.svg", Path(self.tmp.name, "outside.svg"))
        os.symlink("../outside.svg", example / "logo.svg")
        os.symlink("/etc", example / "config")
        # The linked fly-template.toml fails the schema, which would show if it were read.
        outside = Path(self.tmp.name, "outside.toml")
        outside.write_text((example / "fly-template.toml").read_text().replace("format = 1", "format = 2"))
        (example / "fly-template.toml").unlink()
        os.symlink("../outside.toml", example / "fly-template.toml")
        failures = [str(f) for f in check.check_template(example, SCHEMA).failures]
        self.assertEqual(failures, [
            "config: config is a symlink. Fix: Replace the link with a copy of what it points to: a template holds no symlinks.",
            "fly-template.toml: fly-template.toml is a symlink. Fix: Replace the link with a copy of what it points to: a template holds no symlinks.",
            "logo.svg: logo.svg is a symlink. Fix: Replace the link with a copy of what it points to: a template holds no symlinks.",
        ])

    def test_a_symlink_deep_inside_a_template_is_refused_and_not_followed(self):
        example = copy_base(self.tmp.name)
        (example / "config" / "nested").mkdir(parents=True)
        os.symlink("../../README.md", example / "config" / "nested" / "README.md")
        outside = Path(self.tmp.name, "outside")
        outside.mkdir()
        (outside / "file.txt").write_text("x\n")
        os.symlink(outside, example / "config" / "linked")
        self.assertEqual(
            [(f.file, f.rule) for f in check.check_template(example, SCHEMA).failures],
            [("config/linked", "config/linked is a symlink"), ("config/nested/README.md", "config/nested/README.md is a symlink")],
        )

    def test_a_symlinked_template_folder_is_refused(self):
        example = copy_base(self.tmp.name)
        os.symlink(example, Path(self.tmp.name, "alias"))
        self.assertEqual(
            [(f.file, f.rule) for f in check.check_template(Path(self.tmp.name, "alias"), SCHEMA).failures],
            [("", "the folder alias is a symlink")],
        )

    def test_a_readme_with_crlf_line_ends_has_no_last_tested_heading(self):
        for readme, ok in (("# A\n\n## Last tested\n", True), ("# A\r\n\r\n## Last tested\r\n", False), ("# A\n\n## Last tested", True)):
            example = copy_base(self.tmp.name)
            (example / "README.md").write_bytes(readme.encode())
            with self.subTest(readme):
                self.assertEqual(check.check_template(example, SCHEMA).failures == [], ok)
            shutil.rmtree(example)


class FlyToml(unittest.TestCase):
    def failures(self, fly):
        result = check.Result()
        check.check_fly_toml(Path("."), FLY_TOML | fly, result)
        return [f.rule for f in result.failures]

    def test_env_is_one_table(self):
        cases = {
            '[env]\nA = "1"': [],
            '[[env]]\nA = "1"': ["env must be an [env] table"],
            'env = "A=1"': ["env must be an [env] table"],
            "env = 2024-01-01": ["env must be an [env] table"],
        }
        for toml, want in cases.items():
            with self.subTest(toml):
                self.assertEqual(self.failures(tomllib.loads(toml)), want)

    def test_vm_has_a_size_flyctl_takes_and_memory_that_fits_it(self):
        needs = "[vm] or [[vm]] needs a size and memory"
        cases = {
            ("shared-cpu-1x", "256mb"): None,
            ("shared-cpu-1x", "2048MB"): None,
            ("shared-cpu-1x", "2Gb"): None,
            ("shared-cpu-1x", "0512mb"): None,
            ("shared-cpu-8x", "16gb"): None,
            ("performance-1x", "2gb"): None,
            ("performance-2x", "5gb"): None,
            ("performance-16x", "128gb"): None,
            ("shared-cpu-1x", "0mb"): "low",
            ("shared-cpu-2x", "256mb"): "low",
            ("performance-2x", "2gb"): "low",
            ("shared-cpu-1x", "2304mb"): "high",
            ("performance-1x", "9gb"): "high",
            ("shared-cpu-4x", "1100mb"): "step",
            ("performance-2x", "4608mb"): "step",
            ("shared-cpu-3x", "512mb"): "size",
            ("performance-cpu-1x", "2gb"): "size",
            ("Shared-cpu-1x", "512mb"): "size",
            ("a10", "32gb"): "size",
            (None, "512mb"): needs,
            ("shared-cpu-1x", None): needs,
            (None, None): needs,
            (1, "512mb"): needs,
            ("shared-cpu-1x", 512): needs,
            ("shared-cpu-1x", "512"): needs,
            ("shared-cpu-1x", "512m"): needs,
            ("shared-cpu-1x", "512 mb"): needs,
            ("shared-cpu-1x", "1.5gb"): needs,
            ("shared-cpu-1x", "512mb\n"): needs,
            ("shared-cpu-1x", "\uff15\uff11\uff12mb"): needs,
        }
        for (size, memory), want in cases.items():
            vm = {k: v for k, v in (("size", size), ("memory", memory)) if v is not None}
            with self.subTest(size=size, memory=memory):
                rules = self.failures({"vm": [vm]})
                if want in (None, needs):
                    self.assertEqual(rules, [want] if want else [])
                elif want == "size":
                    self.assertEqual(rules, [f"[vm] size {json.dumps(size)} isn't a shared-cpu or performance size flyctl takes"])
                else:
                    self.assertEqual(len(rules), 1)
                    self.assertRegex(rules[0], rf"\A\[vm\] memory {re.escape(json.dumps(memory))} doesn't fit {size}, which takes ")

    def test_each_vm_key_that_overrides_size_or_memory_is_refused(self):
        overrides = {"cpus": (2, "size"), "cpu_kind": ("performance", "size"), "memory_mb": (1024, "memory"), "gpus": (1, "size"), "gpu_kind": ("a10", "size")}
        self.assertEqual(set(overrides), set(check.VM_OVERRIDES))
        for key, (value, overridden) in overrides.items():
            with self.subTest(key):
                rules = self.failures({"vm": [{"size": "shared-cpu-1x", "memory": "512mb", key: value}]})
                self.assertEqual(rules, [f"[vm] sets {key}, which overrides {overridden}"])

    def test_vm_ranges_are_per_cpu_times_the_cpu_count(self):
        for size, (kind, cpus) in check.MACHINE_SIZES.items():
            low, high, step = {"shared": (256, 2048, 256), "performance": (2048, 8192, 1024)}[kind]
            for mb, ok in ((low * cpus - step, False), (low * cpus, True), (high * cpus, True), (high * cpus + step, False), (low * cpus + step // 2, False)):
                with self.subTest(size=size, mb=mb):
                    self.assertEqual(self.failures({"vm": [{"size": size, "memory": f"{mb}mb"}]}) == [], ok)

    def test_a_missing_vm_needs_one(self):
        self.assertEqual(self.failures({"vm": {"size": "shared-cpu-1x", "memory": "128mb"}}), ["[vm] memory \"128mb\" doesn't fit shared-cpu-1x, which takes 256 to 2048 MB in steps of 256 MB"])
        for vm in ([], None, ["shared-cpu-1x"]):
            with self.subTest(vm=vm):
                fly = dict(FLY_TOML)
                if vm is None:
                    del fly["vm"]
                else:
                    fly["vm"] = vm
                result = check.Result()
                check.check_fly_toml(Path("."), fly, result)
                self.assertEqual([f.rule for f in result.failures], ["[vm] or [[vm]] needs a size and memory"])

    def test_every_vm_table_is_checked_and_named_by_number_and_process_groups_when_there_are_several(self):
        app = {"processes": ["app"], "size": "shared-cpu-1x", "memory": "512mb"}
        worker = {"processes": ["worker"], "size": "shared-cpu-1x", "memory": "512mb"}
        cases = [
            ([app, worker], []),
            ([app, worker | {"cpus": 16}], ["[[vm]] 2 (worker) sets cpus, which overrides size"]),
            ([app, worker | {"size": "a10"}], ['[[vm]] 2 (worker) size "a10" isn\'t a shared-cpu or performance size flyctl takes']),
            ([app, worker | {"memory": "128mb"}], ['[[vm]] 2 (worker) memory "128mb" doesn\'t fit shared-cpu-1x, which takes 256 to 2048 MB in steps of 256 MB']),
            ([app, {"processes": ["worker"]}], ["[[vm]] 2 (worker) needs a size and memory"]),
            ([app, worker | {"processes": ["worker", "cron"], "gpus": 1}], ["[[vm]] 2 (worker, cron) sets gpus, which overrides size"]),
            ([app | {"cpus": 2}, worker], ["[[vm]] 1 (app) sets cpus, which overrides size"]),
            ([app, {"size": "shared-cpu-1x", "memory": "512mb", "cpus": 2}], ["[[vm]] 2 sets cpus, which overrides size"]),
            ([app, worker | {"processes": [1]}, "x"], ["[[vm]] 3 needs a size and memory"]),
        ]
        for vms, want in cases:
            with self.subTest(vms=vms):
                self.assertEqual(self.failures({"vm": vms}), want)

    def test_flyctls_other_names_for_vm_and_mounts_are_refused_next_to_them_or_alone(self):
        # flyctl v0.5.38's patchCompute merges compute, computes and vm, in that order, into vm, and
        # patchMounts merges mount and mounts into mounts.
        compute = {"size": "performance-16x", "memory": "32gb"}
        mount = {"source": "d", "destination": "/data", "initial_size": "500mb"}
        cases = [
            ({"compute": compute}, "compute", "vm"),
            ({"compute": [compute]}, "compute", "vm"),
            ({"computes": [compute]}, "computes", "vm"),
            ({"mount": mount}, "mount", "mounts"),
            ({"mount": [mount]}, "mount", "mounts"),
            ({"mount": mount, "mounts": [mount | {"initial_size": "1gb"}]}, "mount", "mounts"),
        ]
        self.assertEqual({(name, table) for _, name, table in cases}, set(check.TABLE_ALIASES.items()))
        for fly, name, table in cases:
            with self.subTest(fly=fly):
                self.assertEqual(self.failures(fly), [f"fly.toml sets [{name}], flyctl's other name for [{table}]"])
        fly = {k: v for k, v in FLY_TOML.items() if k != "vm"} | {"compute": compute}
        result = check.Result()
        check.check_fly_toml(Path("."), fly, result)
        self.assertEqual([f.rule for f in result.failures], ["fly.toml sets [compute], flyctl's other name for [vm]", "[vm] or [[vm]] needs a size and memory"])

    def test_format_md_names_each_of_flyctls_other_names_for_a_table(self):
        format_md = (ROOT / "FORMAT.md").read_text()
        for name, table in check.TABLE_ALIASES.items():
            with self.subTest(name):
                self.assertRegex(format_md, rf"flyctl also reads [^.]*`\[{name}\]`[^.]* as `\[{table}\]`, and the dashboard doesn't\.")

    def test_a_vm_without_a_size_and_memory_is_told_what_is_wrong_with_it(self):
        add = 'Add [[vm]] with a size and memory, such as size = "shared-cpu-1x" and memory = "512mb".'
        give = 'Give it a size and memory, such as size = "shared-cpu-1x" and memory = "512mb".'
        add_size = 'Add a size, such as size = "shared-cpu-1x".'
        add_memory = 'Add a memory, such as memory = "512mb".'
        size_string = 'Write size as a string, such as size = "shared-cpu-1x".'
        memory_string = 'Write memory as a string in MB or GB, such as memory = "512mb".'
        cases = [
            ("vm", {}, add),
            ("vm", {"size": "shared-cpu-1x", "memory": 1024}, memory_string),
            ("vm", {"size": "shared-cpu-1x", "memory": "1gib"}, memory_string),
            ("vm", {"size": 1, "memory": "512mb"}, size_string),
            ("vm", {"size": 1, "memory": 1024}, f"{size_string} {memory_string}"),
            ("vm", {"memory": "512mb"}, add_size),
            ("vm", {"size": "shared-cpu-1x"}, add_memory),
            ("vm", {"memory": "1gib"}, f"{add_size} {memory_string}"),
            ("release_command_vm", {}, give),
            ("release_command_vm", {"size": "shared-cpu-1x", "memory": 1024}, memory_string),
        ]
        for key, vm, want in cases:
            with self.subTest(key=key, vm=vm):
                fly = {"vm": [vm]} if key == "vm" else {"deploy": {"release_command_vm": vm}}
                result = check.Result()
                check.check_fly_toml(Path("."), FLY_TOML | fly, result)
                self.assertEqual([f.fix for f in result.failures], [want])

    def test_release_command_vm_is_checked_as_a_vm_table(self):
        label = "[deploy] release_command_vm"
        ok = {"size": "shared-cpu-1x", "memory": "512mb"}
        cases = [
            ({"release_command": "migrate"}, []),
            ({"release_command_vm": ok}, []),
            ({"release_command_vm": ok | {"processes": ["app"]}}, []),
            *(({"release_command_vm": ok | {key: 1}}, [f"{label} sets {key}, which overrides {overridden}"]) for key, overridden in check.VM_OVERRIDES.items()),
            ({"release_command_vm": {"size": "shared-cpu-1x"}}, [f"{label} needs a size and memory"]),
            ({"release_command_vm": {"memory": "512mb"}}, [f"{label} needs a size and memory"]),
            ({"release_command_vm": [ok]}, [f"{label} needs a size and memory"]),
            ({"release_command_vm": ok | {"size": "a10"}}, [f'{label} size "a10" isn\'t a shared-cpu or performance size flyctl takes']),
            ({"release_command_vm": ok | {"memory": "128mb"}}, [f'{label} memory "128mb" doesn\'t fit shared-cpu-1x, which takes 256 to 2048 MB in steps of 256 MB']),
        ]
        for deploy, want in cases:
            with self.subTest(deploy=deploy):
                self.assertEqual(self.failures({"deploy": deploy}), want)
        self.assertEqual(self.failures({"deploy": "x"}), [])

    def test_a_volume_initial_size_is_in_gb(self):
        in_gb = "a volume's initial_size is in GB, not {}"
        not_string = "a volume's initial_size must be a string"
        cases = {"3gb": None, "3GB": None, "1Gb": None, None: None, "500mb": in_gb, "3": in_gb, "3 gb": in_gb, "1.5gb": in_gb, "3gb\n": in_gb, "\uff13gb": in_gb, 3: not_string, False: not_string}
        for size, rule in cases.items():
            mount = {"source": "d", "destination": "/data"} | ({} if size is None else {"initial_size": size})
            for mounts in (mount, [mount], [{"source": "e", "destination": "/e"}, mount]):
                with self.subTest(size=size, mounts=mounts):
                    rules = self.failures({"mounts": mounts})
                    self.assertEqual(rules, [] if rule is None else [rule.format(json.dumps(size, ensure_ascii=False))])

    def test_a_dedicated_ipv4_needs_a_public_service(self):
        cases = [
            ({}, False),
            ({"http_service": {"internal_port": 80}}, True),
            ({"services": [{"internal_port": 80, "ports": [{"port": 443}]}]}, True),
            ({"services": {"internal_port": 80, "ports": {"port": 443}}}, True),
            ({"services": [{"internal_port": 80}, {"internal_port": 81, "ports": [{"port": 443}]}]}, True),
            ({"services": [{"internal_port": 80}]}, False),
            ({"services": [{"internal_port": 80, "ports": []}]}, False),
        ]
        for fly, public in cases:
            for ipv4 in ("dedicated", "shared", None):
                spec = {} if ipv4 is None else {"ipv4": ipv4}
                with self.subTest(fly=fly, ipv4=ipv4):
                    result = check.Result()
                    check.check_ipv4(spec, FLY_TOML | fly, result)
                    want = [] if public or ipv4 != "dedicated" else ["a dedicated ipv4 needs a public service"]
                    self.assertEqual([f.rule for f in result.failures], want)

    def test_an_image_is_pinned_by_a_64_hex_digit_sha256_digest(self):
        cases = {
            "a:1@sha256:" + "0" * 64: True,
            "registry.example.com/a/b:1.2@sha256:" + "9f" * 32: True,
            "a@sha256:" + "0" * 64: True,
            "a:1@sha256:" + "0" * 63: False,
            "a:1@sha256:" + "0" * 65: False,
            "a:1@sha256:" + "A" * 64: False,
            "a:1@sha256:" + "0" * 64 + "x": False,
            "a:1@sha512:" + "0" * 64: False,
            "a:1": False,
        }
        for image, ok in cases.items():
            with self.subTest(image):
                self.assertEqual(self.failures({"build": {"image": image}}) == [], ok)

    def test_a_file_may_not_be_written_into_a_volume(self):
        cases = {
            "/data": False,
            "/data/x.yml": False,
            "//data/x.yml": False,
            "/data//x.yml": False,
            "/etc/../data/x.yml": False,
            "/data/./x.yml": False,
            "/database/x.yml": True,
            "/etc/x.yml": True,
            "/dat": True,
        }
        for destination in ("/data", "/data/", "//data"):
            for guest, ok in cases.items():
                fly = {"mounts": [{"source": "d", "destination": destination}], "files": [{"guest_path": guest, "raw_value": "eA=="}]}
                with self.subTest(destination=destination, guest=guest):
                    self.assertEqual(self.failures(fly) == [], ok)

    def test_a_file_name_that_isnt_a_string_is_shown_as_toml_writes_it(self):
        self.assertEqual(self.failures({"machine_config": [datetime.date(2024, 1, 1)], "files": [{"local_path": True}]}), [
            "[[files]] local_path true isn't a file name in the folder",
            "machine_config [2024-01-01] isn't a file name in the folder",
        ])

    def test_a_volume_at_the_root_holds_every_file(self):
        fly = {"mounts": [{"source": "d", "destination": "/"}], "files": [{"guest_path": "/etc/x.yml", "raw_value": "eA=="}]}
        self.assertEqual(self.failures(fly), ["[[files]] guest_path /etc/x.yml is inside the volume at /"])

    def test_containers_json_is_an_object_with_a_containers_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            for text, ok in (('{"containers": []}', True), ("[]", False), ('{"containers": {}}', False), ('{"containers": null}', False), ("{}", False), ('"x"', False)):
                Path(tmp, "containers.json").write_text(text)
                result = check.Result()
                check.check_containers(Path(tmp), "containers.json", result)
                with self.subTest(text):
                    self.assertEqual(result.failures == [], ok)
                    self.assertEqual(check.images(Path(tmp), {"machine_config": "containers.json"}), [])

class Folders(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for name in ("alpha", "beta"):
            (self.root / name).mkdir()
            (self.root / name / "fly-template.toml").write_text("format = 1\n")

    def tearDown(self):
        self.tmp.cleanup()

    def names(self, paths):
        return [f.name for f in check.changed_folders(self.root, paths)]

    def test_a_changed_file_checks_its_template(self):
        self.assertEqual(self.names(["alpha/fly.toml", "README.md"]), ["alpha"])

    def test_a_deleted_template_is_skipped(self):
        self.assertEqual(self.names(["gone/fly.toml", "gone/fly-template.toml"]), [])

    def test_a_change_to_the_checks_checks_every_template(self):
        for path in ("repo-tools/fly-template.schema.json", "repo-tools/check.py", "repo-tools/broken/cases.toml", ".github/workflows/check.yml"):
            with self.subTest(path):
                self.assertEqual(self.names([path]), ["alpha", "beta"])

    def misplaced(self, paths):
        return [f.rule for f in check.misplaced(self.root, paths)]

    def test_a_changed_folder_without_fly_template_toml_fails(self):
        (self.root / "newapp").mkdir()
        (self.root / "newapp" / "fly-template.tml").write_text("format = 1\n")
        (self.root / "nested" / "app").mkdir(parents=True)
        (self.root / "nested" / "app" / "fly-template.toml").write_text("format = 1\n")
        self.assertEqual(self.misplaced(["newapp/fly-template.tml", "nested/app/fly-template.toml", "alpha/README.md"]), [
            "the folder nested has no fly-template.toml",
            "the folder newapp has no fly-template.toml",
        ])
        self.assertEqual(self.names(["newapp/fly-template.tml", "nested/app/fly-template.toml"]), [])

    def test_the_folders_that_arent_templates_pass(self):
        for name in (".github/workflows", "repo-tools"):
            (self.root / name).mkdir(parents=True)
            (self.root / name / "f").write_text("x\n")
        self.assertEqual(self.misplaced([".github/workflows/f", "repo-tools/f"]), [])

    def test_a_deleted_folder_passes(self):
        self.assertEqual(self.misplaced(["gone/fly-template.toml"]), [])

    def test_a_top_level_file_passes(self):
        names = ("README.md", "LICENSE", ".gitignore", "renovate.json", "pyproject.toml", "fly-template.toml", "fly.toml", "containers.json", "banner.svg", "logo.png")
        for name in names:
            (self.root / name).write_text("x\n")
        self.assertEqual(self.misplaced(list(names)), [])
        self.assertEqual(self.names(list(names)), [])

    def test_a_dot_folder_passes(self):
        for name in (".vscode", ".devcontainer"):
            (self.root / name).mkdir()
            (self.root / name / "settings.json").write_text("{}\n")
        self.assertEqual(self.misplaced([".vscode/settings.json", ".devcontainer/settings.json"]), [])

    def test_a_top_level_symlink_fails_whatever_it_points_to_and_whatever_its_name(self):
        (self.root / "README.md").write_text("x\n")
        links = {"AGENTS.md": "README.md", "alias": "alpha", "dangling": "gone", ".vscode": "alpha", "repo-tools": "alpha"}
        for name, target in links.items():
            os.symlink(target, self.root / name)
        self.assertEqual(self.misplaced(list(links)), [f"{name} is a symlink" for name in sorted(links)])

    def test_every_tracked_symlink_outside_the_checked_folders_fails(self):
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
        run = lambda *a: subprocess.run(git + list(a), cwd=self.root, check=True, capture_output=True)  # noqa: E731
        links = [".github/workflows/check.yml", "repo-tools/check.py", "repo-tools/fly-template.schema.json", "repo-tools/broken/base/logo.svg", "repo-tools/test_check.py", "alpha/logo.svg", "AGENTS.md"]
        for link in links:
            (self.root / link).parent.mkdir(parents=True, exist_ok=True)
            os.symlink("/etc/hostname", self.root / link)
        (self.root / "untracked").symlink_to("alpha")
        run("init", "-q", "-b", "main")
        run("add", *links)
        failures = check.outside_symlinks(self.root, [self.root / "alpha"])
        self.assertEqual([str(f) for f in failures], [
            f"{path}: {path} is a symlink. Fix: Replace the link with a copy of what it points to: a template holds no symlinks."
            for path in (".github/workflows/check.yml", "AGENTS.md", "repo-tools/broken/base/logo.svg", "repo-tools/check.py", "repo-tools/fly-template.schema.json", "repo-tools/test_check.py")
        ])
        self.assertEqual(check.tracked_symlinks(self.root), sorted(links))

    def test_tracked_symlinks_says_why_git_cant_list_the_files(self):
        # self.root is a folder in no git checkout; the ceiling stops git looking above it.
        with mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(self.root.parent)}):
            with self.assertRaisesRegex(check.NoGit, r"^not a git repository"):
                check.tracked_symlinks(self.root)
        with mock.patch.dict(os.environ, {"PATH": str(self.root)}), self.assertRaisesRegex(check.NoGit, r"^git isn't installed$"):
            check.tracked_symlinks(self.root)

    def test_the_repository_tracks_no_symlink(self):
        self.assertEqual(check.tracked_symlinks(ROOT), [])

    def test_git_changed_lists_the_files_since_the_merge_base(self):
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
        run = lambda *a: subprocess.run(git + list(a), cwd=self.root, check=True, capture_output=True)  # noqa: E731
        run("init", "-q", "-b", "main")
        run("add", ".")
        run("commit", "-q", "-m", "base")
        base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.root, capture_output=True, text=True).stdout.strip()
        (self.root / "beta" / "README.md").write_text("# Beta\n")
        run("add", ".")
        run("commit", "-q", "-m", "change")
        self.assertEqual(check.git_changed(self.root, base), ["beta/README.md"])

    def test_git_changed_gives_paths_outside_ascii_as_they_are(self):
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
        run = lambda *a: subprocess.run(git + list(a), cwd=self.root, check=True, capture_output=True)  # noqa: E731
        run("init", "-q", "-b", "main")
        run("add", ".")
        run("commit", "-q", "-m", "base")
        base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.root, capture_output=True, text=True).stdout.strip()
        (self.root / "café").mkdir()
        (self.root / "café" / "fly-template.toml").write_text("format = 1\n")
        (self.root / "beta" / "notes-é.txt").write_text("x\n")
        run("add", ".")
        run("commit", "-q", "-m", "change")
        # Git's default, which a user's own config may turn off.
        with mock.patch.dict(os.environ, {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "core.quotePath", "GIT_CONFIG_VALUE_0": "true"}):
            paths = check.git_changed(self.root, base)
        self.assertEqual(sorted(paths), ["beta/notes-é.txt", "café/fly-template.toml"])
        self.assertEqual(self.names(paths), ["beta", "café"])


class External(unittest.TestCase):
    def validate(self, folder, fly, fake_run, result=None):
        result = result or check.Result()
        validations = check.Validations("flyctl")
        with mock.patch.object(check, "run", fake_run):
            check.validate_fly_toml(folder, fly, result, validations)
        validations.close()
        return result

    def test_fly_config_validate_runs_on_a_copy_with_the_launch_keys_and_no_real_login(self):
        seen = {}

        def fake_run(command, timeout, cwd, env):
            seen.update(command=command, timeout=timeout, env=env, fly=(Path(cwd) / "fly.toml").read_text())
            return subprocess.CompletedProcess(command, 1, "Validating fly.toml\n", "Strict validation found unrecognised sections or keys:\n  - weird\n\nError: strict validation failed\n")

        result = check.Result()
        folder = build_cases.BASE
        fly = tomllib.loads((folder / "fly.toml").read_text())
        with mock.patch.dict(os.environ, {"FLY_API_TOKEN": "real-token", "OTHER_SECRET": "x"}):
            self.validate(folder, fly, fake_run, result)

        self.assertEqual(seen["command"], ["flyctl", "config", "validate", "--strict", "-c", "fly.toml"])
        self.assertEqual(seen["timeout"], 60)
        self.assertTrue(seen["fly"].startswith('app = "template-check"\nprimary_region = "iad"\n[build]'))
        self.assertEqual(seen["env"]["FLY_API_TOKEN"], "template-check-placeholder")
        self.assertNotIn("OTHER_SECRET", seen["env"])
        self.assertNotEqual(Path(seen["env"]["HOME"]), Path.home())
        self.assertEqual([str(f) for f in result.failures], [
            "fly.toml: fly config validate --strict fails: Strict validation found unrecognised sections or keys:; weird; Error: strict validation failed. "
            "Fix: Run `fly config validate --strict -c fly.toml` in a copy with app and primary_region added, and fix what it reports."
        ])

    def test_fly_config_validate_output_loses_its_colours(self):
        def fake_run(command, timeout, cwd, env):
            return subprocess.CompletedProcess(command, 1, "", "\x1b[1;31mError:\x1b[0m bad \x1b[33mkey\x1b[0m\n")

        result = self.validate(build_cases.BASE, {}, fake_run)
        self.assertEqual([f.rule for f in result.failures], ["fly config validate --strict fails: Error: bad key"])

    def test_fly_config_validate_keeps_an_app_the_template_already_sets(self):
        seen = {}

        def fake_run(command, timeout, cwd, env):
            seen["fly"] = (Path(cwd) / "fly.toml").read_text()
            return subprocess.CompletedProcess(command, 0, "", "")

        folder = BROKEN / "fly-toml-app"
        self.validate(folder, tomllib.loads((folder / "fly.toml").read_text()), fake_run)
        self.assertTrue(seen["fly"].startswith('primary_region = "iad"\napp = "demo"'))

    def image_result(self, returncode, output, image="example/app:1@sha256:" + "0" * 64):
        result, calls = check.Result(), []

        def fake_run(command, timeout, env):
            calls.append((command, timeout))
            if output is None:
                raise subprocess.TimeoutExpired(command, timeout)
            return subprocess.CompletedProcess(command, returncode, "", output)

        lookups = check.Lookups()
        with mock.patch.object(check, "run", fake_run):
            check.check_image(image, "fly.toml", result, lookups)
            check.check_image(image, "fly.toml", result, lookups)
        lookups.close()
        return result, calls

    def test_an_image_that_exists_passes_and_is_looked_up_once(self):
        result, calls = self.image_result(0, "")
        self.assertEqual((result.failures, result.warnings, len(calls)), ([], [], 1))
        self.assertEqual(calls[0], (["docker", "buildx", "imagetools", "inspect", "--raw", "--", "example/app:1@sha256:" + "0" * 64], 30))

    def test_an_image_that_isnt_in_its_registry_fails_with_the_registrys_answer(self):
        digest = "@sha256:" + "0" * 64
        # What `docker buildx imagetools inspect --raw` printed for each image.
        outputs = {
            "docker.io/library/busybox" + digest: "ERROR: docker.io/library/busybox" + digest + ": not found",
            "docker.io/library/busybox:no-such-tag": "ERROR: docker.io/library/busybox:no-such-tag: not found",
        }
        for image, output in outputs.items():
            with self.subTest(image):
                result, _ = self.image_result(1, output + "\n", image)
                self.assertEqual(result.warnings, [])
                self.assertEqual([str(f) for f in result.failures], [
                    f"fly.toml: image {image} can't be found: {output}. "
                    "Fix: Check the name and digest: `docker buildx imagetools inspect <image>` must find it."
                ])

    def test_an_image_the_registry_wont_show_without_a_login_fails_and_says_so(self):
        digest = "@sha256:" + "0" * 64
        # Each registry's answer for an image that is private or doesn't exist, which it doesn't tell apart.
        outputs = {
            "docker.io/no-such-user/app:1" + digest: "ERROR: pull access denied, repository does not exist or may require authorization: server message: insufficient_scope: authorization failed",
            "ghcr.io/example/no-such-app:1" + digest: "ERROR: failed to authorize: failed to fetch anonymous token: unexpected status from GET request to https://ghcr.io/token?scope=repository%3Aexample%2Fno-such-app%3Apull&service=ghcr.io: 403 Forbidden",
            "quay.io/no-such-user/app" + digest: "ERROR: unexpected status from HEAD request to https://quay.io/v2/no-such-user/app/manifests/sha256:" + "0" * 64 + ": 401 Unauthorized",
        }
        for image, output in outputs.items():
            with self.subTest(image):
                result, _ = self.image_result(1, output + "\n", image)
                self.assertEqual(result.warnings, [])
                self.assertEqual([str(f) for f in result.failures], [
                    f"fly.toml: image {image} can't be found without a registry login: {output}. "
                    "Fix: Check the name and digest, and that the image is public: the check looks it up with no login, locally as in CI."
                ])

    def test_a_lookup_uses_no_registry_login_and_still_finds_buildx(self):
        with tempfile.TemporaryDirectory() as tmp:
            own = Path(tmp, "docker")
            own.mkdir()
            (own / "config.json").write_text(json.dumps({
                "auths": {"ghcr.io": {"auth": "dXNlcjp0b2tlbg=="}}, "credsStore": "desktop",
                "credHelpers": {"gcr.io": "gcloud"}, "cliPluginsExtraDirs": ["/opt/docker/cli-plugins"],
            }))
            seen = {}

            def fake_run(command, timeout, env):
                seen["env"] = env
                seen["config"] = json.loads(Path(env["DOCKER_CONFIG"], "config.json").read_text())
                return subprocess.CompletedProcess(command, 0, "", "")

            with mock.patch.dict(os.environ, {"DOCKER_CONFIG": str(own), "DOCKER_AUTH_CONFIG": "{}", "HTTPS_PROXY": "http://proxy:3128"}), \
                    mock.patch.object(check, "run", fake_run):
                lookups = check.Lookups()
                lookups.result("example/app@sha256:" + "0" * 64)
                lookups.close()
        self.assertNotEqual(Path(seen["env"]["DOCKER_CONFIG"]), own)
        self.assertFalse(Path(seen["env"]["DOCKER_CONFIG"]).exists())
        self.assertNotIn("DOCKER_AUTH_CONFIG", seen["env"])
        self.assertEqual(seen["env"]["HTTPS_PROXY"], "http://proxy:3128")
        self.assertEqual(seen["config"], {"cliPluginsExtraDirs": [str(own / "cli-plugins"), "/opt/docker/cli-plugins"]})

    def test_jobs_run_a_few_at_a_time_and_none_starts_after_the_budget(self):
        running, most, lock = [0], [0], threading.Lock()
        clock = [0.0]

        def job(n):
            with lock:
                running[0] += 1
                most[0] = max(most[0], running[0])
            time.sleep(0.05)
            with lock:
                running[0] -= 1
                clock[0] += 10  # Each job takes 10 s of the budget.
            return n

        with mock.patch.object(check, "time", mock.Mock(monotonic=lambda: clock[0])):
            jobs = check.Budgeted(budget=40, workers=4)
            for n in range(12):
                jobs.submit(n, functools.partial(job, n))
                jobs.submit(n, functools.partial(job, -1))  # Each key runs once.
            done = [jobs.wait(n) for n in range(12)]
            jobs.close()
        self.assertEqual(most[0], 4)
        ran = [n for n in done if n is not None]
        self.assertEqual(ran, list(range(len(ran))))
        self.assertTrue(4 <= len(ran) < 12, done)

    def test_start_external_starts_each_validation_and_public_image_in_order_and_reads_no_symlinked_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            folders = []
            for name, image in (("a", "example/app"), ("b", "example/app"), ("c", "localhost:5000/app"), ("d", "ghcr.io/x/y")):
                folder = Path(tmp, name)
                folder.mkdir()
                (folder / "fly.toml").write_text(f'[build]\nimage = "{image}@sha256:{"0" * 64}"\n')
                folders.append(folder)
            Path(tmp, "e").symlink_to(Path(tmp, "d"))
            started, validated = [], []
            validations = mock.Mock(start=lambda folder, fly: validated.append(folder.name))
            lookups = mock.Mock(start=started.append)
            check.start_external(folders + [Path(tmp, "e"), Path(tmp, "missing")], validations, lookups)
        self.assertEqual(validated, ["a", "b", "c", "d"])
        self.assertEqual(started, ["example/app@sha256:" + "0" * 64, "example/app@sha256:" + "0" * 64, "ghcr.io/x/y@sha256:" + "0" * 64])

    def test_an_image_on_a_local_or_private_host_fails_without_a_lookup(self):
        digest = "@sha256:" + "0" * 64
        hosts = {
            "localhost": "localhost", "localhost:5000": "localhost", "LOCALHOST:5000": "localhost", "127.0.0.1:5000": "127.0.0.1",
            "10.0.0.1": "10.0.0.1", "192.168.1.2:5000": "192.168.1.2", "[::1]:5000": "::1", "[fd00::1]": "fd00::1",
            "registry:5000": "registry", "registry.internal": "registry.internal", "nas.local:5000": "nas.local",
            "dev.localhost": "dev.localhost", "box.home.arpa": "box.home.arpa",
        }
        for host, name in hosts.items():
            with self.subTest(host):
                result, calls = self.image_result(0, "", f"{host}/app{digest}")
                self.assertEqual(calls, [])
                self.assertEqual([f.rule for f in result.failures], [f"image {host}/app{digest} isn't a public image: {name} is a local or private host"])
        for image in ("nginx", "example/app", "docker.io/library/nginx", "ghcr.io/example/app", "registry.example.com:5000/app", "1.1.1.1/app"):
            with self.subTest(image):
                result, calls = self.image_result(0, "", image + digest)
                self.assertEqual((result.failures, len(calls)), ([], 1))

    def test_an_image_whose_registry_host_has_no_dns_record_fails(self):
        output = 'ERROR: failed to do request: Head "https://registry.invalid/v2/app/manifests/sha256:000": dial tcp: lookup registry.invalid on 127.0.0.53:53: no such host'
        result, _ = self.image_result(1, output, "registry.invalid/app@sha256:" + "0" * 64)
        self.assertEqual([f.rule for f in result.failures], ["image registry.invalid/app@sha256:" + "0" * 64 + " can't be found: registry.invalid has no DNS record"])
        self.assertEqual(result.warnings, [])

    def test_a_registry_that_is_rate_limited_down_or_out_of_reach_warns_without_failing(self):
        lookup = 'ERROR: failed to do request: Head "https://registry-1.docker.io/v2/example/app/manifests/sha256:000": dial tcp: lookup registry-1.docker.io on 127.0.0.53:53: '
        outputs = {
            # A DNS server that fails, or none to reach. Docker Hub's registry exists, so "no such host" for it is the network's DNS.
            lookup + "server misbehaving": "server misbehaving",
            lookup + "no such host": "no such host",
            lookup + "read udp 127.0.0.1:44996->127.0.0.53:53: i/o timeout": "i/o timeout",
            lookup + "dial udp 8.8.8.8:53: connect: network is unreachable": "network is unreachable",
            "ERROR: failed to do request: Head \"https://ghcr.io/v2/\": dial tcp: lookup ghcr.io: Temporary failure in name resolution": "Temporary failure in name resolution",
            'ERROR: failed to do request: Head "https://ghcr.io/v2/": dial tcp 140.82.112.34:443: connect: no route to host': "no route to host",
            "ERROR: toomanyrequests: You have reached your pull rate limit.": "ERROR: toomanyrequests: You have reached your pull rate limit.",
            "ERROR: unexpected status from HEAD request to https://ghcr.io/v2/example/app/manifests/sha256:000: 503 Service Unavailable": "503 Service Unavailable",
            'ERROR: failed to do request: Head "https://ghcr.io/v2/": dial tcp 140.82.112.34:443: i/o timeout': "i/o timeout",
            "ERROR: failed to do request: context deadline exceeded": "context deadline exceeded",
            None: "timed out after 30 s",
        }
        for output, shown in outputs.items():
            with self.subTest(output):
                result, _ = self.image_result(1, output)
                self.assertEqual(result.failures, [])
                self.assertEqual(len(result.warnings), 1)
                self.assertTrue(result.warnings[0].rule.endswith(shown), result.warnings[0].rule)

    def test_images_lists_fly_toml_and_containers_json_with_their_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            pinned = "docker.io/library/busybox:1.37@sha256:" + "1" * 64
            (folder / "containers.json").write_text(json.dumps({"containers": [
                {"name": "web", "image": "."}, {"name": "init"}, {"name": "worker", "image": pinned},
            ]}))
            fly = {"build": {"image": "app:1@sha256:" + "2" * 64}, "machine_config": "containers.json"}
            self.assertEqual(check.images(folder, fly), [
                ("app:1@sha256:" + "2" * 64, "fly.toml"), (pinned, "containers.json"),
            ])


class ExternalRun(unittest.TestCase):
    """--external through main, with a stub flyctl and a stub docker on PATH that stands in for the registry."""

    DIGEST = "@sha256:" + "0" * 64

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        self.log = self.tmp / "calls.jsonl"
        # The caller's own Docker config folder, so the run never reads the real one.
        self.docker_config = self.tmp / "docker"
        self.docker_config.mkdir()
        # What the stub registry answers for each image: [seconds to wait, exit code, stderr].
        self.registry = {}
        self.stub("docker", f"""
            if argv[1:3] == ["buildx", "version"]:
                print("github.com/docker/buildx v0.30.1")
                sys.exit(0)
            image = argv[-1]
            config = Path(os.environ["DOCKER_CONFIG"], "config.json").read_text()
            log({{"tool": "docker", "argv": argv[1:], "config": json.loads(config)}})
            wait, code, err = json.loads(Path({str(self.tmp / "registry.json")!r}).read_text()).get(image, [0, 0, ""])
            time.sleep(wait)
            sys.stderr.write(err)
            sys.exit(code)
        """)
        self.flyctl(0, "Validating fly.toml\\n✓ Configuration is valid\\n", "")

    def stub(self, name: str, body: str) -> None:
        script = self.bin / name
        script.write_text(
            f"#!{sys.executable}\n"
            "import json, os, sys, time\nfrom pathlib import Path\nargv = sys.argv\n"
            f"def log(entry):\n    with open({str(self.log)!r}, 'a') as f:\n        f.write(json.dumps(entry) + '\\n')\n"
            + "\n".join(line[12:] for line in body.strip("\n").splitlines())
            + "\n"
        )
        script.chmod(0o755)

    def flyctl(self, code: int, out: str, err: str, waits: dict[str, float] | None = None) -> None:
        """A stub flyctl that answers every template the same, after waiting the seconds waits gives its folder."""
        self.stub("flyctl", f"""
            log({{"tool": "flyctl", "argv": argv[1:], "token": os.environ.get("FLY_API_TOKEN"), "home": os.environ["HOME"],
                 "fly": Path("fly.toml").read_text(), "folder": Path.cwd().name}})
            time.sleep({waits or {}!r}.get(Path.cwd().name, 0))
            sys.stdout.write({out!r})
            sys.stderr.write({err!r})
            sys.exit({code})
        """)

    def template(self, name: str, image: str) -> Path:
        folder = copy_base(str(self.tmp))
        folder = folder.rename(self.tmp / name)
        fly_toml = folder / "fly.toml"
        fly_toml.write_text(re.sub(r'(?m)^  image = ".*"$', f'  image = "{image}"', fly_toml.read_text()))
        return folder

    def run_main(self, folders: list[Path]) -> tuple[int, str]:
        Path(self.tmp, "registry.json").write_text(json.dumps(self.registry))
        out, cwd = io.StringIO(), os.getcwd()
        os.chdir(self.tmp)
        env = {
            "PATH": f"{self.bin}{os.pathsep}{os.environ.get('PATH', '')}", "GITHUB_ACTIONS": "",
            "FLY_API_TOKEN": "real-token", "DOCKER_CONFIG": str(self.docker_config),
        }
        try:
            with mock.patch.dict(os.environ, env), redirect_stdout(out):
                os.environ.pop("FLYCTL", None)
                code = check.main(["--external", *map(str, folders)])
        finally:
            os.chdir(cwd)
        return code, out.getvalue()

    def calls(self, tool: str) -> list[dict]:
        lines = self.log.read_text().splitlines() if self.log.exists() else []
        return [c for c in map(json.loads, lines) if c["tool"] == tool]

    def test_a_template_that_flyctl_and_the_registry_accept_passes(self):
        image = "docker.io/library/nginx:1.29.4" + self.DIGEST
        code, out = self.run_main([self.template("web", image)])
        self.assertEqual((code, out), (0, "Checked 1 template: all pass.\n"))
        [fly] = self.calls("flyctl")
        self.assertEqual(fly["argv"], ["config", "validate", "--strict", "-c", "fly.toml"])
        self.assertTrue(fly["fly"].startswith('app = "template-check"\nprimary_region = "iad"\n[build]'))
        self.assertEqual(fly["token"], "template-check-placeholder")
        self.assertNotEqual(Path(fly["home"]), Path.home())
        self.assertEqual([c["argv"] for c in self.calls("docker")], [["buildx", "imagetools", "inspect", "--raw", "--", image]])

    def test_a_template_named_home_passes(self):
        code, out = self.run_main([self.template("home", "example/app:1" + self.DIGEST)])
        self.assertEqual((code, out), (0, "Checked 1 template: all pass.\n"))
        [fly] = self.calls("flyctl")
        self.assertEqual(fly["folder"], "home")

    def test_a_fly_toml_that_isnt_toml_or_utf8_fails_as_it_does_without_external_and_runs_nothing(self):
        bad_toml, bad_text = self.template("bad-toml", "example/app:1" + self.DIGEST), self.template("bad-text", "example/app:2" + self.DIGEST)
        (bad_toml / "fly.toml").write_text((bad_toml / "fly.toml").read_text() + "[build\n")
        (bad_text / "fly.toml").write_bytes(b"# \xff\n" + (bad_text / "fly.toml").read_bytes())
        code, out = self.run_main([bad_toml, bad_text])
        lines = out.splitlines()
        self.assertEqual(code, 1)
        self.assertRegex(lines[0], r"^bad-toml/fly.toml: fly.toml isn't valid TOML at line \d+, column \d+\. Fix:")
        self.assertEqual(lines[1:], ["bad-text/fly.toml: fly.toml isn't UTF-8 text. Fix: Save it as UTF-8.", "Checked 2 templates: 2 failures."])
        self.assertEqual((self.calls("flyctl"), self.calls("docker")), ([], []))

    def test_a_flyctl_failure_fails_the_template_with_flyctls_reason(self):
        self.flyctl(1, "Validating fly.toml\n", "Strict validation found unrecognised sections or keys:\n  - weird\n\nError: strict validation failed\n")
        code, out = self.run_main([self.template("web", "example/app:1" + self.DIGEST)])
        self.assertEqual(code, 1)
        self.assertEqual(out, (
            "web/fly.toml: fly config validate --strict fails: Strict validation found unrecognised sections or keys:; weird; Error: strict validation failed. "
            "Fix: Run `fly config validate --strict -c fly.toml` in a copy with app and primary_region added, and fix what it reports.\n"
            "Checked 1 template: 1 failure.\n"
        ))

    def test_an_image_the_registry_doesnt_have_fails(self):
        image = "docker.io/library/busybox:no-such-tag" + self.DIGEST
        self.registry[image] = [0, 1, f"ERROR: {image}: not found\n"]
        code, out = self.run_main([self.template("web", image)])
        self.assertEqual(code, 1)
        self.assertEqual(out, (
            f"web/fly.toml: image {image} can't be found: ERROR: {image}: not found. "
            "Fix: Check the name and digest: `docker buildx imagetools inspect <image>` must find it.\n"
            "Checked 1 template: 1 failure.\n"
        ))

    def test_an_image_the_registry_refuses_to_an_anonymous_lookup_fails_and_says_so(self):
        image = "ghcr.io/example/private-app:1" + self.DIGEST
        refusal = "ERROR: failed to authorize: failed to fetch anonymous token: unexpected status from GET request to https://ghcr.io/token: 403 Forbidden"
        self.registry[image] = [0, 1, refusal + "\n"]
        (self.docker_config / "config.json").write_text(json.dumps({"auths": {"ghcr.io": {"auth": "dXNlcjp0b2tlbg=="}}, "credsStore": "desktop"}))
        code, out = self.run_main([self.template("web", image)])
        self.assertEqual(code, 1)
        self.assertEqual(out, (
            f"web/fly.toml: image {image} can't be found without a registry login: {refusal}. "
            "Fix: Check the name and digest, and that the image is public: the check looks it up with no login, locally as in CI.\n"
            "Checked 1 template: 1 failure.\n"
        ))
        [lookup] = self.calls("docker")
        self.assertEqual(lookup["config"], {"cliPluginsExtraDirs": [str(self.docker_config / "cli-plugins")]})

    def test_a_slow_registry_uses_up_the_time_and_the_lookups_left_are_skipped_with_a_warning(self):
        slow, later = "example/slow:1" + self.DIGEST, "example/later:1" + self.DIGEST
        self.registry[slow] = [1.5, 0, ""]
        with mock.patch.object(check, "Lookups", functools.partial(check.Lookups, budget=0.5, workers=1)):
            code, out = self.run_main([self.template("a", slow), self.template("b", later)])
        self.assertEqual(code, 0)
        self.assertEqual(out, (
            f"warning: b/fly.toml: couldn't look up image {later}: the lookups ran past 0.5 s, so it was skipped. Fix: Run the check again later.\n"
            "Checked 2 templates: all pass.\n"
        ))
        self.assertEqual([c["argv"][-1] for c in self.calls("docker")], [slow])


    def test_a_slow_flyctl_uses_up_the_time_and_the_validations_left_are_skipped_with_a_warning(self):
        image = "example/app:1" + self.DIGEST
        self.flyctl(0, "", "", {"a": 1.5})
        with mock.patch.object(check, "Validations", functools.partial(check.Validations, budget=0.5, workers=1)):
            code, out = self.run_main([self.template("a", image), self.template("b", image)])
        self.assertEqual(code, 0)
        self.assertEqual(out, (
            "warning: b/fly.toml: couldn't run fly config validate --strict: the validations ran past 0.5 s, so it was skipped. Fix: Run the check again later.\n"
            "Checked 2 templates: all pass.\n"
        ))
        self.assertEqual([c["folder"] for c in self.calls("flyctl")], ["a"])

    def test_a_flyctl_that_hangs_is_stopped_with_a_warning(self):
        self.flyctl(0, "", "", {"a": 30})
        started = time.monotonic()
        with mock.patch.object(check, "FLYCTL_TIMEOUT", 0.5):
            code, out = self.run_main([self.template("a", "example/app:1" + self.DIGEST)])
        self.assertLess(time.monotonic() - started, 10)
        self.assertEqual((code, out), (0, (
            "warning: a/fly.toml: couldn't run fly config validate --strict: it timed out after 0.5 s. Fix: Run the check again later.\n"
            "Checked 1 template: all pass.\n"
        )))


class Main(unittest.TestCase):
    def run_main(self, args, env=None):
        out, cwd = io.StringIO(), os.getcwd()
        os.chdir(BROKEN)
        try:
            with mock.patch.dict(os.environ, env or {}), redirect_stdout(out):
                code = check.main(args)
        finally:
            os.chdir(cwd)
        return code, out.getvalue()

    def test_collects_every_failure_and_exits_non_zero(self):
        code, out = self.run_main([str(BROKEN / "svg-script"), str(BROKEN / "fly-toml-app"), str(build_cases.BASE)], {"GITHUB_ACTIONS": ""})
        self.assertEqual(code, 1)
        self.assertIn("svg-script/logo.svg: logo.svg holds a <script> element. Fix:", out)
        self.assertIn("fly-toml-app/fly.toml: fly.toml sets app. Fix:", out)
        self.assertIn("Checked 3 templates: 2 failures.", out)

    def test_a_passing_template_exits_zero(self):
        code, out = self.run_main([str(build_cases.BASE)], {"GITHUB_ACTIONS": ""})
        self.assertEqual((code, out), (0, "Checked 1 template: all pass.\n"))

    def test_an_example_with_a_warning_prints_it_and_exits_zero(self):
        warned = {name: case["warning"] for name, case in build_cases.cases().items() if "warning" in case}
        self.assertTrue(warned)
        for name, warning in warned.items():
            for github, start in (("", "warning: "), ("true", f"::warning file={name}/fly-template.toml::")):
                with self.subTest(name, github=github):
                    code, out = self.run_main([str(BROKEN / name)], {"GITHUB_ACTIONS": github, "GITHUB_STEP_SUMMARY": ""})
                    self.assertEqual((code, out), (0, f"{start}{name}/{warning}\nChecked 1 template: all pass.\n"))

    def test_a_symlinked_folder_argument_is_checked_as_the_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            example = copy_base(tmp)
            os.symlink(example, Path(tmp, "alias"))
            code, out = self.run_main([str(Path(tmp, "alias"))], {"GITHUB_ACTIONS": ""})
        self.assertEqual(code, 1)
        self.assertIn("alias: the folder alias is a symlink.", out)

    def test_in_github_actions_each_failure_is_an_annotation_and_a_summary_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            summary = Path(tmp, "summary.md")
            code, out = self.run_main([str(BROKEN / "fly-toml-app")], {"GITHUB_ACTIONS": "true", "GITHUB_STEP_SUMMARY": str(summary)})
            text = summary.read_text()
        self.assertEqual(code, 1)
        self.assertIn("::error file=fly-toml-app/fly.toml::fly-toml-app/fly.toml: fly.toml sets app. Fix: Remove app: the launch sets it.\n", out)
        self.assertIn("fly-toml-app/fly.toml: fly.toml sets app. Fix: Remove app: the launch sets it.\n", text)

    def test_annotations_escape_what_github_reads_as_syntax(self):
        self.assertEqual(check.escape("50%\r\nnext"), "50%25%0D%0Anext")
        self.assertEqual(check.escape("a:b,c\r", property=True), "a%3Ab%2Cc%0D")

    def test_the_summary_fence_outlasts_any_run_of_tildes_in_a_failure(self):
        failure = check.Failure("x/fly-template.toml", "[env] A\n~~~~~~\n# Injected", "Fix it.")
        with tempfile.TemporaryDirectory() as tmp:
            summary = Path(tmp, "summary.md")
            with redirect_stdout(io.StringIO()):
                check.report([failure], [], 1, str(summary))
            text = summary.read_text()
        self.assertIn("\n~~~~~~~\nx/fly-template.toml: [env] A\n~~~~~~\n# Injected. Fix: Fix it.\n~~~~~~~\n", text)

    def test_an_unexpected_error_fails_that_folder_and_the_others_are_still_checked(self):
        real = check.check_template

        def flaky(folder, *args):
            if folder.name == "fly-toml-app":
                raise KeyError("logo")
            return real(folder, *args)

        with mock.patch.object(check, "check_template", flaky):
            code, out = self.run_main([str(BROKEN / "fly-toml-app"), str(BROKEN / "svg-script")], {"GITHUB_ACTIONS": ""})
        self.assertEqual(code, 1)
        self.assertIn("fly-toml-app: the check stopped with KeyError: 'logo'. Fix:", out)
        self.assertIn("svg-script/logo.svg: logo.svg holds a <script> element.", out)

    def test_each_templates_failures_print_before_the_next_template_is_checked(self):
        real = check.check_template

        def cancelled(folder, *args):
            if folder.name == "base":
                raise KeyboardInterrupt  # As when the job is cancelled.
            return real(folder, *args)

        out = io.StringIO()
        with mock.patch.object(check, "check_template", cancelled), mock.patch.dict(os.environ, {"GITHUB_ACTIONS": ""}), \
                redirect_stdout(out), self.assertRaises(KeyboardInterrupt):
            check.main([str(BROKEN / "fly-toml-app"), str(build_cases.BASE)])
        self.assertIn("fly-toml-app/fly.toml: fly.toml sets app. Fix:", out.getvalue())

    def test_base_checks_folders_and_files_whose_names_are_outside_ascii(self):
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
        with tempfile.TemporaryDirectory() as tmp:
            run = lambda *a: subprocess.run(git + list(a), cwd=tmp, check=True, capture_output=True)  # noqa: E731
            copy_base(tmp).rename(Path(tmp, "n8n"))
            run("init", "-q", "-b", "main")
            run("add", ".")
            run("commit", "-q", "-m", "base")
            run("branch", "base")
            copy_base(tmp).rename(Path(tmp, "café"))
            Path(tmp, "n8n", "notes-é.txt").write_text("x\n")
            run("add", ".")
            run("commit", "-q", "-m", "change")
            quote = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "core.quotePath", "GIT_CONFIG_VALUE_0": "true"}
            with mock.patch.object(check, "ROOT", Path(tmp)):
                code, out = self.run_main(["--base", "base"], {"GITHUB_ACTIONS": ""} | quote)
        self.assertEqual(code, 1)
        self.assertIn("café/fly-template.toml: the folder name café isn't a template ID.", out)
        self.assertIn("n8n/notes-é.txt: notes-é.txt isn't a file a template holds.", out)
        self.assertIn("Checked 2 templates: 2 failures.", out)

    def test_base_and_every_template_report_each_tracked_symlink_and_folders_dont(self):
        with mock.patch.object(check, "tracked_symlinks", return_value=["AGENTS.md", "repo-tools/x.py"]), \
                mock.patch.object(check, "git_changed", return_value=["AGENTS.md"]), \
                mock.patch.object(check, "every_folder", return_value=[]):
            for args in (["--base", "main"], []):
                with self.subTest(args):
                    code, out = self.run_main(args, {"GITHUB_ACTIONS": ""})
                    self.assertEqual(code, 1)
                    self.assertEqual(out.count("AGENTS.md: AGENTS.md is a symlink."), 1)
                    self.assertIn("repo-tools/x.py: repo-tools/x.py is a symlink.", out)
            code, out = self.run_main([str(build_cases.BASE)], {"GITHUB_ACTIONS": ""})
        self.assertEqual((code, out), (0, "Checked 1 template: all pass.\n"))

    def test_every_template_outside_a_git_checkout_warns_that_it_skipped_the_symlinks_outside_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy_base(tmp)
            with mock.patch.object(check, "ROOT", Path(tmp)):
                code, out = self.run_main([], {"GITHUB_ACTIONS": "", "GIT_CEILING_DIRECTORIES": str(Path(tmp).parent)})
        lines = out.splitlines()
        self.assertEqual(code, 0)
        self.assertRegex(lines[0], rf"^warning: {re.escape(tmp)}: couldn't look for symlinks outside the template folders: not a git repository.*\. "
                         r"Fix: Run the check in a git clone of the repository\. CI does, for every pull request\.$")
        self.assertEqual(lines[1:], ["Checked 1 template: all pass."])

    def test_base_reports_a_changed_folder_that_isnt_a_template(self):
        with mock.patch.object(check, "git_changed", return_value=["newapp/fly-template.tml"]), \
                mock.patch.object(check, "misplaced", return_value=[check.Failure("newapp", "the folder newapp has no fly-template.toml", "Add it.")]):
            code, out = self.run_main(["--base", "main"], {"GITHUB_ACTIONS": ""})
        self.assertEqual(code, 1)
        self.assertIn("newapp: the folder newapp has no fly-template.toml. Fix: Add it.\n", out)
        self.assertIn("Checked 0 templates: 1 failure.", out)

    def test_external_without_docker_buildx_is_one_setup_error(self):
        def fake_run(command, env):
            return subprocess.CompletedProcess(command, 1, "", "docker: 'buildx' is not a docker command.\n")

        err = io.StringIO()
        with mock.patch.object(check.shutil, "which", return_value="/usr/bin/x"), mock.patch.object(check, "run", fake_run), \
                mock.patch("sys.stderr", err), self.assertRaises(SystemExit) as exit:
            self.run_main(["--external", str(build_cases.BASE), str(BROKEN / "fly-toml-app")])
        self.assertEqual(exit.exception.code, 2)
        self.assertIn("--external needs docker buildx, to look up images: docker: 'buildx' is not a docker command.", err.getvalue())


if __name__ == "__main__":
    unittest.main()
