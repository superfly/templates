"""Tests for repo-tools/check.py. Run from the repository root:

    python -m unittest discover -s repo-tools
"""

import io
import json
import os
import sys
import tempfile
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
SCHEMA = json.loads(check.SCHEMA.read_text())


def setUpModule():
    global BROKEN
    built = tempfile.TemporaryDirectory()
    unittest.addModuleCleanup(built.cleanup)
    BROKEN = Path(built.name).resolve()
    build_cases.build(BROKEN)


class BrokenExamples(unittest.TestCase):
    def setUp(self):
        self.cases = build_cases.cases()

    def test_each_example_says_what_refuses_it_and_has_no_unknown_key(self):
        for name, case in self.cases.items():
            with self.subTest(name):
                self.assertTrue({"script", "dashboard"} & set(case))
                self.assertLessEqual(set(case), {"script", "dashboard", "files", "remove", "symlinks"})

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
        code, out = self.run_main([str(BROKEN / "required-field"), str(BROKEN / "format-is-1"), str(BROKEN / "ha-true")], {"GITHUB_ACTIONS": ""})
        self.assertEqual(code, 1)
        self.assertIn("required-field/fly-template.toml: website is required. Fix:", out)
        self.assertIn("format-is-1/fly-template.toml: format = 2 isn't allowed. Fix:", out)
        self.assertIn("Checked 3 templates: 2 failures.", out)

    def test_a_passing_template_exits_zero(self):
        code, out = self.run_main([str(BROKEN / "ha-true")], {"GITHUB_ACTIONS": ""})
        self.assertEqual((code, out), (0, "Checked 1 template: all pass.\n"))

    def test_in_github_actions_each_failure_is_an_annotation_and_a_summary_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            summary = Path(tmp, "summary.md")
            code, out = self.run_main([str(BROKEN / "format-is-1")], {"GITHUB_ACTIONS": "true", "GITHUB_STEP_SUMMARY": str(summary)})
            text = summary.read_text()
        self.assertEqual(code, 1)
        self.assertIn("::error file=format-is-1/fly-template.toml::format-is-1/fly-template.toml: format = 2 isn't allowed. Fix: Set format = 1.\n", out)
        self.assertIn("format-is-1/fly-template.toml: format = 2 isn't allowed. Fix: Set format = 1.\n", text)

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
            if folder.name == "format-is-1":
                raise KeyError("logo")
            return real(folder, *args)

        with mock.patch.object(check, "check_template", flaky):
            code, out = self.run_main([str(BROKEN / "format-is-1"), str(BROKEN / "required-field")], {"GITHUB_ACTIONS": ""})
        self.assertEqual(code, 1)
        self.assertIn("format-is-1: the check stopped with KeyError: 'logo'. Fix:", out)
        self.assertIn("required-field/fly-template.toml: website is required.", out)

    def test_each_templates_failures_print_before_the_next_template_is_checked(self):
        real = check.check_template

        def cancelled(folder, *args):
            if folder.name == "ha-true":
                raise KeyboardInterrupt  # As when the job is cancelled.
            return real(folder, *args)

        out = io.StringIO()
        with mock.patch.object(check, "check_template", cancelled), mock.patch.dict(os.environ, {"GITHUB_ACTIONS": ""}), \
                redirect_stdout(out), self.assertRaises(KeyboardInterrupt):
            check.main([str(BROKEN / "format-is-1"), str(BROKEN / "ha-true")])
        self.assertIn("format-is-1/fly-template.toml: format = 2 isn't allowed. Fix:", out.getvalue())


if __name__ == "__main__":
    unittest.main()
