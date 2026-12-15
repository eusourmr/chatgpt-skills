# Releasing ChatGPT Skills

> **CS Navigator Community 0.22.0 — One Click:** [download complete plugin](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-community.zip) · [download curator Skill](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-skill.zip). Stable download aliases and simplified onboarding; skills-only submission package prepared, directory approval unverified. Private Web 0.21.0 unchanged. [Install / instalação](docs/INSTALL_COMMUNITY_0220.md).


> **Historical Community 0.21.0 — public GitHub download:** the portable six-Skill edition has no private app binding or mandatory MCP. Download the complete plugin or individual curator/specialist Skill ZIPs from [Releases](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0); use only supported installation surfaces. GitHub distribution does not establish OpenAI directory approval or host qualification. The original 0.17.0 Evergreen Core is a separate legacy package; the private Web 0.21.0 remains unchanged. [Installation / instalação](docs/INSTALL_COMMUNITY_0210.md).


> **Web 0.21.0:** private stable-version consolidation with existing identity and Registry app. 0.21.0 installed and read back 4 Dec 2026; beta.9 retained for rollback. The already-open session still read beta.9; fresh-chat activation remains unverified. Host qualification and public distribution remain independent. [0.21.0](docs/CS_WEB_0210.md).


This repository has **two independent release lines**:

1. the `chatgpt-skills` CLI/npm package;
2. the **CS Navigator plugin**.

Never infer one version from the other.

Current reference point (2026-12-04):

- CLI/npm: `0.4.0` (independent version line);
- GitHub CS Navigator release: `0.17.0 — Learning & Academic Mastery`;
- historical private `0.17.0` record; active personal Web `0.21.0`, installed and source-verified 2026-12-04; historical `0.20.0-beta.9` installed and verified 2026-11-26;
- historical isolated Web Labs `0.20.0-beta.10` candidate merged, four CI workflows passed, not installed or host-qualified;
- read-only registry MCP: `https://chatgpt-skills.onrender.com/mcp`, four tools smoke-tested in MCP Inspector, live status rechecked 4 Dec (61 entries, pinned snapshot; original publication commit unknown);
- OpenAI public Plugin Directory: **approval/publication unverified in this review**;
- remaining release gate: qualify real plugin behavior inside ChatGPT, complete review prerequisites and obtain directory approval.

See [current state](docs/CS_CURRENT_STATE.md). The older 0.7.x release instructions and evidence remain historical; never treat old qualification as evidence for 0.17.0.

For the permanent plugin update checklist, read [docs/PLUGIN_MAINTENANCE.md](docs/PLUGIN_MAINTENANCE.md).

## CLI/npm release

The CLI uses npm Trusted Publishing through GitHub Actions.

For a subsequent CLI release:

1. update `package.json`;
2. update `CHANGELOG.md`;
3. run `npm run validate`;
4. run `npm run pack:check`;
5. review the packed file list;
6. merge the release PR to `main`;
7. create a tag matching the CLI package version;
8. let the trusted-publishing workflow publish;
9. verify the npm version and CLI smoke test.

### npm safety rules

- never store a long-lived npm write token in the repository;
- never publish from an unreviewed branch;
- never reuse a published version;
- keep npm 2FA enabled;
- treat a failed package/CLI smoke test as a release blocker.

## CS Navigator plugin release

Plugin releases are separate from npm releases.

Before changing the stable plugin version:

1. complete deterministic repository gates;
2. complete native ChatGPT qualification for the exact candidate;
3. freeze the qualified source revision;
4. promote the exact qualified behavior into canonical plugin bytes;
5. renew all byte/version-bound evidence;
6. update `plugins/cs-navigator/plugin.json`;
7. create/update `submission/cs-navigator-<version>.json`;
8. run final repository validation;
9. build the production plugin ZIP from the exact merged release source;
10. verify the ZIP SHA-256 against the qualified production payload;
11. create the plugin release tag and GitHub release;
12. verify release assets.

## Distribution follow-through is part of the release

A GitHub release alone is **not** the end of the plugin release.

### Managed GitHub marketplace

- if a controlled workspace tracks `main`, request **Sync now** or wait for daily sync;
- if it is pinned to a tag/SHA, deliberately advance the ref only after qualification;
- verify the imported plugin version.

### Public OpenAI Plugin Directory

If CS Navigator is publicly published, skill/metadata/package changes require updating the **existing public plugin**:

1. upload the new complete ZIP as a new package version;
2. resolve automated findings;
3. complete the required review;
4. after approval, publish the package version;
5. verify the public directory displays the intended version;
6. record publication evidence in the release issue.

Do not assume GitHub sync updates the public directory.

## Release closure checklist

Do not close a CS Navigator release issue until:

- [ ] native qualification passed;
- [ ] canonical bytes match the qualified candidate;
- [ ] evidence was rebound to those bytes;
- [ ] final CI passed;
- [ ] GitHub tag/release and SHA-256 are recorded;
- [ ] managed-workspace marketplace state is known;
- [ ] public Plugin Directory state is known;
- [ ] if publicly published, the new package version was reviewed/published and verified;
- [ ] documentation/version references are updated in EN and PT-BR;
- [ ] the next-version docs do not claim unreleased behavior as stable.

Independent community project. Not affiliated with or endorsed by OpenAI.
