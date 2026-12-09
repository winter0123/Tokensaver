# Tokensaver

**Central catalog for independent AI token-optimization plugins.** Tokensaver lists plugins and their host-specific installation sources; it does not contain plugin engines or combine their code.

| Plugin | Source repository | Current package | Supported host |
| --- | --- | --- | --- |
| **TokenSaver Docs** | [winter0123/tokensaver-docs](https://github.com/winter0123/tokensaver-docs) | v0.5.11 | Codex, Claude Code, OpenCode |

Each plugin repository remains the source of truth for its code, tests, releases and version. The Codex and Claude Code marketplace manifests in this repository point to the independent `marketplace-plugin/` directory. OpenCode uses its own Git package path in that same upstream repository.

## Codex

```sh
codex plugin marketplace add winter0123/Tokensaver
```

Then select **TokenSaver Docs** from the Codex plugin manager. The marketplace loads the independent [SKILL + CLI package](https://github.com/winter0123/tokensaver-docs/tree/main/marketplace-plugin). You do **not** configure an MCP server. On first document operation, the launcher may download the pinned native runtime (v0.5.11) from the plugin repository's GitHub Releases.

## Claude Code

```sh
claude plugin marketplace add winter0123/Tokensaver
claude plugin install tokensaver-docs@tokensaver
```

The same independent SKILL + CLI package is installed. No manual MCP configuration is required.

## OpenCode

OpenCode uses its own plugin management system, **not** the Codex/Claude marketplace catalogs:

```sh
opencode plugin add 'github:winter0123/tokensaver-docs#main::path:plugins/opencode'
```

This installs the independent OpenCode package from the upstream repository. It resolves a bundled CLI or prepares a checksummed cached runtime on first use; users do not register an MCP server.

## Updates and version ownership

- **Plugin code and releases:** maintained only in each plugin's own repository.
- **Codex / Claude Code catalog:** this repository tells the host where the independent package lives. Refresh the marketplace/plugin through the host's plugin manager to receive upstream package changes.
- **OpenCode package:** installed from the upstream Git path above; use `opencode plugin update` to refresh that Git-installed package.
- **Native runtime:** the package launchers pin a release version. Updating the marketplace catalog alone does not change that pin; a new upstream plugin release must update its launchers/runtime resolver as well.

The validator checks that the Codex, Claude Code and OpenCode package versions agree and that their required remote files exist. These checks do **not** replace fresh installation/update tests in actual Codex, Claude Code and OpenCode clients.

## Runtime support

Native bundles are currently released for **macOS arm64/x64 and Windows x64**; Linux remains source-install only. Existing standalone release ZIP installers remain supported and are not removed or migrated automatically. Image/audio provider choices and consent remain separate from installing the plugin.

See [installation and migration](docs/installation.md) and [how to add another plugin](docs/development.md).
