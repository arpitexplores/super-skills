# Super Skills – 55 Workflows for AI Coding Agents

![Super Skills brings 55 workflows to OpenAI Codex, Claude Code and Google Antigravity](https://github.com/arpitexplores/super-skills/releases/download/v3.5.0/super-skills.png)

[![Latest release](https://img.shields.io/github/v/release/arpitexplores/super-skills?label=release&color=1677a0)](https://github.com/arpitexplores/super-skills/releases/latest) [![55 workflows](https://img.shields.io/badge/workflows-55-087e8b)](CATALOGUE.md) [![MIT licence](https://img.shields.io/badge/licence-MIT-985609)](LICENSE)

Super Skills gives **OpenAI Codex, Claude Code and Google Antigravity** 55 ready-to-use workflows for software development, business planning, design, marketing and creative production.

This open-source Agent Skill lets you describe what you want in everyday language. Your agent can use the project files you share, follow earlier decisions and check its work. You decide how far it should go.

> Check why customers can book twice. Keep valid repeat visits working. Explain the fix and how to test it before changing any code.

[Get started](#get-started) · [Browse 55 workflows](CATALOGUE.md) · [Example requests](#example-requests) · [FAQs](#frequently-asked-questions) · [Installation guide](references/installation.md)

## Get started

Already installed? [Try a request](#try-a-request) in a fresh chat.

**To install**, paste this into your agent.

> Install Super Skills from https://github.com/arpitexplores/super-skills. Follow the latest stable release’s installation guide. Check for existing or shared copies and keep my layout. For a new installation, include shortcuts if compatible. Verify the tag and commit. Check the shortcuts ZIP against the published SHA-256 before extracting it. Verify the package before running scripts. Show me the location and ask before installing. Verify the result. Leave other skills, tools and settings alone.

Prefer to install it yourself? [Choose a layout](#installation) or [follow the steps for your agent](references/installation.md).

### Try a request

Start a fresh chat in your project. Ask for one outcome and mention anything the agent should preserve. Try “Review our launch evidence. Tell me what could delay the release. Advice only.”

If the agent misses the skill, put its name first.

| Agent | What to type |
| --- | --- |
| Codex | `$super-skills Review our launch evidence. Advice only.` |
| Claude Code or Antigravity App | `/super-skills Review our launch evidence. Advice only.` |

## What you can do

Explore the [55 workflows across 12 categories](CATALOGUE.md). Follow a category to see the individual workflows and read their full instructions.

| Category | What you can ask for |
| --- | --- |
| [Client work](CATALOGUE.md#01-client-engagement-and-commercial) | Turn a client brief into a proposal, cost estimate and agreed scope. |
| [Product planning](CATALOGUE.md#02-product-planning-and-architecture) | Test an idea, choose a technology stack and forecast cash flow. |
| [UI/UX design](CATALOGUE.md#03-ui-ux-and-design) | Design a mobile checkout, compare layouts and check accessibility. |
| [Software development](CATALOGUE.md#04-engineering-and-ai-agents) | Build a full-stack app, connect APIs, run a code review or evaluate an AI agent. |
| [Software testing](CATALOGUE.md#05-testing-and-quality-assurance) | Test a customer journey across devices and check security, privacy and performance. |
| [Content and documentation](CATALOGUE.md#06-content-and-documentation) | Write website copy or reconcile conflicting notes before preparing a handover. |
| [SEO and AI search](CATALOGUE.md#07-seo-and-search-visibility) | Audit technical SEO and review answer engine optimisation (AEO) for AI search. |
| [Marketing and growth](CATALOGUE.md#08-marketing-and-growth) | Plan a social media campaign, compare results and investigate lost sales. |
| [Deployment](CATALOGUE.md#09-deployment-and-client-handover) | Check launch readiness, prepare a recovery plan and hand over a release. |
| [Operations](CATALOGUE.md#10-operations-and-resource-efficiency) | Investigate an outage or work out why a cloud bill increased. |
| [Creative production](CATALOGUE.md#11-creative-production) | Direct image generation, video editing, motion graphics and sound design. |
| [Business automation](CATALOGUE.md#12-automation-and-connected-workflows) | Keep a spreadsheet and an app in sync without creating duplicate orders. |

### How workflows work together

Suppose customers abandon a booking form on their phones. Your agent can compare analytics with completed bookings, test the form on a narrow screen and suggest a design change. You can review the evidence before deciding whether to change the site.

Ask the agent to separate what it verified from what it still needs to check. If it lacks a device, a file or permission to use a service, that gap should be clear.

## Example requests

Start with one of these and replace the details with your own.

- Pick up from our project notes. Check what was actually completed, keep cancelled work closed and finish the outstanding draft. Do not send it.
- I'm building my first subscription app. Choose a technology stack I can manage and explain what can wait.
- Will my monthly price cover free trials and heavy users? Show me when the business breaks even and when cash could run short.
- Suggest two interaction improvements for a mobile form. Keep it usable with reduced motion and a slow connection.
- Review my code changes for bugs, security risks and missing tests. Which checks would catch a regression?
- A cancelled order arrived before its creation notice. How do we recover without sending another parcel?
- Will our website still work in a narrow tablet window with the keyboard open? Test the booking journey.
- Audit my website's technical SEO and AI search visibility without changing files.
- Our analytics show fewer purchases than the order system. Reconcile the counts and suggest the smallest test to explain the gap.
- Draft next month’s posts for both branches. Find relevant local occasions and keep our approved greetings.
- Show me three [Reel template ideas](references/creative-references.md#reusable-reel-templates) for these clips. Time the reveal to my music and leave the captions editable. Show me the timeline before export.
- Help me clean up this interview and check the final podcast mix. Keep the recordings local.

[Browse all 43 example requests](references/examples.md) for more ideas, including connected carousels, music timing and working with existing footage.

## Installation

Install Super Skills once. Both options include every workflow.

- **One folder** keeps the skills list short and works without Git or Python. Choose this for a Git checkout or an agent that can only read its own skill folder.
- **With shortcuts** adds 21 task shortcuts. Each gives the agent another way to recognise a request and points to the same workflows. Choose this if your agent can read neighbouring folders and you already have Python 3.9 or later.

Check for an existing or shared copy first. Codex and Antigravity can use the same installation. [Find the correct folder, verify the download and test your installation](references/installation.md).

## Updates and rollback

Ask your agent for the action you want.

- **Check** “Check for Super Skills updates without changing anything.”
- **Update** “Update my Super Skills to the latest stable release and verify it. Keep my current layout.”
- **Restore** “Restore my previous verified Super Skills installation and check it.”

A check leaves your files alone. Updates require your request. Keep a verified recovery copy before updating. If you use shortcuts, update or restore the complete set together. See [updates, older installations and recovery](references/update-policy.md) for the detailed steps.

## Frequently asked questions

### What is Super Skills?

Super Skills is an open-source [Agent Skill](https://agentskills.io/specification). It gives your AI coding agent reusable instructions for planning, carrying out and checking work.

### Which AI coding agents support Super Skills?

The [installation guide](references/installation.md) covers local setups for OpenAI Codex, Claude Code and Google Antigravity. Available tools and automatic selection vary by client and version. See the [release notes](https://github.com/arpitexplores/super-skills/releases) for what was tested.

### Can I use Super Skills without coding experience?

Yes. You can ask for a quote, a content calendar or a website review in plain English. If you’re building your first app through vibe coding, ask the agent to explain each decision and show you how to test the result.

### How does automatic skill selection work?

Your agent decides whether a request matches a skill. Once selected, Super Skills helps it choose the relevant workflows. Shortcuts can help, but the agent can still miss a match. [Name the skill directly](#try-a-request) when the checks matter.

### Is Super Skills free?

Yes. The package is available under the [MIT licence](LICENSE). Your AI agent or an external service may charge for use.

### Do I need additional tools or subscriptions?

The workflows are included. Completing a task such as exporting a video or checking live analytics may require separate tools, access or credits. Ask the agent to explain the options and get your approval before spending anything.

### How is Super Skills different from a prompt library?

You describe the outcome. The agent can choose and combine workflows, use your project instructions and report how it checked the result. You can also read any workflow in the [catalogue](CATALOGUE.md).

### Can I use Super Skills with an existing project?

Yes. Point the agent to your project notes, approved examples and current files. Tell it what has changed. For example, “Try a different poster style, keep the approved price and leave it unpublished.”

## Compatibility and troubleshooting

If a request goes to the wrong workflow, ask which copy, version and workflow the agent used. [Check discovery and automatic selection](references/installation.md#compatibility-and-troubleshooting) before changing settings.

## Contributing and security

[Report a problem or suggest an improvement](references/contributing.md). Share security concerns privately and leave confidential project details out of reports.

[Release history](CHANGELOG.md) · [MIT licence](LICENSE) · [Acknowledgements](references/contributing.md#licence-and-acknowledgements)
