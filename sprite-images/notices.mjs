import { readFileSync, readdirSync } from "node:fs";
import { basename, dirname, join, relative } from "node:path";

const APPROVED = new Set([
  "0BSD", "AFL-2.1", "Apache-2.0", "BlueOak-1.0.0", "BSD-2-Clause", "BSD-3-Clause", "CC0-1.0", "ISC", "MIT", "MIT-0",
  "Unlicense", "Zlib",
]);
const SPDX = "https://raw.githubusercontent.com/spdx/license-list-data/v3.27.0/text";

const [root, reviewedFile] = process.argv.slice(2);
const reviewed = JSON.parse(readFileSync(reviewedFile, "utf8"));
const packages = new Map();
const problems = [];

function statedLicense({ license, licenses }) {
  const named = [license ?? licenses ?? []].flat().map((l) => l.type ?? l);
  return named.join(" OR ");
}

function isApproved(license) {
  const choices = license.replace(/^\(([^()]*)\)$/, "$1").split(" OR ");
  return choices.some((choice) => choice.split(" AND ").every((l) => APPROVED.has(l)));
}

for (const entry of readdirSync(root, { recursive: true, withFileTypes: true })) {
  if (entry.name !== "package.json" || !entry.isFile()) continue;
  const dir = entry.parentPath;
  const scope = basename(dirname(dir)).startsWith("@") ? dirname(dir) : dir;
  if (basename(dirname(scope)) !== "node_modules") continue;
  const meta = JSON.parse(readFileSync(join(dir, "package.json"), "utf8"));
  const id = `${meta.name} ${meta.version}`;
  const stated = statedLicense(meta);
  const license = reviewed.packages[meta.name]?.[stated] ?? stated;
  if (!reviewed.packages[meta.name]?.[stated] && !isApproved(stated)) problems.push(`${id}: check its license, "${license}"`);
  const files = readdirSync(dir).filter((f) => /licen[cs]e|copying|notice/i.test(f) && !/\.[cm]?js$/.test(f));
  const found = packages.get(id) ?? { ...meta, license, files: [] };
  found.files.push(...files.map((f) => relative(root, join(dir, f))));
  packages.set(id, found);
}

if (problems.length) {
  console.error(problems.join("\n"));
  console.error("Add each one to the .licenses.json file after you read its license.");
  process.exit(1);
}

const texts = new Set();
console.log("This image holds the software below. Each part keeps its own license.\n");
for (const [name, part] of Object.entries(reviewed.parts)) {
  console.log(`${name}\n  License: ${part.license}\n  Source: ${part.source}\n  License text: ${part.file ?? "below"}\n`);
  for (const text of part.text ?? []) texts.add(text);
}
for (const [id, { name, version, author, license, files }] of [...packages].sort()) {
  const by = typeof author === "string" ? author : author?.name;
  console.log(id);
  if (by) console.log(`  Author: ${by}`);
  console.log(`  License: ${license}`);
  console.log(`  Source: https://www.npmjs.com/package/${name}/v/${version}`);
  console.log(`  License text: ${files.join(", ") || "below"}\n`);
  if (!files.length) for (const l of license.split(/ OR | AND /)) texts.add(`${SPDX}/${l.replace(/[()]/g, "")}.txt`);
}
for (const url of texts) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`${url}: ${response.status}`);
  console.log(`${"=".repeat(80)}\n${url}\n\n${await response.text()}`);
}
