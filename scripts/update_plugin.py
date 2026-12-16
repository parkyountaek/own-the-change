"""Check or update an existing Own The Change GitHub marketplace installation."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

NAME = "own-the-change"
PLUGIN = f"{NAME}@{NAME}"
REPO = f"parkyountaek/{NAME}"
URL = f"https://github.com/{REPO}"


def query(*args):
    result = subprocess.run([*args, "--json"], check=True, stdout=subprocess.PIPE, text=True)
    return json.loads(result.stdout)


def unique(entries, label):
    matches = list(entries)
    if len(matches) != 1:
        raise ValueError(f"Expected one {label} for {PLUGIN}, found {len(matches)}")
    return matches[0]


def catalog_version(host):
    data = query(host, "plugin", "marketplace", "list")
    entries = data["marketplaces"] if host == "codex" else data
    catalog = unique((item for item in entries if item["name"] == NAME), "marketplace")
    if host == "codex":
        source = catalog["marketplaceSource"]
        official = source["sourceType"] == "git" and source["source"] in (URL, URL + ".git")
        manifest = Path(catalog["root"]) / "plugins/own-the-change/.codex-plugin/plugin.json"
    else:
        official = catalog["source"] == "github" and catalog.get("repo") == REPO
        manifest = Path(catalog["installLocation"]) / "plugins/claude-code/own-the-change/.claude-plugin/plugin.json"
    if not official:
        raise ValueError(f"Expected the GitHub marketplace from {REPO}. Check the marketplace source.")
    return json.loads(manifest.read_text(encoding="utf-8"))["version"]


def installed(host, scope):
    if host == "codex":
        entries = query(host, "plugin", "list", "--marketplace", NAME)["installed"]
        matches = (item for item in entries if item["pluginId"] == PLUGIN)
    else:
        entries = query(host, "plugin", "list")
        matches = (item for item in entries if item["id"] == PLUGIN and item["scope"] == scope)
    return unique(matches, "installation")


def version(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", value):
        raise ValueError(f"Unsupported plugin version: {value!r}")
    return tuple(map(int, value.split(".")))


def update(host, scope, check):
    before = installed(host, scope)
    current = version(before["version"])
    target = catalog_version(host)
    if not check:
        action = "upgrade" if host == "codex" else "update"
        subprocess.run([host, "plugin", "marketplace", action, NAME], check=True)
        target = catalog_version(host)
    print(f"{host}: installed {before['version']}, catalog {target}, enabled={before['enabled']}", flush=True)
    if current > version(target):
        raise ValueError("Installed version is newer. Refusing to downgrade.")
    if current == version(target):
        return 0
    if check:
        return 1
    if host == "codex":
        if before["enabled"] is not True:
            raise ValueError("Codex plugin is disabled. Enable it before using plugin add.")
        command = ["codex", "plugin", "add", PLUGIN]
    else:
        command = ["claude", "plugin", "update", PLUGIN, "--scope", scope]
    subprocess.run(command, check=True)
    after = installed(host, scope)
    if after["version"] != target or after["enabled"] != before["enabled"]:
        raise ValueError(f"Unexpected installation after update. Check {host} plugin list.")
    print(f"Updated to {target}. Start a new {host} session.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=("claude", "codex"))
    parser.add_argument("--scope", choices=("user", "project", "local"), help="Claude only (default: user)")
    parser.add_argument("--check", action="store_true", help="Compare against the cached catalog without refreshing")
    args = parser.parse_args()
    if args.host == "codex" and args.scope:
        parser.error("--scope applies only to Claude")
    try:
        return update(args.host, args.scope or "user", args.check)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"Plugin check or update failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
