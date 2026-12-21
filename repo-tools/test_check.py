"""Tests for repo-tools/check.py. Run from the repository root:

    python -m unittest discover -s repo-tools
"""

import datetime
import io
import json
import os
import re
import shutil
import sys
import tempfile
import struct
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
    built = tempfile.TemporaryDirectory()
    unittest.addModuleCleanup(built.cleanup)
    BROKEN = Path(built.name).resolve()
    build_cases.build(BROKEN)


def copy_example(name: str, into: str) -> Path:
    folder = Path(into, name)
    shutil.copytree(BROKEN / name, folder, symlinks=True)
    return folder


class BrokenExamples(unittest.TestCase):
    def setUp(self):
        self.cases = build_cases.cases()

    def test_each_example_says_what_refuses_it_or_that_it_passes_and_has_no_unknown_key(self):
        for name, case in self.cases.items():
            with self.subTest(name):
                if "passes" in case:
                    self.assertIs(case["passes"], True)
                    self.assertFalse({"script", "dashboard"} & set(case))
                else:
                    self.assertTrue({"script", "dashboard"} & set(case))
                self.assertLessEqual(set(case), {"script", "dashboard", "passes", "files", "remove", "symlinks"})

    def test_the_base_passes(self):
        self.assertEqual(check.check_template(build_cases.BASE, SCHEMA).failures, [])

    def test_each_file_in_an_example_differs_from_the_base(self):
        for name, case in self.cases.items():
            for path, value in case.get("files", {}).items():
                with self.subTest(name, path=path):
                    base = build_cases.BASE / path
                    self.assertFalse(base.is_file() and base.read_bytes() == build_cases.content(value))

    def test_each_example_fails_with_exactly_its_message_or_passes_when_dashboard_only(self):
        for name, case in self.cases.items():
            with self.subTest(name):
                result = check.check_template(BROKEN / name, SCHEMA)
                want = [case["script"]] if "script" in case else []
                self.assertEqual([str(f) for f in result.failures], want)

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
        spec = tomllib.loads((BROKEN / "ha-true" / "fly-template.toml").read_text())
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
        spec = tomllib.loads((BROKEN / "ha-true" / "fly-template.toml").read_text())
        spec["inputs"] = {"FOO": "x"}
        self.assertEqual([str(f) for f in check.check_schema(SCHEMA, spec)], [
            "fly-template.toml: [inputs] FOO must be a table, not a string. Fix: Give it its own [inputs.FOO] header, with label and type on the lines below.",
        ])

    def test_a_date_or_time_is_shown_as_toml_writes_it(self):
        spec = tomllib.loads((BROKEN / "ha-true" / "fly-template.toml").read_text())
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

    def test_a_placeholder_in_a_file_the_dashboard_sends_as_it_is_fails_and_shell_text_passes(self):
        placeholders = ["${app.url}", "${random:8}", "${secrets.S}", "${postgres.url}", "${storage.bucket}"]
        shell = 'echo "$HOME ${HOME} ${PORT:-8080} ${app} ${random} ${hex:x} ${APP_URL}"\n'
        spec = {"targets": {"machine": {}, "sprite": {"setup": "sprite/setup.sh"}}}
        fly = 'machine_config = "containers.json"\n[[files]]\nlocal_path = "app.conf"\n'
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "sprite").mkdir()
            for name in ("containers.json", "app.conf", "sprite/setup.sh"):
                (folder / name).write_text(shell)
            (folder / "fly.toml").write_text(fly + f"[env]\nSHELL = {json.dumps(shell)}\n")
            result = check.Result()
            check.check_copied_placeholders(folder, spec, result)
            self.assertEqual(result.failures, [])

            for placeholder in placeholders:
                with self.subTest(placeholder):
                    for name in ("containers.json", "app.conf", "sprite/setup.sh"):
                        (folder / name).write_text(f"x {placeholder} y\n")
                    (folder / "fly.toml").write_text(fly + f'[env]\nURL = "{placeholder}"\n')
                    result = check.Result()
                    check.check_copied_placeholders(folder, spec, result)
                    self.assertEqual([(f.file, f.rule, f.fix) for f in result.failures], [
                        ("fly.toml", f"[env] URL: {placeholder} isn't filled in here", check.COPIED_FIX),
                        ("containers.json", f"containers.json holds {placeholder}, which isn't filled in there", check.COPIED_FIX),
                        ("app.conf", f"app.conf holds {placeholder}, which isn't filled in there", check.COPIED_FIX),
                        ("sprite/setup.sh", f"sprite/setup.sh holds {placeholder}, which isn't filled in there", check.SETUP_FIX),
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
            "fly-template.toml", "README.md", "fly.toml", "logo.svg", "containers.json", "app.conf", "data.json",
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
        example = copy_example("ha-true", self.tmp.name)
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
        example = copy_example("ha-true", self.tmp.name)
        os.symlink(example, Path(self.tmp.name, "alias"))
        self.assertEqual(
            [(f.file, f.rule) for f in check.check_template(Path(self.tmp.name, "alias"), SCHEMA).failures],
            [("", "the folder alias is a symlink")],
        )

    def test_a_readme_with_crlf_line_ends_has_no_last_tested_heading(self):
        for readme, ok in (("# A\n\n## Last tested\n", True), ("# A\r\n\r\n## Last tested\r\n", False), ("# A\n\n## Last tested", True)):
            example = copy_example("ha-true", self.tmp.name)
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
        code, out = self.run_main([str(BROKEN / "svg-script"), str(BROKEN / "fly-toml-app"), str(BROKEN / "ha-true")], {"GITHUB_ACTIONS": ""})
        self.assertEqual(code, 1)
        self.assertIn("svg-script/logo.svg: logo.svg holds a <script> element. Fix:", out)
        self.assertIn("fly-toml-app/fly.toml: fly.toml sets app. Fix:", out)
        self.assertIn("Checked 3 templates: 2 failures.", out)

    def test_a_passing_template_exits_zero(self):
        code, out = self.run_main([str(BROKEN / "ha-true")], {"GITHUB_ACTIONS": ""})
        self.assertEqual((code, out), (0, "Checked 1 template: all pass.\n"))

    def test_a_symlinked_folder_argument_is_checked_as_the_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            example = copy_example("ha-true", tmp)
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
            if folder.name == "ha-true":
                raise KeyboardInterrupt  # As when the job is cancelled.
            return real(folder, *args)

        out = io.StringIO()
        with mock.patch.object(check, "check_template", cancelled), mock.patch.dict(os.environ, {"GITHUB_ACTIONS": ""}), \
                redirect_stdout(out), self.assertRaises(KeyboardInterrupt):
            check.main([str(BROKEN / "fly-toml-app"), str(BROKEN / "ha-true")])
        self.assertIn("fly-toml-app/fly.toml: fly.toml sets app. Fix:", out.getvalue())


if __name__ == "__main__":
    unittest.main()
