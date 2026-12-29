# Super Skills – 55 Workflows for AI Coding Agents

![Super Skills brings 55 workflows to OpenAI Codex, Claude Code and Google Antigravity](https://github.com/arpitexplores/super-skills/releases/download/v3.5.0/super-skills.png)

[![Latest release](https://img.shields.io/github/v/release/arpitexplores/super-skills?label=release&color=1677a0)](https://github.com/arpitexplores/super-skills/releases/latest) [![55 workflows](https://img.shields.io/badge/workflows-55-087e8b)](CATALOGUE.md) [![MIT licence](https://img.shields.io/badge/licence-MIT-985609)](LICENSE)

Super Skills is an open-source Agent Skill that gives **OpenAI Codex, Claude Code and Google Antigravity** [55 workflows across 12 categories](CATALOGUE.md). Tell your agent what you want, what matters and where to stop. You can ask for a plan, a finished piece of work or a check of the result.

> Check why customers can book twice. Keep valid repeat visits working. Explain the fix and how to test it before changing any code.

[Get started](#get-started) · [Installation](#installation) · [Example requests](#example-requests) · [FAQs](#frequently-asked-questions) · [Compatibility](#compatibility-and-troubleshooting) · [Updates and rollback](#updates-and-rollback)

## Get started

Already installed? [Try a request](#try-a-request) in a fresh chat.

Install Super Skills once to get all 55 workflows. You can add 21 task shortcuts during setup if your agent can read neighbouring folders and Python 3.9 or later is available. The single folder works without Python or Git.

**To install**, paste this into your agent.

> Install Super Skills from https://github.com/arpitexplores/super-skills using the latest stable release. Check for existing or shared copies first. Verify the official tag and commit. For the download with shortcuts, check the ZIP against the published SHA-256 before extracting it. Verify the package before running any scripts. Follow the release's installation guide. Include shortcuts if compatible with a new installation. Keep any existing layout. Show me the location and ask before installing or switching layouts. Verify the result and tell me how to try it in a fresh chat. Leave other skills and settings alone. Do not install extra tools.

The included guidance needs no extra skills, subscriptions or connected accounts. Optional integrations depend on your tools and permissions.

### Try a request

Open a fresh chat. Ask in your own words. If the agent misses the workflow, start the request with the skill name. This works with or without shortcuts and needs no settings changes.

| Client | Example |
| --- | --- |
| Codex | `$super-skills Review our launch evidence. Advice only.` |
| Claude Code or Antigravity App | `/super-skills Review our launch evidence. Advice only.` |

For example, a request to browse past designs may go unrecognised. In Codex try this directly.

> $super-skills Show me the visual styles we’ve used for past posters in this project. Exclude rejected drafts. Keep it local.

Ask which version and workflow the agent used. See [how to check](#compatibility-and-troubleshooting).

For an informal request, a few words about the result can help. “Can we afford to hire?” and “Can I share this with the client?” need different checks even with the same spreadsheet. On follow-ups, say what changed and what to keep. For example, “Try another style, keep the approved price and leave it unpublished.”

## What you can do

| Task | Examples |
| --- | --- |
| [Client work](CATALOGUE.md#01-client-engagement-and-commercial) and [product planning](CATALOGUE.md#02-product-planning-and-architecture) | Scope client work, estimate costs, check retainer capacity and forecast cash flow. |
| [UI/UX design](CATALOGUE.md#03-ui-ux-and-design) and [engineering](CATALOGUE.md#04-engineering-and-ai-agents) | Validate a product idea, design a UI, build a full-stack app or connect APIs, AI agents and data pipelines. |
| [Testing](CATALOGUE.md#05-testing-and-quality-assurance) and [release readiness](CATALOGUE.md#09-deployment-and-client-handover) | Check responsive layouts, device compatibility, security, privacy, accessibility, performance and recovery before deployment or client handover. |
| [Content](CATALOGUE.md#06-content-and-documentation) and [SEO](CATALOGUE.md#07-seo-and-search-visibility) | Write website copy, audit technical SEO and review answer engine optimisation (AEO) for AI search. |
| [Marketing](CATALOGUE.md#08-marketing-and-growth) and [creative production](CATALOGUE.md#11-creative-production) | Plan campaigns, write social posts, prepare graphics, direct video edits, mix podcasts and check publishing schedules. |
| [Operations](CATALOGUE.md#10-operations-and-resource-efficiency) and [automation](CATALOGUE.md#12-automation-and-connected-workflows) | Check recovery plans, control cloud costs and automate recurring work across apps. |

[Browse all workflows](CATALOGUE.md) · [Release history](CHANGELOG.md)

## Example requests

### Continue a project

- Pick up from our project notes. Check what was actually completed, keep cancelled work closed and finish the outstanding draft. Do not send it.
- The start date changed for new customers only. Update the proposal and draft an email. Tell me which other items need attention before launch.

See [project continuity and review](references/project-continuity-and-review.md) for examples of conflicting records and interrupted work.

### Plan a product and its costs

- I'm building my first subscription app. Choose a technology stack I can manage and explain what can wait.
- Compare hosting and database plans using live prices. What will I pay before my first customer and when should I upgrade?
- Will my monthly price cover free trials and heavy users? Show me when the business breaks even and when cash could run short.
- We onboard every customer ourselves. When would it pay to automate setup or hire help?
- Estimate what automatic retries could add to our bill before we build them. Would our spending limit hold?
- Build a cash flow forecast and calculate when my business will break even.

### Design, build and automate

- Suggest two interaction improvements for a mobile form. Keep it usable with reduced motion and a slow connection.
- Create a reusable design system for my SaaS dashboard.
- Plan a full-stack feature across the UI, API and database.
- Review my code changes for bugs, security risks and missing tests. Which checks would catch a regression?
- Can we simplify this code without breaking older clients or queued jobs?
- Design a reliable automation with retries and approval gates.
- Check the client proposal, spreadsheet and slides together. Confirm the price, links and visible notes in the final files.
- A cancelled order arrived before its creation notice. How do we recover without sending another parcel?

### Test and protect a service

- Will our website still work in a narrow tablet window with the keyboard open? Test the booking journey.
- Plan our iOS and Android app upgrade checks. What needs a real device?
- Review my application's authentication and security.
- Review how we handle a deletion request across our app, suppliers and backups.
- Check whether our support team can recover access during an email outage.

### Improve search visibility and check results

- Audit my website's technical SEO and AI search visibility without changing files.
- Why do AI answers mention our brand but recommend a competitor? Compare the supplied examples and check the claims against their sources.
- Audit my website's content and recommend improvements for search engines and AI answers.
- Our analytics show fewer purchases than the order system. Reconcile the counts and suggest the smallest test to explain the gap.

### Plan a campaign or write a post

- Prepare a marketing launch plan with measurable goals.
- Draft next month’s posts for both branches. Find relevant local occasions and keep our approved greetings.
- Write three different openings for an Instagram Reel and turn the strongest one into a script in my brand voice.
- Compare our posts by qualified enquiries. What should we change in the next one?
- Plan a campaign we can deliver within our budget and available places. Keep it in draft.

### Create graphics, video and audio

- Design the next poster in a different style. Keep the lettering from our first edition and the date layout from the second. See [working with creative references](references/creative-references.md).
- Check which product views we can reuse. Keep the approved image for reprints and plan a new colour variation.
- Break down the pacing of these reference Reels. Show which details you can verify and suggest an original opening using my footage.
- Show me three [Reel template ideas](references/creative-references.md#reusable-reel-templates) for these clips. Time the reveal to my music and leave the captions editable. Show me the timeline before export.
- Let a hand [reach beyond the photo border](references/creative-references.md#breaking-the-picture-frame) as it picks up a flower. Keep the original timing and a clean version.
- Put the title behind the cyclist. Keep the gaps between the spokes visible and [check the cutout](references/sound-and-picture.md#separating-a-moving-subject) on a different background.
- [Move past the curtain](references/creative-references.md#foreground-reveals) and finish on the approved product view. Show me how to [keep the details consistent](references/sound-and-picture.md#product-continuity-through-a-reveal). Check with me before using any credits.
- [Connect these shots](references/creative-references.md#choosing-transitions-between-shots) so the movement flows. Try my [music](references/sound-and-picture.md#choosing-music-for-a-video) and show me a calmer version too.
- Keep the [photograph in proportion](references/creative-references.md#keeping-a-picture-in-proportion) while the hand crosses its edge. Preserve the same moment when I [replace the clip](references/creative-references.md#adapting-a-template-to-replacement-footage).
- Turn one shot into a [moving collage](references/creative-references.md#moving-collages-and-layered-transitions). Let the picture come together on the beat. Keep the opening and change only the top-right tile.
- Plan a connected carousel. Let the illustration flow between cards and keep each line of text readable on one card.
- Brief a video editor using my footage and the narration I recorded. Show where the picture should change and where to leave space.
- Help me clean up this interview and check the final podcast mix. Keep the recordings local.

Use approved examples from the current project or provide your own. Ask to reuse a layout, borrow one detail or try a new direction. Exact reuse may need the editable original. For later sessions, keep decisions with the project and give the agent access to those records.

Super Skills includes guidance. It has no built-in gallery, background scanner or permanent memory. Media tools and private helper scripts are separate. A finished export depends on available files, tools and permissions. [Choose a creative workflow](CATALOGUE.md#11-creative-production).

## Installation

These instructions cover local installations of Super Skills for Codex, Antigravity and Claude Code.

Use the [latest stable release](https://github.com/arpitexplores/super-skills/releases/latest). Choose one layout per installation.

- **With shortcuts** you get 21 task shortcuts alongside `super-skills`. These give the agent more chances to recognise a request and add more names to its skills list. Each shortcut folder contains one `SKILL.md` file that directs the agent to the matching main folder. All shortcuts share the same 55 workflows. Keep the folders together when updating. Use this option if your client can read neighbouring folders.
- **Without shortcuts** you get just `super-skills`. Choose this for a shorter skills list, a Git installation or a client that restricts access between folders. Existing installations can stay on this layout.

The table shows the main folder for both layouts.

| Agent | User level | Project level |
| --- | --- | --- |
| Codex | `~/.agents/skills/super-skills/` | `.agents/skills/super-skills/` |
| Antigravity | `~/.gemini/config/skills/super-skills/` or shared `~/.agents/skills/super-skills/` | `.agents/skills/super-skills/` |
| Claude Code | `~/.claude/skills/super-skills/` | `.claude/skills/super-skills/` |

**Check for a shared copy before installing.** [Antigravity](https://antigravity.google/docs/skills/) can discover the same user folder as Codex. Its Gemini-specific global folder takes precedence over the shared global folder for the same skill name. If both clients load the shared copy, updating it affects both. In [Claude Code](https://code.claude.com/docs/en/skills), a personal skill can take precedence over a project skill of the same name. Check the active path before replacing anything.

See the official [Codex](https://developers.openai.com/codex/skills/), [Antigravity](https://antigravity.google/docs/skills/) and [Claude Code](https://code.claude.com/docs/en/skills) instructions. Verify the actual client, configured directories, OS home path and reload requirements. User-level installation is suitable for shared use. For project-level use, open the containing project as the active workspace.

The Google entry above is for Antigravity. [Gemini CLI](https://geminicli.com/docs/cli/skills/) can also discover the Codex `.agents/skills/` locations. Check for an existing copy before registering another.

### Install with shortcuts

Download `super-skills-with-shortcuts.zip` from the verified release. **Before extracting it**, compare the file’s SHA-256 (its digital fingerprint) with the one in the release notes. Stop if it is missing or different. Check the archive entries for unsafe paths and links. Extract only into a new, empty staging folder outside your skills directory.

Follow the [verification, preview and installation instructions](references/update-policy.md#installation-and-recovery-with-shortcuts) from that folder. The installer creates the main folder and matching shortcuts in the same skills directory. Keep the recovery folder outside that directory. Never merge a ZIP into your skills directory.

In a fresh chat, try “Can this release go live?” If the agent skips the skill, use the [direct command](#try-a-request). In Codex you can also choose a specific shortcut such as `$assess-launch-readiness-and-deployment-super-skills`. Automatic selection varies with the client and the request. For work where the checks matter, start with the direct command. For example, in Codex try `$super-skills Compare our current and proposed hosting bills. Show which charges would actually change.`

For example, if a request about fingers slipping in an animation misses the video workflow, try `$super-skills Review the grip and release in this animation.` If you installed shortcuts in Codex, you can also use `$create-graphics-and-video-briefs-super-skills`. Check whether the agent saw the entry, read the video workflow and addressed the movement. A useful answer alone cannot confirm automatic selection.

### Install from ZIP

These steps install Super Skills in one folder without shortcuts.

1. Choose a stable release tag and confirm its exact commit.
2. Download its source ZIP and extract it in a fresh folder.
3. Review the contents, manifest and complete workflow files. If Python 3.9+ is available, run `python3 -B scripts/validate_super_skills.py --json` from the extracted folder. Stop on mismatch. The manifest checks consistency, not publisher identity.
4. Check existing registrations. With approval, copy the entire folder into the chosen discovery location under the name `super-skills`. Do not merge or overwrite existing folders.
5. Start a fresh session and test natural selection and explicit invocation.

### Git installation

For the optional updater, use a new checkout of the official public repository. Fetch public main and the approved stable tag. Verify the exact peeled tag commit is on public main and set the new local main to that commit. Validate before registering one folder or approved directory link.

### Claude Code in a local terminal

1. Follow the steps above for your chosen download or Git installation. Choose **one** Claude Code location from the table. Place `SKILL.md`, `prompts/`, `references/`, `scripts/` and all other release files directly inside `super-skills/`. Keep hidden files and avoid an extra versioned subfolder. No plugin or changes to `CLAUDE.md` are needed.
2. Start Claude Code in your project and check that `super-skills` appears in `/skills`. If the wrong version loads, check for a same-named personal or managed skill before changing anything.
3. In a fresh session, try “Review the risks of launching a booking website. Give me a checklist only. Do not change anything.” Check which workflow file Claude read. In a separate session, try `/super-skills Review the launch risks for a booking website without making changes.` This checks direct invocation separately from automatic selection.

These steps cover local Claude Code. A personal folder on your machine does not carry over to cloud sessions. See [Anthropic’s guidance on skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load).

## Frequently asked questions

### What is Super Skills?

Super Skills is an open-source Agent Skill that gives AI coding agents reusable workflows for software development, design, business, marketing and operations.

### Do I need to install all 55 workflows separately?

No. Install Super Skills once. Your agent can select the relevant workflow based on your request.

### Which AI coding agents can I use with Super Skills?

Super Skills includes [local installation instructions](#installation) for OpenAI Codex, Claude Code and Google Antigravity. Available capabilities and automatic skill selection depend on the agent.

### Can I use Super Skills for non-coding tasks?

Yes. It includes workflows for business planning, financial modelling, client proposals, website content, SEO, social media, graphic design and other non-coding tasks.

### Is Super Skills free?

Yes. Super Skills is available under the [MIT licence](LICENSE). AI agents and optional third-party services may have their own costs.

### How is Super Skills different from a prompt library?

Super Skills selects a complete workflow for the requested task, applies relevant project instructions and guides the agent through execution, verification and documentation where appropriate.

### How does Super Skills compare service prices?

It guides your agent to check each provider’s official prices during the comparison, cite dated sources and apply the charges to your workload. If a price needs a private quote or the agent cannot access current information, it should flag the gap and explain how it affects the decision. You decide whether to change plans.

## Compatibility and troubleshooting

For a quick check, ask which copy, version and workflow the agent used. Where available, inspect its file reads for the selected `SKILL.md`, the matching `VERSION` and the complete workflow.

Super Skills uses the [Agent Skills format](https://agentskills.io/specification). Compatible folder layouts do not guarantee that a client will activate the skill. Earlier releases included sampled Antigravity checks. Claude Code and Gemini CLI runtime behaviour remains unverified here. See the [release notes](https://github.com/arpitexplores/super-skills/releases) for version-specific results.

1. **Check discovery.** Confirm the client sees the intended copy. If the version is wrong, check for a same-name skill and the active project root. In the Antigravity App, open the skill entry to inspect its file.
2. **Check automatic selection.** In a fresh session ask “Review the risks of launching my booking website. Advice only.” Look for a complete read of `prompts/09-deployment-client-handover/9.1-production-launch-readiness-and-deployment.md` from that copy. A good answer alone cannot establish which workflow ran.
3. **Compare direct selection.** In a separate session repeat the same request with the [client-specific prefix](#try-a-request). If this works, you can use it without changing any settings. If file reads are unavailable, treat workflow use as unverified.

<details>
<summary>Optional checks for automatic selection in Codex</summary>

Compare the same task in fresh sessions. Check an unrelated request and a similar task that needs a different workflow too. A client can shorten descriptions or leave out entries when space is tight. Check what was visible before changing settings. A one-off success may vary on the next attempt.

[Codex CLI](https://developers.openai.com/codex/skills/) omits descriptions from the initial list by default starting in 0.176.0. The name alone may provide too little context for automatic selection. Run `codex features list` in the project directory. If `omit_skill_descriptions` exists and is enabled, try `codex --disable omit_skill_descriptions` for one session. Repeat the same natural request. This leaves saved settings unchanged.

To compare Desktop and CLI in a [trusted project](https://developers.openai.com/codex/config-basic/), you can test the same setting in that project's `.codex/config.toml` with the owner's agreement. Use the existing `[features]` table or create it once.

```toml
[features]
omit_skill_descriptions = false
```

Start a fresh chat in that folder. Repeat a typical request without naming the skill, verify the workflow read, then try an unrelated request. This setting affects **all** listed skills and can use more context. Clients may shorten descriptions or still skip a match. It does not force activation. Restore the previous value or remove the added setting to undo the change. If the flag is absent, check your client's [skill documentation](https://developers.openai.com/codex/skills/) before changing anything.

</details>

### Upgrading from standalone skills

The complete workflows are included in one package; earlier standalone skills are not required. If migrating from an older installation, check any additional tools or integrations you rely on before retiring it. Keep a verified recovery copy and obtain separate approval before removing older or unrelated skills. See the [v2.0.0 release history](https://github.com/arpitexplores/super-skills/releases/tag/v2.0.0) for consolidation details.

## Updates and rollback

Ask **“Check for Super Skills updates without changing anything”** or **“Update my Super Skills to the latest stable release and verify it. Keep my current layout.”** To undo an upgrade, ask **“Restore my previous verified Super Skills installation and check it.”**

If you installed shortcuts, [check, update or restore the complete set](references/update-policy.md#installation-and-recovery-with-shortcuts). Never update an individual shortcut or replace just the main folder. If an entry reports a missing or mismatched version, stop and check the installation first.

An explicit request to update covers the verified release and its bundled workflow changes. A request to check for updates is read-only. For Git installations, the optional updater needs Git and Python 3.9+. It defaults to a local check and never updates automatically. Use `--preview` to review changes without replacing anything. Use `--apply` with the verified tag and commit when the user asks to update. See the [update policy](references/update-policy.md) for the verification steps, refusal cases and rollback.

Git installations on v2.5.0 use a validator that accepts exactly 53 workflows. For an authorised upgrade to a release with more workflows, verify and apply v2.5.1 first, then verify and apply the target release. Check each tag and commit separately. This intermediate update keeps the same workflows. See the [Git upgrade steps](references/update-policy.md#crossing-the-53-workflow-limit). Copied installations can go directly to the verified target.

For a single folder copied from a ZIP or another verified source, verify a staged replacement first and preserve the prior complete folder outside discovery. If an update fails, stop and preserve both versions. With separate rollback approval, restore the complete prior folder and verify integrity and discovery again. Never merge versions or discard user modifications.

Keep the package directory clean. Git-ignored files are not part of a release; unexpected local files still cause integrity checks to refuse operation.

## Contributing and security

Report reproducible workflow or routing issues with the agent version, request, expected workflow, actual selection, evidence and limitations. Propose focused improvements with a testable acceptance case. Keep one shared coordinator, independent complete workflows, intent-based routing and existing approval boundaries. Avoid bulk imports or unrelated rewrites. Use plain British English where practical.

Contribute only material you can redistribute under MIT or disclose its third-party terms and required notices. Do not submit proprietary client data, credentials or unreviewed executables. Run the read-only validator and offline tests where authorised. Maintainers must regenerate the manifest and affected pins. A passing source check does not prove agent behaviour.

For security issues, use private repository security reporting if enabled or a verified private maintainer channel. Include the affected version, impact and safe reproduction. Never publish confidential data or exploit details. Review scripts, external sources and permissions before use. The skill provides guidance, not privileged access, and does not install dependencies or send data automatically.

## Licence and acknowledgements

Super Skills is released under the [MIT licence](LICENSE). The maintainer has confirmed redistribution rights or necessary permissions for the included workflow and supporting texts, including those developed using supplied research guides. This confirmation is not independent legal certification.

The package contains original workflow texts, coordinator, supporting guidance and standard-library Python helpers, not historical standalone repositories, third-party modules, scripts, design datasets, assets, fonts, models or provider SDKs.

The [optional source register](references/specialist-sources.json) contains research references, not dependencies or grants of rights. Check source-specific licences, attribution, provider terms and asset rights before separate installation or reuse. Retain exact upstream copyright and licence notices for any incorporated material; acknowledgements are not a substitute.

Research influences include [MarketingSkills](https://github.com/coreyhaines31/marketingskills), [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [Hallmark](https://github.com/Nutlope/hallmark), [W3C accessibility guidance](https://www.w3.org/WAI/), [MDN](https://developer.mozilla.org/) and [GOV.UK Design System](https://design-system.service.gov.uk/). These acknowledgements do not imply endorsement or bundled content. Product and platform names belong to their respective owners.
