#!/usr/bin/env python3
"""Basic generated-site content and internal-link validation."""

from argparse import ArgumentParser
from html.parser import HTMLParser
from pathlib import Path

parser = ArgumentParser()
parser.add_argument("site", nargs="?", default="_site")
args = parser.parse_args()
site = Path(args.site)
index = site / "index.html"
architecture = site / "OH-MY-TASK.html"
favicon = site / "favicon.svg"
source = index.read_text(encoding="utf-8")
architecture_source = architecture.read_text(encoding="utf-8")

required = [
    "Oh My Task",
    "/skill:oh-my-task create a new task",
    "npx --yes github:nanasis/oh-my-task",
    "GitHub Copilot CLI",
    "~/.agents/skills/oh-my-task",
    "/skills reload",
    "Use /oh-my-task ...",
    "https://github.com/nanasis/oh-my-task",
    "https://nanasis.github.io/oh-my-task/",
    "--path /path/to/skills/oh-my-task",
    "The Pi extension stays invisible",
    "checkpointMode",
    "startupPrompt",
    "ignoredPaths",
    "project-links.json",
    "generate a completion document",
    "Too many agent tabs. Which task is this one?",
    "task: build-deploy-v2",
    "task name in the bottom status area",
    "--terminal-text: #23314f",
    "--terminal-footer-bg: #d4f0ec",
    'href="#terminal-tabs"',
    'href="OH-MY-TASK.html"',
    'rel="icon" href="favicon.svg"',
]
for value in required:
    if value not in source:
        raise SystemExit(f"Missing required site content: {value}")
if "oh-my-task-cli" in source:
    raise SystemExit("Internal CLI name must not be exposed on the user-facing site")
for legacy in ["The-JiahaoJiang", "the-jiahaojiang"]:
    if legacy in source or legacy in architecture_source:
        raise SystemExit(f"Legacy GitHub identity remains in generated site: {legacy}")
for value in ["System Architecture", "Implementation Details and Code Map", "packages/core/src/task-store.ts", 'rel="icon" href="favicon.svg"']:
    if value not in architecture_source:
        raise SystemExit(f"Architecture page is missing required content: {value}")
favicon_source = favicon.read_text(encoding="utf-8")
for value in ["<svg", "linearGradient", "Oh My Task"]:
    if value not in favicon_source:
        raise SystemExit(f"Favicon is missing required content: {value}")

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.fragments = []
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.add(values["id"])
        href = values.get("href", "")
        if href.startswith("#") and len(href) > 1:
            self.fragments.append(href[1:])

links = Links()
links.feed(source)
missing = sorted(set(links.fragments) - links.ids)
if missing:
    raise SystemExit(f"Broken internal links: {', '.join(missing)}")
print(f"Validated {index} ({len(source):,} bytes, {len(links.fragments)} internal links)")
print(f"Validated {architecture} ({len(architecture_source):,} bytes)")
print(f"Validated {favicon} ({len(favicon_source):,} bytes)")
