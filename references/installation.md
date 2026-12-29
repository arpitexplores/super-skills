# Install Super Skills

[Quick start](../README.md#get-started) · [With shortcuts](#install-with-shortcuts) · [One folder](#install-from-zip) · [Git](#git-installation) · [Troubleshooting](#compatibility-and-troubleshooting)

## Choose your installation

If you already have Super Skills, follow the [update and recovery guide](update-policy.md). Keep your existing layout unless you decide to change it.

These instructions cover local installations of Super Skills for Codex, Antigravity and Claude Code.

Use the [latest stable release](https://github.com/arpitexplores/super-skills/releases/latest) of the official repository. Verify its tag and exact commit on public main. Choose one layout per installation. Check the destination and get approval before registering a copy.

- **With shortcuts** you get 21 task shortcuts alongside `super-skills`. These give the agent more chances to recognise a request and add more names to its skills list. Each shortcut folder contains one `SKILL.md` file that directs the agent to the matching main folder. All shortcuts share the same 55 workflows. Keep the folders together when updating. Use this option if your client can read neighbouring folders and Python 3.9 or later is available.
- **Without shortcuts** you get just `super-skills`. Choose this for a shorter skills list, a Git installation or a client that restricts access between folders. A copied folder needs neither Python nor Git.

The table shows the main folder for both layouts.

| Agent | User level | Project level |
| --- | --- | --- |
| Codex | `~/.agents/skills/super-skills/` | `.agents/skills/super-skills/` |
| Antigravity | `~/.gemini/config/skills/super-skills/` or shared `~/.agents/skills/super-skills/` | `.agents/skills/super-skills/` |
| Claude Code | `~/.claude/skills/super-skills/` | `.claude/skills/super-skills/` |

**Check for a shared copy before installing.** [Antigravity](https://antigravity.google/docs/skills/) can discover the same user folder as Codex. Its Gemini-specific global folder takes precedence over the shared global folder for the same skill name. If both clients load the shared copy, updating it affects both. In [Claude Code](https://code.claude.com/docs/en/skills), a personal skill can take precedence over a project skill of the same name. Check the active path before replacing anything.

See the official [Codex](https://developers.openai.com/codex/skills/), [Antigravity](https://antigravity.google/docs/skills/) and [Claude Code](https://code.claude.com/docs/en/skills) instructions. Verify the actual client, configured directories, OS home path and reload requirements. User-level installation is suitable for shared use. For project-level use, open the containing project as the active workspace.

The Google entry in the table above is for Antigravity. [Gemini CLI](https://geminicli.com/docs/cli/skills/) can also discover the Codex `.agents/skills/` locations. Check for an existing copy before registering another.

### Install with shortcuts

Download `super-skills-with-shortcuts.zip` from the verified release. **Before extracting it**, compare the file’s SHA-256 (its digital fingerprint) with the one in the release notes. Stop if it is missing or different. Reject unsafe paths, links, duplicates or unexpected contents. Extract only into a new, empty staging folder outside your skills directory.

Match every file in the main folder to the verified commit, including hidden files. Review scripts before running them. Follow the [verification, preview and installation instructions](update-policy.md#installation-and-recovery-with-shortcuts) from that folder. The installer creates the main folder and matching shortcuts in the same skills directory. Keep the recovery folder outside that directory. Never merge a ZIP into your skills directory.

In a fresh chat, try “Can this release go live?” If the agent skips the skill, use the [direct command](../README.md#try-a-request). In Codex you can also choose a specific shortcut such as `$assess-launch-readiness-and-deployment-super-skills`. Automatic selection varies with the client and the request. For work where the checks matter, start with the direct command. For example, in Codex try `$super-skills Compare our current and proposed hosting bills. Show which charges would actually change.`

For example, if a request about fingers slipping in an animation misses the video workflow, try `$super-skills Review the grip and release in this animation.` If you installed shortcuts in Codex, you can also use `$create-graphics-and-video-briefs-super-skills`. Check whether the agent saw the entry, read the video workflow and addressed the movement. A useful answer alone cannot confirm automatic selection.

### Install from ZIP

These steps install Super Skills in one folder without shortcuts.

1. Choose a stable release tag and confirm its exact commit.
2. Download the source ZIP for that tag. Reject unsafe paths, links, duplicates or unexpected contents. Extract only into a new, empty folder outside your skills directory.
3. Match every file, including hidden files, to the verified commit. Review the manifest, complete workflows and scripts before running anything. If Python 3.9+ is available, run `python3 -B scripts/validate_super_skills.py --json` from the extracted folder. Stop on mismatch. The manifest checks file consistency. Confirm the publisher separately.
4. Check existing registrations. With approval, copy the entire folder into the chosen discovery location under the name `super-skills`. Do not merge or overwrite existing folders.
5. Start a fresh session and test natural selection and explicit invocation.

### Git installation

For the optional updater, use a new checkout of the official public repository. Fetch public main and the approved stable tag. Verify the exact peeled tag commit is on public main and set the new local main to that commit. Validate before registering one folder or approved directory link.

### Claude Code in a local terminal

1. Follow the steps above for your chosen download or Git installation. Choose **one** Claude Code location from the table. Place `SKILL.md`, `prompts/`, `references/`, `scripts/` and all other release files directly inside `super-skills/`. Keep hidden files and avoid an extra versioned subfolder. No plugin or changes to `CLAUDE.md` are needed.
2. Start Claude Code in your project and check that `super-skills` appears in `/skills`. If the wrong version loads, check for a same-named personal or managed skill before changing anything.
3. In a fresh session, try “Review the risks of launching a booking website. Give me a checklist only. Do not change anything.” Check which workflow file Claude read. In a separate session, try `/super-skills Review the launch risks for a booking website without making changes.` This checks direct invocation separately from automatic selection.

These steps cover local Claude Code. A personal folder on your machine does not carry over to cloud sessions. See [Anthropic’s guidance on skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load).

## Compatibility and troubleshooting

For a quick check, ask which copy, version and workflow the agent used. Where available, inspect its file reads for the selected `SKILL.md`, the matching `VERSION` and the complete workflow.

Super Skills uses the [Agent Skills format](https://agentskills.io/specification). Compatible folder layouts do not guarantee that a client will activate the skill. Earlier releases included sampled Antigravity checks. Claude Code and Gemini CLI runtime behaviour remains unverified here. See the [release notes](https://github.com/arpitexplores/super-skills/releases) for version-specific results.

1. **Check discovery.** Confirm the client sees the intended copy. If the version is wrong, check for a same-name skill and the active project root. In the Antigravity App, open the skill entry to inspect its file.
2. **Check automatic selection.** In a fresh session ask “Review the risks of launching my booking website. Advice only.” Look for a complete read of `prompts/09-deployment-client-handover/9.1-production-launch-readiness-and-deployment.md` from that copy. A good answer alone cannot establish which workflow ran.
3. **Compare direct selection.** In a separate session repeat the same request with the [client-specific prefix](../README.md#try-a-request). If this works, you can use it without changing any settings. If file reads are unavailable, treat workflow use as unverified.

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
