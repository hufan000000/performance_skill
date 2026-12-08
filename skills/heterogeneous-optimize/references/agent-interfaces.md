# Claude Code and Codex Interfaces

Both clients use the same `skills/heterogeneous-optimize/SKILL.md`, references, and template registry. These are plugin/skill entry points, not remote model APIs or an MCP service. Use the client's available file editor, shell, profiler access, and permissions; do not depend on conversation-specific tool names.

## Codex

The plugin root contains `.codex-plugin/plugin.json`, declaring `skills: "./skills/"`. UI metadata lives in `agents/openai.yaml` inside the shared skill. Once loaded, invoke `$heterogeneous-optimize` and describe the target workload/device. Natural-language discovery remains enabled.

The root `.agents/plugins/marketplace.json` registers this plugin from `./` under `heterogeneous-optimize-marketplace`. The [README installation guide](../../../README.md#installation) provides GitHub/local installation, verification, update, and removal commands. This repository does not install itself, edit personal configuration, or activate services. The compatibility manifest is intentional; adding a portable root manifest later requires checking OpenAI extension precedence rather than duplicating conflicting settings.

## Claude Code

The root `.claude-plugin/plugin.json` identifies the plugin. `.claude-plugin/marketplace.json` lists it from `./` under the same marketplace ID used by Codex; users can install from GitHub or a local checkout using the README instructions. Claude Code discovers the shared root `skills/` directory using its standard layout; no duplicate skill or extra command implementation is needed.

From the plugin root, local development commands are:

```sh
claude plugin validate .
claude --plugin-dir .
```

Inside that session, invoke:

```text
/heterogeneous-optimize:heterogeneous-optimize Analyze this workload and validate an optimization.
```

Pass the plugin root, not `.claude-plugin/`, to `--plugin-dir`. Namespaced skill invocation differs from Codex's dollar-prefixed invocation; the workflow and validation requirements are identical.

## Shared behavior and checks

Resolve resource links relative to their instruction file; manifest component paths resolve from the plugin root. Preserve host project instructions and tool permissions. Ask for critical missing workload/device information, not credentials for an unnecessary model endpoint.

Check both JSON manifests for matching identity/version, the shared SKILL frontmatter, YAML UI metadata, and local links. Run client-native validation when the client is available. Structural checks are not proof of plugin loading, model behavior, or target-device performance. Keep the template registry empty until real implementations are captured according to [operator-templates.md](operator-templates.md).

Official packaging references checked 2026-12-07: [OpenAI packaging](https://developers.openai.com/plugins/build/plugins), [Claude manifest](https://code.claude.com/docs/en/plugins/manifest-reference), and [Claude local development](https://code.claude.com/docs/en/plugins/create). APIs/formats can change; check installed-client compatibility when integrating.
