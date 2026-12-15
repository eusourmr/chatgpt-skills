# GitHub distribution — CS Navigator

> **CS Navigator Community 0.22.0 — One Click:** [download complete plugin](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-community.zip) · [download curator Skill](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-skill.zip). Stable download aliases and simplified onboarding; skills-only submission package prepared, directory approval unverified. Private Web 0.21.0 unchanged. [Install / instalação](INSTALL_COMMUNITY_0220.md).


> **Historical Community 0.21.0 — public GitHub download:** the portable six-Skill edition has no private app binding or mandatory MCP. Download the complete plugin or individual curator/specialist Skill ZIPs from [Releases](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0); use only supported installation surfaces. GitHub distribution does not establish OpenAI directory approval or host qualification. The original 0.17.0 Evergreen Core is a separate legacy package; the private Web 0.21.0 remains unchanged. [Installation / instalação](INSTALL_COMMUNITY_0210.md).


> **Web 0.21.0:** private stable-version consolidation with existing identity and Registry app. 0.21.0 installed and read back 4 Dec 2026; beta.9 retained for rollback. The already-open session still read beta.9; fresh-chat activation remains unverified. Host qualification and public distribution remain independent. [0.21.0](CS_WEB_0210.md).


GitHub marketplace import is the managed-workspace distribution path for **CS Navigator**. It is separate from OpenAI's universal public plugin directory.

For ordinary users, see [Getting Started](GETTING_STARTED.md).

## Current release

**State reviewed 2026-12-04:** legacy Evergreen Core `0.17.0`; personal Web `0.21.0` installed and source verified 2026-12-04; historical `0.20.0-beta.9` rollback verified 2026-11-26 and `0.20.0-beta.10` experiment preserved. Fresh-chat activation and host qualification remain unverified. Public directory approval/publication unverified. See [current state](CS_CURRENT_STATE.md).

## Historical 0.9.0 package checkpoint (not current)

- public name: **CS Navigator**
- technical slug: `cs-navigator`
- version: **0.9.0**
- qualified package: **R2**
- exact ZIP SHA-256: `3379f932301b707fcf935f8f4f6f45bdea10d3e7277daced2849f93c3f824cce`
- 0.7.5: absorbed internal foundation
- 0.8: absorbed into 0.9
- CLI/npm: independent line, currently 0.4.0

## Architecture

```text
GitHub repository
  -> .agents/plugins/marketplace.json
  -> plugins/cs-navigator/plugin.json
  -> plugins/cs-navigator/skills/*
  -> managed ChatGPT workspace marketplace
```

The 0.17.0 Evergreen Core uses skills plus a deployed read-only Registry MCP for metadata discovery; native answers can operate without it. Web Labs uses a separate private app binding. Do not confuse marketplace sync with personal Web Labs installation.

## Import in a managed ChatGPT workspace

For a workspace administrator:

1. Open **Workspace settings → Plugins**.
2. Open **Marketplaces** or **Import marketplace**.
3. Use:
   - Repository: `https://github.com/eusourmr/chatgpt-skills`
   - Path: leave empty
4. Choose the source ref deliberately:
   - the stable `cs-navigator-v0.17.0` release tag for production, subject to host support and qualification;
   - a full commit SHA for exact immutability;
   - `main` only when you intentionally want current development.
5. Import the marketplace.
6. Open **CS Navigator** and choose the installation policy for the workspace.

## Updates

A GitHub marketplace can be synchronized by the workspace. When available:

```text
Workspace settings → Plugins → Marketplaces → <marketplace> → Sync now
```

A workspace pinned to a tag or SHA does not move automatically to a later release.

## Important: GitHub is not the public directory

GitHub distribution is for repository/managed-workspace use.

Publishing publicly requires the OpenAI submission portal, review, approval, and an explicit **Publish plugin** action. See [Public Plugin Submission](PUBLIC_PLUGIN_SUBMISSION.md).

## Local and Codex use

Technical users can also work from the repository/CLI. Prefer immutable release refs for controlled deployments.

```bash
npx chatgpt-skills install
npx chatgpt-skills inspect cs-navigator
npx chatgpt-skills doctor
```

## Trust boundary

Trust is tied to exact bytes. If plugin or skill bytes change, older qualification evidence must not be silently inherited.

Independent community project. Not affiliated with or endorsed by OpenAI.
