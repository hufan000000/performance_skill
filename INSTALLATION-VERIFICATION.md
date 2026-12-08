# Installation Verification

Verification date: 2026-12-08. Plugin version: 0.7.0.

## Scope

The repository contains a native Codex marketplace and a Claude-compatible marketplace, both referencing the shared root plugin. The README documents the supported GitHub import interface for workspace administrators and a registration-plus-directory flow for personal/local clients.

## Checks

- Local packaging: JSON manifests/catalogs, source paths, shared skill metadata, local links, and English documentation are checked by `scripts/validate_plugin.py`.
- GitHub publication: all 28 package files published to `main` at commit `34728bc251d2c9c75d5c39c69f1a609f393668aa`.
- GitHub Actions: [packaging run 47952626488](https://github.com/hufan000000/performance_skill/actions/runs/47952626488) passed on that commit.
- Codex GitHub source discovery: `codex plugin marketplace add hufan000000/performance_skill --json` succeeded; native catalog listing identified version `0.7.0` with the Git marketplace source `https://github.com/hufan000000/performance_skill.git`.
- Codex installation: `codex plugin add heterogeneous-optimize@heterogeneous-optimize-marketplace --json` succeeded. A subsequent native listing reported `installed: true` and `enabled: true`. Installed shared skill files match the published content after normalizing Git checkout line endings.
- Desktop activation: restart the desktop app and start a new chat to use the installed skill. The terminal test does not establish successful model invocation or a clicked interface installation.
- Workspace-admin GitHub import interface: not exercised in this session; requires workspace admin access and user GitHub authorization. The UI flow is based on official documentation.
- Claude Code native installation: not exercised; the Claude CLI is not installed in the authoring environment.
- CPU/GPU optimization results: no new hardware measurements are claimed by this release.

A public GitHub repository is a distribution source, not automatic publication to the universal Plugins Directory. Marketplace import and plugin installation are distinct steps. Client version, workspace policy, permissions, and activation can affect availability.

## Version 0.8.0 update

Added compact-field guidance and synchronized both plugin versions. Packaging checks apply to this revision. The native installation results above describe version 0.7.0; they do not prove activation of version 0.8.0.
