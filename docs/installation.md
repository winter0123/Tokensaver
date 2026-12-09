# Installing TokenSaver Docs from Tokensaver

Tokensaver is a **catalog**, not a monorepo. It does not bundle plugin engines, copy source code, or modify existing installations. The independent `winter0123/tokensaver-docs` repository owns the implementation, tests, host packages and releases.

## Codex

```sh
codex plugin marketplace add winter0123/Tokensaver
```

Open the plugin manager and install `tokensaver-docs@tokensaver`. The marketplace source resolves to `marketplace-plugin/` in the independent `tokensaver-docs` repository. It contains the Codex manifest, skill and native CLI launchers. No manual MCP server registration is needed.

## Claude Code

```sh
claude plugin marketplace add winter0123/Tokensaver
claude plugin install tokensaver-docs@tokensaver
```

The marketplace resolves the same upstream `marketplace-plugin/` directory, including its Claude Code manifest and SKILL.

## OpenCode

OpenCode does not consume Codex/Claude marketplace files. Install its separate package directly from the upstream repository:

```sh
opencode plugin add 'github:winter0123/tokensaver-docs#main::path:plugins/opencode'
```

The package includes its JS plugin, research-routing settings, skill and native runtime resolver. No manual MCP server registration is required. The existing OpenCode native ZIP installer remains another self-contained option.

## Updates and versioning

Tokensaver's marketplace entries use the upstream `main` ref; the plugin code and release lifecycle remain in `tokensaver-docs`.

- **Codex / Claude Code:** refresh the marketplace plugin through the respective host's plugin manager. A Tokensaver catalog change alone does not update the upstream plugin's runtime.
- **OpenCode:** the Git-installed package is updated from its configured upstream Git source with `opencode plugin update`.
- **Native CLI runtime:** the current package is **v0.5.11**. The Codex/Claude launchers and OpenCode runtime resolver pin the runtime release. A new runtime release requires an upstream package change that updates those pins; changing this catalog does not silently change the runtime.

The catalog CI checks that Codex, Claude Code and OpenCode package versions match and verifies their remote package files. It does not perform a real host installation or prove that a host has refreshed its installed plugin.

## Runtime download and platform support

On first use, the launchers may download the matching platform artifact from the upstream GitHub Release, verify its SHA-256 checksum and store it in a per-user cache. They do not run another agent installer or edit MCP settings. No global `PATH` modification is required.

- macOS: arm64/x64
- Windows: x64
- Linux: no packaged native binary; install from source separately.

Network connectivity, firewall rules and OS execution policies may affect download or launch. A first-use download is a side effect; agents should inform the user and respect approval requirements. Checksums protect against accidental corruption or substitution relative to the published manifest, but are not a signature for release provenance.

## Existing installations

The legacy `tokensaver-docs-marketplace` is not automatically removed, migrated or overwritten. Avoid enabling both legacy and new Codex/Claude versions simultaneously. Keep existing data and caches. This marketplace is an additional shared catalog, not an automatic migration of old marketplace entries.

## Verification status

GitHub Actions validates catalog metadata, remote manifests, host package files and cross-host version consistency. These checks are not substitutes for fresh installation/update tests inside actual Codex, Claude Code and OpenCode clients on macOS/Windows.
