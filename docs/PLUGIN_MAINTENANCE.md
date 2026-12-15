# CS Navigator Plugin Maintenance

> **CS Navigator Community 0.22.0 — One Click:** [download complete plugin](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-community.zip) · [download curator Skill](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-skill.zip). Stable download aliases and simplified onboarding; skills-only submission package prepared, directory approval unverified. Private Web 0.21.0 unchanged. [Install / instalação](INSTALL_COMMUNITY_0220.md).


> **Historical Community 0.21.0 — public GitHub download:** the portable six-Skill edition has no private app binding or mandatory MCP. Download the complete plugin or individual curator/specialist Skill ZIPs from [Releases](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0); use only supported installation surfaces. GitHub distribution does not establish OpenAI directory approval or host qualification. The original 0.17.0 Evergreen Core is a separate legacy package; the private Web 0.21.0 remains unchanged. [Installation / instalação](INSTALL_COMMUNITY_0210.md).


> **Web 0.21.0:** private stable-version consolidation with existing identity and Registry app. 0.21.0 installed and read back 4 Dec 2026; beta.9 retained for rollback. The already-open session still read beta.9; fresh-chat activation remains unverified. Host qualification and public distribution remain independent. [0.21.0](CS_WEB_0210.md).


> Historical candidate (not current): **CS Navigator 0.9.2 R3-final**. ZIP SHA-256: `890b4a7f8257021e2dedce10bce0abfa415ca4ebbed44de7966d5b90ca38117b`. Native requalification is still pending; public-directory publication requires OpenAI review, approval, and explicit publication.

**State reviewed 2026-12-04:** legacy Evergreen Core `0.17.0`; personal Web `0.21.0` installed and source verified 2026-12-04; historical `0.20.0-beta.9` rollback verified 2026-11-26 and `0.20.0-beta.10` experiment preserved. Fresh-chat activation and host qualification remain unverified. Public directory approval/publication unverified. See [current state](CS_CURRENT_STATE.md).

[Português do Brasil](PLUGIN_MAINTENANCE.pt-BR.md)

This document is the permanent release/update checklist for CS Navigator distribution. The technical plugin slug remains `cs-navigator`.

## Never confuse these distribution paths

| Path | Does a GitHub change update installed users automatically? | What we must do for a new CS Navigator version |
|---|---|---|
| GitHub marketplace imported into a managed workspace and tracking `main` | **Yes, after marketplace sync** | Merge valid changes, then wait for daily sync or use **Sync now** |
| GitHub marketplace pinned to a release tag/SHA | **No version jump** | Move/update the marketplace source ref deliberately to the new qualified tag/SHA |
| Manually uploaded plugin ZIP in a workspace | **No** | Open the plugin and upload the new version |
| Public OpenAI Plugin Directory | **No for metadata/bundled skill changes** | Upload a new ZIP to the **existing plugin**, pass checks/review, then publish the approved package version |
| Hosted MCP implementation behind an already-published plugin | Eligible server/tool changes may be picked up through OpenAI's MCP scanning flow | Deploy server changes and review/rescan as required; this does not update CS Navigator's bundled Skills/metadata |

## Current CS Navigator rule

The stable 0.17.0 architecture is **skills + read-only remote MCP**; the private Web Labs package binds the existing Registry app without embedding a portable MCP. Historical skills-only packages are not the current architecture. Personal plugin updates are explicit; GitHub sync alone is not proof of an account update.

Therefore, a new CS Navigator release **must not be considered updated in the public OpenAI Plugin Directory merely because GitHub changed**.

For every public plugin release that changes skills, metadata, assets, or package contents:

1. finish repository qualification;
2. freeze the exact source revision;
3. build the production plugin ZIP from that source;
4. verify its SHA-256 and package contents;
5. update `plugins/cs-navigator/plugin.json` version;
6. update the matching `submission/cs-navigator-<version>.json`;
7. create the GitHub release/tag;
8. open the **existing CS Navigator plugin** in the OpenAI plugin submission portal;
9. upload the new ZIP as a new package version — do **not** create a duplicate plugin;
10. resolve automated findings;
11. complete the required review flow;
12. after approval, publish the new package version;
13. verify the public directory shows the intended version;
14. record the public publication/version evidence in the release issue.

Publishing an approved update replaces the previously published package version in the public directory.

## GitHub marketplace release rule

Use two modes deliberately:

### Development / qualification

Track `main` or an explicit candidate branch only in controlled test workspaces.

- Where supported by the host, managed marketplace sync may check for updates; confirm actual schedule and availability before release.
- Use **Sync now** when an immediate refresh is needed.
- If an updated plugin is invalid, ChatGPT retains the last working imported version.

### Stable / production

Prefer a qualified release tag or immutable commit SHA.

Example:

```text
cs-navigator-v0.17.0
```

A tag/SHA is intentionally pinned. It will not move to a later release merely because `main` advances. Update the marketplace source ref only after the new release passes all required gates.

## Release reminder — mandatory

Every CS Navigator release PR must answer all of these before closure:

- [ ] Has the plugin version been updated?
- [ ] Has the exact production ZIP been rebuilt from the qualified source?
- [ ] Does its SHA-256 match the qualified artifact?
- [ ] Has the GitHub release/tag been created?
- [ ] Has the workspace GitHub marketplace source/sync been updated or intentionally left pinned?
- [ ] If CS Navigator is publicly listed, has the **existing public plugin** received the new ZIP?
- [ ] Have OpenAI automated checks/review completed for the public package update?
- [ ] Has the approved package version been published?
- [ ] Has the public directory version been verified after publication?
- [ ] Has evidence of that publication been recorded in the release issue?

## Public-listing claim rule

A GitHub release, a workspace marketplace import, or a successful native QA run **does not by itself prove public Plugin Directory publication**.

Only claim “available in the public OpenAI Plugin Directory” after verifying the published plugin in the OpenAI portal/directory.

## Authoritative product references

- OpenAI Help: Plugins in ChatGPT
- OpenAI Help: Importing and syncing plugin marketplaces from GitHub
- OpenAI Developers: Upload and submit your plugin

Re-check the official documentation before every public release because platform behavior can change.

Independent community project. Not affiliated with or endorsed by OpenAI.
