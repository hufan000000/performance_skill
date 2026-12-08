# Heterogeneous Performance Optimization

Version 0.8.0. An English, skills-only plugin for Claude Code and Codex. Both clients share one workflow: measure, locate the bottleneck, change one thing, validate, then keep or revert.

The guides cover Linux x86-64 CPUs, NVIDIA CUDA, and AMD ROCm/HIP. GPU guidance has been checked against official documentation; it has not been validated on GPU hardware. This plugin uses the host agent's editing and execution tools and does not include an MCP server, device driver, or execution backend.

## Installation

Install Git and a current Codex or Claude Code client, and complete that client's normal sign-in. No additional model API key is required by this plugin. Profilers, compilers, and device runtimes are needed only on the machine where you measure workloads. Windows/macOS can host the agent; the optimization guides target Linux.

GitHub repository: [hufan000000/performance_skill](https://github.com/hufan000000/performance_skill). The plugin ID is `heterogeneous-optimize`; the marketplace ID is `heterogeneous-optimize-marketplace`, regardless of the GitHub repository name.

### Codex: GitHub import through the interface

Workspace administrators can use the supported GitHub import flow:

1. Open **Admin > Plugins > Add > Import marketplace**.
2. Set **Source** to `https://github.com/hufan000000/performance_skill`.
3. Leave **Path** empty: the marketplace is at the repository root. Do not enter `.agents/plugins/marketplace.json` in this field.
4. Set **Branch, tag, or commit** to `main`, or leave it empty to track the default branch.
5. Select **Import marketplace** and complete GitHub authorization if requested.
6. Review **Import results** and make **Heterogeneous Performance Optimization** available to the intended workspace roles.
7. Open the Plugins Directory under your workspace, open this plugin, and install it with the **+** button. Start a new chat to use it.

This route requires workspace admin access. Publishing a GitHub repository does not automatically list a plugin in the public directory. Personal/local clients can register the repository with the single command below and then install through the Plugins Directory; a generic personal-account "install any GitHub URL" interface is not documented. See [official GitHub import instructions](https://learn.chatgpt.com/docs/enterprise/plugin-management).

### Codex: install from GitHub

To register the GitHub source for a personal/local client, run:

```sh
codex plugin marketplace add hufan000000/performance_skill
```

Restart the desktop app, open the Plugins Directory, choose **Heterogeneous Performance Optimization**, and install it with **+**. If you prefer terminal installation:

```sh
codex plugin add heterogeneous-optimize@heterogeneous-optimize-marketplace
codex plugin list
```

Start a new Codex session in the project you want to optimize, then enter:

```text
$heterogeneous-optimize Establish a baseline for this Linux x86-64 workload, identify its main bottleneck, and validate one optimization.
```

For the desktop app, restart it after registering the marketplace, open the Plugins Directory, select **Heterogeneous Performance Optimization**, and install/enable the plugin if needed. If your client does not recognize `codex plugin add`, use the directory install flow after registering the marketplace. See [OpenAI's plugin guide](https://developers.openai.com/plugins/build/plugins) for current client support.

### Codex: install a local checkout

```sh
git clone https://github.com/hufan000000/performance_skill.git heterogeneous-optimize
cd heterogeneous-optimize
codex plugin marketplace add .
codex plugin add heterogeneous-optimize@heterogeneous-optimize-marketplace
```

This registers a persistent local marketplace; keep the checkout in place. To try the workflow without installing a plugin, open a Codex session that can read the checkout and explicitly request: "Read `/absolute/path/to/heterogeneous-optimize/skills/heterogeneous-optimize/SKILL.md` and apply it to this workload." That is a one-session instruction, not plugin registration or a test of plugin discovery.

### Claude Code: install from GitHub

Run in a terminal:

```sh
claude plugin marketplace add hufan000000/performance_skill
claude plugin install heterogeneous-optimize@heterogeneous-optimize-marketplace --scope user
claude plugin list
```

Start Claude Code in the project to optimize, then enter:

```text
/heterogeneous-optimize:heterogeneous-optimize Establish a baseline for this workload and validate one optimization.
```

`--scope user` makes the installation available across your projects. See [Claude Code installation](https://code.claude.com/docs/en/plugins/install) for project/local scopes and activation status. This entry point is for Claude Code; it does not configure the Claude API or the general Claude chat interface.

### Claude Code: try or install a local checkout

From a checkout created with the `git clone` command above, run:

```sh
claude plugin validate .
claude --plugin-dir .
```

`--plugin-dir` loads this directory for that session. When launching from another project, use `claude --plugin-dir /absolute/path/to/heterogeneous-optimize`. Pass the repository root, not its `.claude-plugin/` subdirectory. Quote paths containing spaces.

For a persistent local installation, run from the checkout:

```sh
claude plugin marketplace add .
claude plugin install heterogeneous-optimize@heterogeneous-optimize-marketplace --scope user
```

Use either temporary loading or persistent installation when testing, to avoid loading duplicate copies. Local marketplace packaging follows the [Claude Code marketplace guide](https://code.claude.com/docs/en/plugins/create-marketplace).

### Verify and troubleshoot

After loading, invoke the skill with a real workload and ask it to identify the selected device guide, the baseline plan, and missing measurements. It should establish evidence before proposing a speedup. Seeing an installed plugin in a list confirms registration, not successful profiling or improved performance.

- **Unknown marketplace:** register `hufan000000/performance_skill` or the local checkout before installing. Both catalogs use `heterogeneous-optimize-marketplace`.
- **Skill missing:** confirm the plugin is installed/enabled, start a new session, and check that the complete `skills/heterogeneous-optimize/` directory is present. Claude plugin skills use the namespaced command shown above.
- **Unknown CLI command:** inspect `codex plugin --help` or `claude plugin --help` and update the client. Codex desktop users can use the Plugins Directory flow.
- **Private repository:** ensure Git access works with your existing credentials. This plugin supplies no authentication service.
- **Wrong checkout after editing:** local development changes and installed cache copies can differ. Reinstall/refresh the installed plugin or use Claude's `--plugin-dir` for local development.

### Update or uninstall

For a GitHub-backed Codex installation, refresh the catalog, then use the plugin's update action in the Plugins Directory if offered and restart the client:

```sh
codex plugin marketplace upgrade heterogeneous-optimize-marketplace
```

For a local checkout, run `git pull --ff-only` in that checkout first. Marketplace refresh alone is not proof that an installed plugin's cached files have changed; verify its displayed version after updating.

For Claude Code:

```sh
claude plugin marketplace update heterogeneous-optimize-marketplace
claude plugin update heterogeneous-optimize@heterogeneous-optimize-marketplace
```

To uninstall the plugin from either client, run the matching command:

```sh
codex plugin remove heterogeneous-optimize@heterogeneous-optimize-marketplace
claude plugin uninstall heterogeneous-optimize@heterogeneous-optimize-marketplace
```

Removing a plugin and removing a marketplace are separate operations. See the [Claude plugin command reference](https://code.claude.com/docs/en/plugins/cli-reference) for scopes and marketplace removal.

## GitHub distribution

The repository root is also the plugin root. Keep these hidden directories in Git:

```text
.agents/plugins/marketplace.json    Codex marketplace, plugin source ./
.codex-plugin/plugin.json          Codex plugin identity and shared skills path
.claude-plugin/marketplace.json    Claude Code marketplace, plugin source ./
.claude-plugin/plugin.json         Claude Code plugin identity
skills/heterogeneous-optimize/    Shared skill, device guides, and references
```

Both catalogs point at the root so the same repository can be installed by either client without duplicating skills. The JSON catalogs contain no GitHub URL that needs replacement. Source paths follow [Claude's marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference); Codex metadata follows the OpenAI guide linked above.

Before publishing:

1. Confirm the repository URL and default branch still match the installation instructions.
2. Choose a license for your original contributions and add its `LICENSE` file. No license has been selected in this repository; source citations do not grant redistribution rights to third-party material.
3. Include the four JSON files above, the complete shared skill, this README, and `.gitignore`. Keep `/tmp/` excluded: it contains local review material, backups, and validation dependencies.
4. Validate with `claude plugin validate .` where available, then test installation from a fresh clone in each supported client before tagging a release. Keep the versions in both plugin manifests synchronized.

Run `python scripts/validate_plugin.py` to check both plugin manifests, both marketplace catalogs, the shared skill, and relative documentation links. GitHub Actions runs the same check on pushes and pull requests. It does not install either client or measure workload performance.

The documented commands and admin import flow were checked against official documentation and the available Codex CLI help on 2026-12-07. Client-native test results are recorded in [installation verification](INSTALLATION-VERIFICATION.md). Structural checks alone do not establish end-to-end interface compatibility.

See [client interfaces](skills/heterogeneous-optimize/references/agent-interfaces.md) for the shared skill contract and validation boundaries.

## Shared skill

[SKILL.md](skills/heterogeneous-optimize/SKILL.md) routes tasks to device guides and loads references only when needed.

| Location | Purpose |
| --- | --- |
| `agents/openai.yaml` | Codex skill display and invocation metadata |
| `devices/` | Linux CPU, CUDA, and ROCm/HIP guides |
| `references/measurement.md` | Reproducible benchmarks, tail latency, and regression checks |
| `references/heterogeneous.md` | Offload decisions and end-to-end costs |
| `references/gpu-measurement.md` | GPU timing, bottlenecks, and correctness |
| `references/cuda-scheduling.md` | Submission, queues, and concurrency diagnosis |
| `references/attention-pipeline.md` | Softmax/attention pipelines and state invariants |
| `references/compact-fields.md` | Bit-fields, narrow metadata, bitmaps, and concurrency/layout gates |
| `references/operator-families.md` | Elementwise, reduction, norm, and attention skeletons |
| `references/operator-templates.md` | Contract matching, bounded parameters, and validation evidence |
| `assets/templates/index.json` | Device/operator template registry |
| `references/add-device.md` | Adding another device |
| `references/sources.md` | Sources, review coverage, and adoption limits |

Paths in this table are relative to `skills/heterogeneous-optimize/`.

Templates match device, operator family, semantics, dtype, shape, layout, aliasing, and toolchain constraints. Agents fill permitted slots and select bounded configurations while preserving the validated computation and synchronization skeleton. The registry is intentionally empty: no hardware-validated templates are claimed. This is an agent workflow and index, not an automatic code generator.

## Review history

- 0.3.0: reviewed all 123 official slide pages and a complete third-party transcript of *When Nanoseconds Matter*, including queue broadcast/overwrite semantics and explicit data-race limits. Checked key sections of the supplied 2026 Agner Fog manual and added CPU/GPU adoption boundaries. This does not claim an official transcript or a full-video review.
- 0.4.0: added CUDA scheduling diagnosis and attention/softmax pipeline invariants. Unverified hardware counts, register operations, and hypothetical hardware capabilities are excluded.
- 0.5.0: added device/operator template reuse with correctness and performance evidence requirements.
- 0.6.0: translated all distributed skill documentation and metadata into English; added Claude Code entry metadata alongside the Codex entry point.

- 0.7.0: distilled Abseil Performance Hints into cost screening, flat-profile diagnosis, bulk/workspace contracts, observability checks, and code-size rules. Historical constants and example gains are not defaults; no article implementations are bundled.

- 0.8.0: added conditional compact-field/bitmap guidance, candidate screening, concurrency and ABI gates, and CPU/GPU validation requirements. No blanket bool rewrite or speedup claim.

Only original workflow guidance and source references are distributed. The source manuals and full transcripts are not bundled. Hardware performance claims require measurements on the target device.
