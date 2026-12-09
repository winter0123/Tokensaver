# Add another Tokensaver plugin

1. Develop each plugin in its own GitHub repository. That repository owns the code, tests, binaries, releases and version history. Never copy plugin engines into the `Tokensaver` catalog.
2. Provide host-specific packages. For Codex use `.codex-plugin/plugin.json`; for Claude Code use `.claude-plugin/plugin.json`. Where convenient, keep both manifests and shared skill files in one package directory.
3. Register the upstream Git URL and exact package subdirectory in both marketplace catalogs using `git-subdir`. Keep their plugin IDs in the same order and use a reviewed branch, tag or commit ref.
4. For OpenCode, provide its own Git/npm package and document the exact install path. OpenCode has its own plugin manager; do not invent or publish an OpenCode `marketplace.json` format.
5. Keep host package versions aligned with the release version. For TokenSaver Docs, Codex, Claude Code and OpenCode package manifests and runtime pins are expected to agree. Run `python scripts/validate_marketplaces.py` before submitting catalog changes.
6. Update this repository's README and installation guide when adding a host or changing install/update behavior.
7. Test fresh installs, updates and coexistence with legacy versions in actual Codex, Claude Code and OpenCode clients. GitHub metadata and remote-file checks cannot prove host-level behavior.

The Tokensaver catalog must remain lightweight: metadata, install guidance and validation only. Do not trigger npm lifecycle scripts or untrusted downloads implicitly. Each upstream plugin repository remains responsible for reviewing its downloaded artifacts and validating checksums.
