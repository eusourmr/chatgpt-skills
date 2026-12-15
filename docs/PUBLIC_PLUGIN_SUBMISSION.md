# Public OpenAI Plugin Directory — CS Navigator

> **CS Navigator Community 0.22.0 — One Click:** [download complete plugin](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-community.zip) · [download curator Skill](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-skill.zip). Stable download aliases and simplified onboarding; skills-only submission package prepared, directory approval unverified. Private Web 0.21.0 unchanged. [Install / instalação](INSTALL_COMMUNITY_0220.md).


> **Historical Community 0.21.0 — public GitHub download:** the portable six-Skill edition has no private app binding or mandatory MCP. Download the complete plugin or individual curator/specialist Skill ZIPs from [Releases](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0); use only supported installation surfaces. GitHub distribution does not establish OpenAI directory approval or host qualification. The original 0.17.0 Evergreen Core is a separate legacy package; the private Web 0.21.0 remains unchanged. [Installation / instalação](INSTALL_COMMUNITY_0210.md).


> **Web 0.21.0:** private stable-version consolidation with existing identity and Registry app. 0.21.0 installed and read back 4 Dec 2026; beta.9 retained for rollback. The already-open session still read beta.9; fresh-chat activation remains unverified. Host qualification and public distribution remain independent. [0.21.0](CS_WEB_0210.md).


## GitHub release versus Plugin Directory

**State reviewed 2026-12-04:** legacy Evergreen Core `0.17.0`; personal Web `0.21.0` installed and source verified 2026-12-04; historical `0.20.0-beta.9` rollback verified 2026-11-26 and `0.20.0-beta.10` experiment preserved. Fresh-chat activation and host qualification remain unverified. Public directory approval/publication unverified. See [current state](CS_CURRENT_STATE.md). The earlier 0.15.0 private record and portal findings below are historical. A separate private 0.17.0 record was observed; neither that nor the current Web Labs proves a public directory listing.

## Historical portal state (last recorded observation; not rechecked on 4 Dec)

Observed in the OpenAI Platform plugin portal on **2026-10-11**:

- plugin: **CS Navigator**
- portal draft: **0.15.0**
- publication: **Not published**
- review status: **Needs attention**

Findings shown by the portal at that observation:

1. **Support URL is required.**
2. **OpenAI is not accepting more skills-only submissions at this time.**
3. **medical-appointment-prep is outside the currently supported skill ecosystem because it is a healthcare/medical workflow that may involve health information.**

These findings are treated as product constraints, not text to work around.

## 0.17.0 response (incorporating 0.16.0 architecture)

**CS Navigator 0.17.0 — Learning & Academic Mastery** includes the Evergreen Core & Live Registry architecture designed in 0.16.0. The 0.16.0 line is historical, not an independently published public plugin.

### Addressed in source

- `supportURL` added to plugin metadata.
- public support page added at `docs/SUPPORT.md`.
- `medical-appointment-prep` excluded from public distribution.
- `caregiver-coordinator` also excluded conservatively because it may involve health information.
- plugin reduced to a stable Evergreen Core.
- read-only Registry MCP implemented under `mcp/cs-registry-server/`.
- GitHub-backed public registry generated at `registry/public-capabilities-v1.json`.
- arbitrary GitHub files are not fetched or executed as remote instructions.

### Why MCP

The historical portal observation reported that it did not accept additional skills-only submissions; verify the current portal before submitting. The 0.17.0 public distribution target is a **skills + remote MCP** plugin rather than another larger skills-only ZIP.

After an MCP-backed plugin is published, compatible MCP-server/data updates can evolve independently, while bundled skill or metadata changes still require a new plugin ZIP.

## Stable public core

The 0.17.0 intended distributed core contains:

- `cs-navigator`
- `personal-curator`
- `simple-mode`
- `capability-preferences`
- `proof-of-progress`
- `information-expiry-guard`

Domain-specific capability metadata lives in the GitHub-backed registry instead of being bundled wholesale into the plugin.

## Registry MCP

Read-only tools:

- `search_capabilities`
- `get_capability`
- `get_evidence`
- `registry_status`

The MCP does not expose write tools.

The registry is treated as bounded metadata/evidence. Repository presence does not imply tested, qualified, safe, or recommended.

## Remaining external gates (reconciled 2026-12-04)

The remote Registry endpoint `https://chatgpt-skills.onrender.com/mcp` was deployed and smoke-tested in MCP Inspector for 0.17.0; connected status was rechecked on 4 Dec with 61 distributable metadata entries and a verified snapshot commit/blob. See [current state](CS_CURRENT_STATE.md) and the original [submission record](../submission/cs-navigator-0.17.0.json). The original publication commit remains unknown. Do not treat deployment as directory review.

1. Verify the current portal requirements, domain verification and exact submission state.
2. Freeze the exact submission artifact and complete applicable native semantic/permission tests and independent review; F3.1/CUR08 and PC-04 remain pending.
3. Select a qualified release for submission; the private Web 0.21.0 installation is not a qualified public submission artifact.
4. Update the existing plugin only after explicit release decision, complete review, publish only if approved, and verify actual directory state.

No new portal inspection, upload, approval or public release was performed on 4 Dec. Preserve historical findings and exclusions.

## Listing identity

```text
Display name: CS Navigator
Technical slug: cs-navigator
Developer: RICARDO MOREIRA DA ROCHA
Category: Productivity
Short description: Evergreen capability curator
Website: https://github.com/eusourmr/chatgpt-skills
Support: https://github.com/eusourmr/chatgpt-skills/blob/main/docs/SUPPORT.md
Privacy: https://github.com/eusourmr/chatgpt-skills/blob/main/docs/PRIVACY.md
Terms: https://github.com/eusourmr/chatgpt-skills/blob/main/docs/TERMS.md
```

## Claim boundaries

Do not claim:

- cross-chat/global curator persistence unless the host explicitly provides it;
- automatic execution in every conversation;
- that arbitrary GitHub content becomes executable;
- that registry presence equals testing or recommendation;
- healthcare capability availability while those workflows remain out of scope;
- public OpenAI approval/publication before the portal confirms it.

Independent community project. Not affiliated with or endorsed by OpenAI.
