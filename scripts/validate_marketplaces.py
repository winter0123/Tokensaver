#!/usr/bin/env python3
"""Validate marketplace catalogs and the remote Git subdirectory packages.

This checks catalog metadata and source-file availability. It does not install
or execute a plugin in Codex, Claude Code, or OpenCode.
"""
import json
import re
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
codex = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
claude = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))


def validate_catalogs():
    assert codex["name"] == claude["name"] == "tokensaver"
    assert codex.get("interface", {}).get("displayName") == "Tokensaver"
    assert claude["owner"]["name"] == "winter0123"
    assert isinstance(codex["plugins"], list) and codex["plugins"]
    assert isinstance(claude["plugins"], list) and claude["plugins"]

    codex_ids = [plugin["name"] for plugin in codex["plugins"]]
    claude_ids = [plugin["name"] for plugin in claude["plugins"]]
    assert len(codex_ids) == len(set(codex_ids)), "duplicate Codex plugin IDs"
    assert len(claude_ids) == len(set(claude_ids)), "duplicate Claude plugin IDs"
    assert codex_ids == claude_ids, "Codex and Claude plugin IDs differ"

    for entry in codex["plugins"]:
        assert entry["source"]["source"] in ("url", "git-subdir")
        assert entry["source"]["url"].startswith("https://github.com/winter0123/")
        assert entry["policy"]["installation"] == "AVAILABLE"
        assert entry["policy"]["authentication"] == "ON_INSTALL"
    for entry in claude["plugins"]:
        assert entry["source"]["source"] in ("github", "git-subdir")
        assert entry.get("displayName")


def fetch_remote_text(url):
    request = Request(url, headers={"User-Agent": "Tokensaver-marketplace-validator"})
    try:
        with urlopen(request, timeout=20) as response:
            return response.read().decode("utf-8")
    except (HTTPError, URLError, TimeoutError) as error:
        raise AssertionError(f"remote plugin file unavailable: {url}: {error}") from error


def validate_remote_sources():
    """Resolve each git-subdir source and verify its host manifests and assets."""
    checked = set()
    for entry in codex["plugins"]:
        source = entry["source"]
        if source["source"] != "git-subdir":
            continue
        url = source["url"].removesuffix(".git")
        match = re.fullmatch(r"https://github\\.com/([^/]+)/([^/]+)", url)
        assert match, f"unsupported GitHub source URL: {source['url']}"
        owner, repository = match.groups()
        path = source["path"].strip("./")
        ref = source.get("ref") or "HEAD"
        key = (owner, repository, path, ref)
        if key in checked:
            continue
        checked.add(key)

        base = f"https://raw.githubusercontent.com/{owner}/{repository}/{ref}/{path}"
        required = (
            ".codex-plugin/plugin.json",
            ".claude-plugin/plugin.json",
            "skills/tokensaver-docs/SKILL.md",
            "scripts/run.sh",
            "scripts/run.ps1",
        )
        contents = {name: fetch_remote_text(f"{base}/{name}") for name in required}
        codex_manifest = json.loads(contents[".codex-plugin/plugin.json"])
        claude_manifest = json.loads(contents[".claude-plugin/plugin.json"])
        assert codex_manifest.get("name") == entry["name"], (
            f"Codex manifest ID does not match catalog entry {entry['name']}"
        )
        assert claude_manifest.get("name") == entry["name"], (
            f"Claude manifest ID does not match catalog entry {entry['name']}"
        )
        assert codex_manifest.get("version"), "Codex manifest version is missing"
        assert claude_manifest.get("version"), "Claude manifest version is missing"
        assert "version=" in contents["scripts/run.sh"], "macOS launcher has no pinned version"
        assert "$version" in contents["scripts/run.ps1"], "Windows launcher has no pinned version"
        print(
            f"OK: {entry['name']} source {owner}/{repository}/{path}@{ref} "
            f"(Codex {codex_manifest['version']}, Claude {claude_manifest['version']})"
        )


if __name__ == "__main__":
    validate_catalogs()
    validate_remote_sources()
    print("OK: marketplace catalogs and remote package files validated; host installation not verified")
