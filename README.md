# Tokensaver

**Lightweight marketplace for independent AI token-optimization plugins.**

| Plugin | Repository | Supported host |
| --- | --- | --- |
| **TokenSaver Docs** | [winter0123/tokensaver-docs](https://github.com/winter0123/tokensaver-docs) | Codex, Claude Code, OpenCode |

## Codex

```sh
codex plugin marketplace add winter0123/Tokensaver
```

Then select **TokenSaver Docs** from the Codex plugin manager. The marketplace loads the independent [SKILL + CLI package](https://github.com/winter0123/tokensaver-docs/tree/main/marketplace-plugin). You do **not** configure an MCP server. The first actual document operation may download the pinned native runtime (v0.5.9) from the plugin's GitHub Releases.

## Claude Code

```sh
claude plugin marketplace add winter0123/Tokensaver
claude plugin install tokensaver-docs@tokensaver
```

The same SKILL + CLI package is installed. No manual MCP configuration.

## OpenCode

OpenCode uses its own plugin management system, **not** the Codex/Claude marketplace catalogs:

```sh
opencode plugin add 'github:winter0123/tokensaver-docs#main::path:plugins/opencode'
```

This points at the independent OpenCode plugin package in the same repository. The plugin resolves a bundled CLI or prepares a checksummed cached runtime on first startup/use. It manages its own internal tools; the user does not register an MCP server.

## Runtime and status

First use can require an HTTPS download from GitHub Releases, with SHA-256 verification. Native bundles are currently released for **macOS arm64/x64 and Windows x64**; Linux remains source-install only. Existing standalone release ZIP installers remain supported and are not removed or migrated automatically. Image/audio AI provider choices and consent remain separate from installing the plugin.

The Codex and Claude Code catalogs are published on this repository's `main` branch and point to the independent `tokensaver-docs/marketplace-plugin` directory. OpenCode is installed from its own Git package path. Marketplace validation checks catalog consistency and verifies that the remote package contains its required manifests, skill and launchers. **These checks do not replace fresh host-level installation tests** in Codex, Claude Code and OpenCode on macOS/Windows.

See [installation and migration](docs/installation.md) and [how to add another plugin](docs/development.md).
