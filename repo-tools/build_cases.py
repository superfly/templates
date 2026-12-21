#!/usr/bin/env python3
"""Writes each example in repo-tools/broken/cases.toml out as a whole template folder.

Each one is a copy of repo-tools/broken/base/ with the example's own files put in,
its removed files taken out and its symlinks made. The top of cases.toml
describes the keys. Python 3.11 or later runs it, with nothing to install.

    python repo-tools/build_cases.py <out-dir>
"""

from __future__ import annotations

import argparse
import base64
import os
import shutil
import tomllib
from pathlib import Path

BROKEN = Path(__file__).resolve().parent / "broken"
BASE = BROKEN / "base"


def cases() -> dict[str, dict]:
    """Each example's table in cases.toml, by name."""
    return tomllib.loads((BROKEN / "cases.toml").read_text(encoding="utf-8"))


def content(value: str | dict[str, str]) -> bytes:
    """The bytes of one entry in an example's files."""
    if isinstance(value, str):
        return value.encode()
    if "base64" in value:
        return base64.b64decode(value["base64"], validate=True)
    return value["text"].encode(value["encoding"])


def build(out: Path) -> None:
    """Writes every example to out/<name>/. Fails when one of them is already there."""
    for name, case in cases().items():
        folder = out / name
        shutil.copytree(BASE, folder)
        for path in case.get("remove", []):
            (folder / path).unlink()
        for path, value in case.get("files", {}).items():
            (folder / path).parent.mkdir(parents=True, exist_ok=True)
            (folder / path).write_bytes(content(value))
        for path, target in case.get("symlinks", {}).items():
            (folder / path).unlink(missing_ok=True)
            os.symlink(target, folder / path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("out", type=Path, metavar="out-dir", help="the folder to write the examples to")
    build(parser.parse_args().out)
