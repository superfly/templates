import re
import sys
import tomllib
import urllib.request
from importlib.metadata import distributions

APPROVED = {
    "0BSD", "Apache 2.0", "Apache 2.0 License", "Apache License, Version 2.0", "Apache Software License",
    "Apache-2.0", "Apache-2.0 WITH LLVM-exception", "BSD License", "BSD-2-Clause", "BSD-3-Clause", "BSL-1.0",
    "CC0-1.0", "CNRI-Python", "GNU Lesser General Public License v3 LGPLv3", "ISC", "ISC License ISCL",
    "LGPL-3.0-only", "MIT", "MIT License", "MIT-0", "MIT-CMU", "MPL-2.0", "Mozilla Public License 2.0 MPL 2.0",
    "PSF-2.0", "Python Software Foundation License", "Zlib",
}  # fmt: skip


def stated_licenses(meta):
    classifiers = [c.split(" :: ")[-1] for c in meta.get_all("Classifier") or [] if c.startswith("License ::")]
    first_line = (meta.get("License") or "").strip().split("\n")[0]
    named = [meta.get("License-Expression")] if "License-Expression" in meta else classifiers or [first_line]
    parts = [part for name in named for part in re.split(r" AND | OR ", re.sub(r"[()]", "", name))]
    return [part for part in parts if part != "OSI Approved"] or [first_line]


reviewed = tomllib.load(sys.stdin.buffer)
problems = []
print("This image holds the software below. Each part keeps its own license.\n")

for dist in sorted(distributions(), key=lambda d: d.name.lower()):
    entry = reviewed.get(dist.name, {})
    licenses = [entry["license"]] if "license" in entry else stated_licenses(dist.metadata)
    files = [
        str(f)
        for f in dist.files or []
        if re.search(r"licen[cs]e|copying|notice", f.name, re.I) and f.suffix not in (".py", ".pyc")
    ]
    if "license" not in entry and not set(licenses) <= APPROVED:
        problems.append(f"{dist.name}: check its license, {licenses}")
    if "text" not in entry and not any(re.search(r"licen[cs]e|copying", f, re.I) for f in files):
        problems.append(f"{dist.name}: no license text")
    print(f"{dist.name} {dist.version}")
    print(f"  License: {', '.join(licenses)}")
    print(f"  Source: https://pypi.org/project/{dist.name}/{dist.version}/")
    print(f"  License text: {', '.join(files) or 'below'}\n")

if problems:
    sys.exit("\n".join(problems) + "\nAdd each one to the .licenses.toml file after you read its license.")

for name, entry in reviewed.items():
    if "source" in entry:
        print(f"{name}\n  License: {entry['license']}\n  Source: {entry['source']}\n  License text: below\n")
for name, entry in reviewed.items():
    for url in entry.get("text", []):
        with urllib.request.urlopen(url) as response:
            print(f"{'=' * 80}\n{name}\n{url}\n\n{response.read().decode()}")
