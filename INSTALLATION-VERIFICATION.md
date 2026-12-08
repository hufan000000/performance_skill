# Installation Verification

Verification date: 2026-12-07. Plugin version: 0.7.0.

## Scope

The repository contains a native Codex marketplace and a Claude-compatible marketplace, both referencing the shared root plugin. The README documents the supported GitHub import interface for workspace administrators and a registration-plus-directory flow for personal/local clients.

## Checks

- Local packaging: JSON manifests/catalogs, source paths, shared skill metadata, local links, and English documentation are checked by `scripts/validate_plugin.py`.
- Codex GitHub source discovery and installation: pending publication and native-client checks.
- Workspace-admin GitHub import interface: not exercised in this session; requires workspace admin access and user GitHub authorization. The UI flow is based on official documentation.
- Claude Code native installation: not exercised; the Claude CLI is not installed in the authoring environment.
- CPU/GPU optimization results: no new hardware measurements are claimed by this release.

A public GitHub repository is a distribution source, not automatic publication to the universal Plugins Directory. Marketplace import and plugin installation are distinct steps. Client version, workspace policy, permissions, and activation can affect availability.
