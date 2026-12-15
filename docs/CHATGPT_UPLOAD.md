# ChatGPT ZIP Upload / Export Path

> **CS Navigator Community 0.22.0 — One Click:** [download complete plugin](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-community.zip) · [download curator Skill](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-skill.zip). Stable download aliases and simplified onboarding; skills-only submission package prepared, directory approval unverified. Private Web 0.21.0 unchanged. [Install / instalação](INSTALL_COMMUNITY_0220.md).


> **Historical Community 0.21.0 — public GitHub download:** the portable six-Skill edition has no private app binding or mandatory MCP. Download the complete plugin or individual curator/specialist Skill ZIPs from [Releases](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0); use only supported installation surfaces. GitHub distribution does not establish OpenAI directory approval or host qualification. The original 0.17.0 Evergreen Core is a separate legacy package; the private Web 0.21.0 remains unchanged. [Installation / instalação](INSTALL_COMMUNITY_0210.md).


> **Web 0.21.0:** private stable-version consolidation with existing identity and Registry app. 0.21.0 installed and read back 4 Dec 2026; beta.9 retained for rollback. The already-open session still read beta.9; fresh-chat activation remains unverified. Host qualification and public distribution remain independent. [0.21.0](CS_WEB_0210.md).


The preferred CS Navigator distribution paths are:

1. **public OpenAI Plugin Directory**, when the plugin is publicly published;
2. **GitHub-managed plugin marketplace** for compatible managed workspaces;
3. **ZIP upload/export** as a compatibility, qualification, or controlled-workspace path.

See [Getting Started](GETTING_STARTED.md) for the canonical user guide.

## Current release and qualification boundary

**State reviewed 2026-12-04:** legacy Evergreen Core `0.17.0`; personal Web `0.21.0` installed and source verified 2026-12-04; historical `0.20.0-beta.9` rollback verified 2026-11-26 and `0.20.0-beta.10` experiment preserved. Fresh-chat activation and host qualification remain unverified. Public directory approval/publication unverified. See [current state](CS_CURRENT_STATE.md).

For the personal Web Labs update, use the verified package and existing private plugin identity, not a CLI export of one Skill. Use 0.21.0 for the private Web track; the beta.10 experiment is historical and not a production submission artifact.

## Historical qualified 0.9.0 artifact

**CS Navigator 0.9.0 R2** was a qualified historical package; its hash is retained solely for historical verification.

Exact ZIP SHA-256:

```text
3379f932301b707fcf935f8f4f6f45bdea10d3e7277daced2849f93c3f824cce
```

Public-directory availability is separate: the package must still pass OpenAI review and be explicitly published before users can find it in public search.

## CLI export path

The CLI can prepare deterministic ChatGPT-oriented ZIP exports:

```bash
npx chatgpt-skills install --skill cs-navigator --tool chatgpt-web --yes
```

For another bundled skill:

```bash
npx chatgpt-skills install --skill regenerative-language-bridge --tool chatgpt-web --yes
```

CS records readable exported files and the package hash so `chatgpt-skills doctor` can detect local corruption.

## Manually uploaded workspace plugin

Where ChatGPT exposes plugin ZIP upload:

1. go to the workspace plugin administration surface;
2. upload the complete plugin ZIP;
3. test the exact uploaded version;
4. for a later manually uploaded version, use the product's **Upload new version** action when available.

A manually uploaded workspace plugin does not update merely because GitHub changed.

## Public Plugin Directory is different

For a public CS Navigator plugin, bundled skill/metadata changes require a **new ZIP package version** in the existing public plugin, applicable checks/review, and publication of the approved update.

GitHub repository changes alone do not update the public directory package.

See [Plugin Maintenance](PLUGIN_MAINTENANCE.md).

## Qualification artifacts

Qualification identities such as `cs-navigator-v075-qa` are test-only identities. They exist to avoid stale package/cache reuse during native qualification.

Do not present a qualification artifact as the production CS Navigator plugin.

## Integrity boundary

Deterministic ZIP/hash verification proves artifact integrity for the bytes that were built. It does **not** prove:

- public OpenAI approval;
- availability on every plan/region/workspace;
- successful installation;
- native ChatGPT behavior;
- universal safety.

Those claims require their own evidence.

Independent community project. Not affiliated with or endorsed by OpenAI.
