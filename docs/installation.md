# Installing TokenSaver Docs from Tokensaver

This marketplace is a catalog of independent plugins; it does not bundle plugin engines or modify existing installations. Codex and Claude Code resolve the plugin package from the independent `winter0123/tokensaver-docs` repository.

## Codex

```sh
codex plugin marketplace add winter0123/Tokensaver
```

Open the plugin manager and install `tokensaver-docs@tokensaver`. The Git source points to `marketplace-plugin/`, which contains the required `.codex-plugin/plugin.json`, skill and native CLI launchers. No manual MCP server registration is needed.

## Claude Code

```sh
claude plugin marketplace add winter0123/Tokensaver
claude plugin install tokensaver-docs@tokensaver
```

The Git source points at the same `marketplace-plugin/` directory, including its `.claude-plugin/plugin.json` and SKILL.

## OpenCode

OpenCode does not consume Codex/Claude marketplace files. Its own Git package is installed independently:

```sh
opencode plugin add 'github:winter0123/tokensaver-docs#main::path:plugins/opencode'
```

The package includes its JS plugin, research-routing settings, skill and native runtime resolver. No manual MCP server registration is required. The existing OpenCode native ZIP installer remains another self-contained option.

## First use and runtime download

The Codex/Claude SKILL + CLI package runs `scripts/run.sh` on macOS or `scripts/run.ps1` on Windows. OpenCode calls its native runtime resolver. The launchers currently pin **v0.5.9** and, when needed, download the matching platform artifact from `winter0123/tokensaver-docs` GitHub Releases, verify it against the published SHA-256 checksums, and store it in a per-user cache. They do **not** run another agent installer or edit MCP settings. No global `PATH` modification is required.

- macOS: arm64/x64
- Windows: x64
- Linux: no packaged native binary; install from source separately.

Network connectivity, firewall rules and OS execution policies may affect the download or launch. A first-use download is a side effect; agents should inform the user and respect approval requirements. Checksums protect against accidental corruption or substitution relative to the published manifest but are **not** a signature for release provenance.

## Existing installations

The legacy `tokensaver-docs-marketplace` is not automatically removed, migrated or overwritten. Avoid enabling both legacy and new Codex/Claude versions simultaneously. Keep existing data and caches. This marketplace is an additional shared catalog, not a migration of the old marketplace entry.

## Verification status

The catalog and remote package files are checked by `scripts/validate_marketplaces.py` in GitHub Actions. Source CI for TokenSaver Docs passed for the v0.5.9 main commit. These checks confirm metadata and required files, **not** successful installation inside an actual Codex, Claude Code or OpenCode client. Fresh host-level installation and update tests on macOS/Windows remain necessary before making a production-ready or one-click claim.
