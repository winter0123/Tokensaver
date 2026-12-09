#!/usr/bin/env python3
"""Validate Tokensaver catalogs and independent upstream plugin packages.

The marketplace stores metadata only. Plugin engines, host packages and releases
remain in their own repositories. This validator checks remote package metadata
and required files; it does not install or execute a host plugin.
"""
import json
import re
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
codex = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
claude = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
OPENCODE_PATH = "plugins/opencode"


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
        source = entry["source"]
        assert source["source"] in ("url", "git-subdir")
        assert source["url"].startswith("https://github.com/winter0123/")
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


def source_base(source):
    url = source["url"].removesuffix(".git")
    match = re.fullmatch(r"https://github\\.com/([^/]+)/([^/]+)", url)
    assert match, f"unsupported GitHub source URL: {source['url']}"
    owner, repository = match.groups()
    path = source["path"].strip("./")
    ref = source.get("ref") or "HEAD"
    return f"https://raw.githubusercontent.com/{owner}/{repository}/{ref}/{path}", owner, repository, path, ref


def validate_marketplace_packages():
    versions = {}
    checked = set()
    for entry in codex["plugins"]:
        source = entry["source"]
        if source["source"] != "git-subdir":
            continue
        base, owner, repository, path, ref = source_base(source)
        key = (owner, repository, path, ref)
        if key in checked:
            continue
        checked.add(key)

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
        codex_version = codex_manifest.get("version")
        claude_version = claude_manifest.get("version")
        assert codex_version and claude_version, "marketplace package version is missing"
        assert codex_version == claude_version, "Codex and Claude package versions differ"

        shell_version = re.search(r"(?m)^version=v?([0-9]+\\.[0-9]+\\.[0-9]+)$", contents["scripts/run.sh"])
        powershell_version = re.search(r"(?m)^\\$version = 'v?([0-9]+\\.[0-9]+\\.[0-9]+)'$", contents["scripts/run.ps1"])
        assert shell_version and shell_version.group(1) == codex_version, (
            "macOS launcher version does not match marketplace manifests"
        )
        assert powershell_version and powershell_version.group(1) == codex_version, (
            "Windows launcher version does not match marketplace manifests"
        )
        versions[entry["name"]] = codex_version
        print(f"OK: {entry['name']} Codex/Claude package {owner}/{repository}/{path}@{ref} v{codex_version}")

    return versions


def validate_opencode_package(versions):
    """Check the independent OpenCode Git package and its runtime version."""
    entry = next((item for item in codex["plugins"] if item["name"] == "tokensaver-docs"), None)
    assert entry, "tokensaver-docs must be present in the marketplace catalogs"
    _, owner, repository, _, ref = source_base(entry["source"])
    base = f"https://raw.githubusercontent.com/{owner}/{repository}/{ref}/{OPENCODE_PATH}"
    package = json.loads(fetch_remote_text(f"{base}/package.json"))
    assert package.get("name") == "tokensaver-docs-opencode", "unexpected OpenCode package name"
    assert package.get("repository", {}).get("url", "").removesuffix(".git") == (
        f"https://github.com/{owner}/{repository}"
    ), "OpenCode package repository does not match marketplace source"
    assert package.get("main") == "index.js", "OpenCode package entry point is missing or unexpected"

    package_version = package.get("version")
    assert package_version and package_version == versions["tokensaver-docs"], (
        "OpenCode package version does not match Codex/Claude marketplace versions"
    )
    index_source = fetch_remote_text(f"{base}/index.js")
    runtime_source = fetch_remote_text(f"{base}/runtime.js")
    assert "ensureTokenSaverExecutable" in index_source, "OpenCode entry point does not use the runtime resolver"
    runtime_version = re.search(r"""(?m)^const VERSION = ['"]v?([0-9]+\\.[0-9]+\\.[0-9]+)['"];""", runtime_source)
    assert runtime_version and runtime_version.group(1) == package_version, (
        "OpenCode runtime version does not match package and marketplace versions"
    )
    print(f"OK: OpenCode package {owner}/{repository}/{OPENCODE_PATH}@{ref} v{package_version}")


if __name__ == "__main__":
    validate_catalogs()
    package_versions = validate_marketplace_packages()
    validate_opencode_package(package_versions)
    print("OK: catalog metadata and all configured host package versions validated; host installation not verified")
