# Super Skills

![Licence: MIT](https://img.shields.io/badge/licence-MIT-green) ![Release](https://img.shields.io/github/v/release/arpitexplores/super-skills)

**One skill. Complete workflows. Practical guidance across your projects.**

Super Skills is an open source Agent Skill for AI coding, product development, design, AI search visibility, marketing and business operations. Install it once rather than managing separate skills for every task.

Describe what you want to accomplish. Super Skills is designed to select the relevant complete workflow and apply its instructions to your project, from planning and research through implementation, testing and optimisation.

## What you can do

- Estimate client work, check retainer capacity and forecast cost to complete.
- Compare business options, model cash flow and find the point where a decision changes.
- Plan a social calendar, prepare creative assets and check scheduling coverage.
- Build websites, SaaS products, full stack applications and reliable APIs.
- Plan products, validate ideas and design user experiences.
- Develop AI applications, agents, RAG systems and data pipelines.
- Plan and write websites that combine education, services and sales. Review the wording against your voice, evidence and reader needs.
- Improve SEO, AEO, marketing campaigns and growth strategies.
- Review security, accessibility, performance and release readiness.
- Manage cloud infrastructure, costs, creative production and automation.

The core skill works with the tools your agent already has. No additional skills, subscriptions or connected accounts are required to use the included guidance. Optional integrations depend on the task and your available tools.

[Install](#installation) · [Example requests](#example-requests) · [Updates and rollback](#updates-and-rollback) · [Workflow catalogue](CATALOGUE.md) · [Release history](CHANGELOG.md)

## Get started

Ask your AI agent:

> Install Super Skills from https://github.com/arpitexplores/super-skills using the latest stable release. Confirm its exact tag and commit, verify the complete package and my agent's skills directory, and ask before installing or replacing anything. Install the complete folder as super-skills and verify discovery in a fresh session. Do not install additional tools or remove other skills.

The core skill needs no extra dependencies or connected accounts. Python and Git are optional maintenance tools.

## Example requests

- Audit my website's technical SEO and AI search visibility without changing files.
- Create a reusable design system for my SaaS dashboard.
- Plan a full-stack feature across the UI, API and database.
- Review my application's authentication and security.
- Review how we handle a deletion request across our app, suppliers and backups.
- Check whether our support team can recover access during an email outage.
- Prepare a marketing launch plan with measurable goals.
- Design a reliable automation with retries and approval gates.

Describe the outcome naturally, or explicitly select the skill when your agent supports it. Browse the [full workflow catalogue](CATALOGUE.md).

## Installation

These instructions cover local installations of Super Skills for Codex, Antigravity and Claude Code.

Download the [latest stable release](https://github.com/arpitexplores/super-skills/releases/latest) for the recommended installation. Keep the complete folder together, named `super-skills`. The steps below explain how to verify and register it with your agent.

| Agent | User level | Project level |
| --- | --- | --- |
| Codex | `~/.agents/skills/super-skills/` | `.agents/skills/super-skills/` |
| Antigravity | `~/.gemini/config/skills/super-skills/` | `.agents/skills/super-skills/` |
| Claude Code | `~/.claude/skills/super-skills/` | `.claude/skills/super-skills/` |

See the official [Codex](https://developers.openai.com/codex/skills/), [Antigravity](https://antigravity.google/docs/skills/) and [Claude Code](https://code.claude.com/docs/en/skills) instructions. Verify the actual client, configured directories, OS home path and reload requirements. User-level installation is suitable for shared use. For project-level use, open the containing project as the active workspace.

The Google entry above is for Antigravity. [Gemini CLI](https://geminicli.com/docs/cli/skills/) can also discover the Codex `.agents/skills/` locations. Check for an existing copy before registering another.

### Install from ZIP

1. Choose a stable release tag and confirm its exact commit.
2. Download its source ZIP and extract it in a fresh folder.
3. Review the contents, manifest and complete workflow files. If Python 3.9+ is available, run `python3 -B scripts/validate_super_skills.py --json` from the extracted folder. Stop on mismatch. The manifest checks consistency, not publisher identity.
4. Check existing registrations. With approval, copy the entire folder into the chosen discovery location under the name `super-skills`. Do not merge or overwrite existing folders.
5. Start a fresh session and test natural selection and explicit invocation.

### Git installation

For the optional updater, use a new checkout of the official public repository. Fetch public main and the approved stable tag. Verify the exact peeled tag commit is on public main and set the new local main to that commit. Validate before registering one folder or approved directory link.

### Claude Code in a local terminal

1. Follow the ZIP or Git steps above. Choose **one** Claude Code location from the table. Place `SKILL.md`, `prompts/`, `references/`, `scripts/` and all other release files directly inside `super-skills/`. Keep hidden files and avoid an extra versioned subfolder. No plugin or changes to `CLAUDE.md` are needed.
2. Start Claude Code in your project and check that `super-skills` appears in `/skills`. If the wrong version loads, check for a same-named personal or managed skill before changing anything.
3. In a fresh session, try “Review the risks of launching a booking website. Give me a checklist only. Do not change anything.” Check which workflow file Claude read. In a separate session, try `/super-skills Review the launch risks for a booking website without making changes.` This checks direct invocation separately from automatic selection.

These steps cover local Claude Code. A personal folder on your machine does not carry over to cloud sessions. See [Anthropic’s guidance on skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load).

## Compatibility and troubleshooting

Super Skills uses the portable Agent Skills format. Discovery and sampled workflow selection were tested in Codex for v2.1.0. Earlier releases included sampled Antigravity discovery and routing checks. The Claude Code instructions follow Anthropic’s documentation. Runtime behaviour in Claude Code and Gemini CLI remains unverified. Client support, available tools and selection behaviour can vary. See the [release notes](https://github.com/arpitexplores/super-skills/releases) for version-specific compatibility details.

After installation, start a fresh chat and describe your task in your own words. Leave your agent’s settings as they are. Your agent decides whether to open Super Skills. Once opened, Super Skills chooses the relevant workflow. You don't need to know a workflow number.

If your agent skips the skill, check the active skills directory and any competing project instructions. You can also select the skill directly and describe the same task. For example, in Codex try `$super-skills Review the risks of launching my booking website.` In Antigravity, use `/super-skills` where supported.

<details>
<summary>Optional checks for automatic selection in Codex</summary>

A listing confirms discovery. To verify automatic selection, try a fresh request without naming the skill. Inspect the session’s file reads for the intended installation and the complete workflow. For the booking website example, look for `9.1-production-launch-readiness-and-deployment.md` under `prompts/09-deployment-client-handover/`. A correct answer alone cannot confirm that Super Skills ran.

If a relevant request skips the skill, run `codex features list` from the project directory. On CLI 0.177.1, `omit_skill_descriptions` was enabled by default. If the flag exists and is enabled, try `codex --disable omit_skill_descriptions` for one CLI session. This leaves saved settings unchanged.

To compare Desktop and CLI in a [trusted project](https://developers.openai.com/codex/config-basic/), you can test the same setting in that project's `.codex/config.toml` with the owner's agreement. Use the existing `[features]` table or create it once.

```toml
[features]
omit_skill_descriptions = false
```

Start a fresh chat in that folder. Repeat a typical request without naming the skill, verify the workflow read, then try an unrelated request. This setting exposes descriptions for **all** available skills and can use more context. Clients may shorten descriptions or still skip a match. It does not force activation. Restore the previous value or remove the added setting to undo the change. If the flag is absent, check your client's [skill documentation](https://developers.openai.com/codex/skills/) before changing anything.

</details>

### Upgrading from standalone skills

The complete workflows are included in one package; earlier standalone skills are not required. If migrating from an older installation, check any additional tools or integrations you rely on before retiring it. Keep a verified recovery copy and obtain separate approval before removing older or unrelated skills. See the [v2.0.0 release history](https://github.com/arpitexplores/super-skills/releases/tag/v2.0.0) for consolidation details.

## Updates and rollback

An explicit request to update covers the verified release and its bundled workflow changes. A request to check for updates is read-only. For Git installations, the optional updater needs Git and Python 3.9+. It defaults to a local check and never updates automatically. Use `--preview` to review changes without replacing anything. Use `--apply` with the verified tag and commit when the user asks to update. See the [update policy](references/update-policy.md) for the verification steps, refusal cases and rollback.

Git installations on v2.5.0 use a validator that accepts exactly 53 workflows. For an authorised upgrade to v2.6.0, verify and apply v2.5.1 first, then verify and apply v2.6.0. Check each tag and commit separately. This intermediate update keeps the same workflows. See the [Git upgrade steps](references/update-policy.md#crossing-the-53-workflow-limit). Copied installations can go directly to the verified target.

For ZIP or copied installations, verify a staged replacement first and preserve the prior complete folder outside discovery. If an update fails, stop and preserve both versions. With separate rollback approval, restore the complete prior folder and verify integrity and discovery again. Never merge versions or discard user modifications.

Keep the package directory clean. Git-ignored files are not part of a release; unexpected local files still cause integrity checks to refuse operation.

## Contributing and security

Report reproducible workflow or routing issues with the agent version, request, expected workflow, actual selection, evidence and limitations. Propose focused improvements with a testable acceptance case. Keep one discoverable skill, independent complete workflows, intent-based routing and existing approval boundaries. Avoid bulk imports or unrelated rewrites. Use plain British English where practical.

Contribute only material you can redistribute under MIT or disclose its third-party terms and required notices. Do not submit proprietary client data, credentials or unreviewed executables. Run the read-only validator and offline tests where authorised. Maintainers must regenerate the manifest and affected pins. A passing source check does not prove agent behaviour.

For security issues, use private repository security reporting if enabled or a verified private maintainer channel. Include the affected version, impact and safe reproduction. Never publish confidential data or exploit details. Review scripts, external sources and permissions before use. The skill provides guidance, not privileged access, and does not install dependencies or send data automatically.

## Licence and acknowledgements

Super Skills is released under the [MIT licence](LICENSE). The maintainer has confirmed redistribution rights or necessary permissions for the included workflow and supporting texts, including those developed using supplied research guides. This confirmation is not independent legal certification.

The package contains original workflow texts, coordinator, supporting guidance and standard-library Python helpers, not historical standalone repositories, third-party modules, scripts, design datasets, assets, fonts, models or provider SDKs.

The [optional source register](references/specialist-sources.json) contains research references, not dependencies or grants of rights. Check source-specific licences, attribution, provider terms and asset rights before separate installation or reuse. Retain exact upstream copyright and licence notices for any incorporated material; acknowledgements are not a substitute.

Research influences include [MarketingSkills](https://github.com/coreyhaines31/marketingskills), [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [Hallmark](https://github.com/Nutlope/hallmark), [W3C accessibility guidance](https://www.w3.org/WAI/), [MDN](https://developer.mozilla.org/) and [GOV.UK Design System](https://design-system.service.gov.uk/). These acknowledgements do not imply endorsement or bundled content. Product and platform names belong to their respective owners.
