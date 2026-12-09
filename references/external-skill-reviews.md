# External skill reviews

Reviewed 8 December 2026 against the existing Super Skills workflows. The initial source review sampled individual skills. The follow-up used the same revisions to inventory every `SKILL.md`, screen each skill's purpose and instructions for fit and side effects, and inspect the most relevant candidates in more detail. Runtime behaviour, platform compatibility and bundled executables remain unverified. The screen covers files in the pinned repositories. Linked third-party skills and separate example applications require their own reviews.

| Pinned repository | Skill files | Coverage |
| --- | ---: | --- |
| [Awesome LLM Apps](https://github.com/shubhamsaboo/awesome-llm-apps/tree/152095ab55af8fcbba36ca560961aedec744ab54) | 16 | Seven standalone skills, three MCP example skills and six Open Capture skills. |
| [Cloudflare Security Audit Skill](https://github.com/cloudflare/security-audit-skill/tree/c1c8a8c1471069fb0e188eeaff69b8e8db6564a8) | 1 | One audit skill with separate phase materials. |
| [VoltAgent Awesome Agent Skills](https://github.com/VoltAgent/awesome-agent-skills/tree/6a3d3a40155deeb34eaa7787d2f960e67171fbc3) | 0 | Links to skills maintained in other repositories. |
| [Anthropic Skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | 20 | Nineteen example skills and one authoring template. |
| [Superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7) | 15 | Planning, implementation, debugging, testing, review, Git isolation, delegation and skill authoring. |

## Awesome LLM Apps

**Use selected examples for 4.6 and 4.8.** The Corrective RAG example shows how to grade retrieved documents and decide what to do when they are insufficient. If an approved project needs that behaviour, compare simple retrieval, abstention and corrective retrieval on the same representative queries. Measure grounding, latency and cost before adding a model call. The example uses external embedding, generation and search services. Verify approved data, credentials and spend before any experiment, and keep web fallback within the project's source policy.

For 4.5, the Commit Archaeologist guide is also useful when a refactor touches code with unclear intent. Trace the introducing commit and later changes with local Git and distinguish likely intent from documented decisions. The bundled script is optional. The repository's root licence is Apache-2.0.

[Corrective RAG example](https://github.com/shubhamsaboo/awesome-llm-apps/blob/152095ab55af8fcbba36ca560961aedec744ab54/rag_tutorials/corrective_rag/README.md) · [Commit Archaeologist](https://github.com/shubhamsaboo/awesome-llm-apps/blob/152095ab55af8fcbba36ca560961aedec744ab54/agent_skills/commit-archaeologist/SKILL.md) · [Licence](https://github.com/shubhamsaboo/awesome-llm-apps/blob/152095ab55af8fcbba36ca560961aedec744ab54/LICENSE)

- **Open Capture is a conditional installation candidate for 5.1 and 11.2.** Consider it when a project needs recurring, edited before-and-after UI demos with captions and redaction. The local render pipeline adds capability beyond a basic screenshot or recording. If an actual task justifies it, review the exact plugin and tools before installation, use synthetic or approved accounts for capture, and inspect the final export for sensitive data. Sharing remains a separate user decision. [Open Capture](https://github.com/shubhamsaboo/awesome-llm-apps/blob/152095ab55af8fcbba36ca560961aedec744ab54/plugins/open-capture/README.md)
- **Dependency Doctor is a conditional tool candidate for 10.2.** Its documented local checks can help when many Python or Node manifests need the same hygiene review. Check actual resolution, compatibility and vulnerabilities with the project's existing tools. Scope Creep Detector offers a similar optional aid for comparing a diff with its stated intent. Git and normal review are sufficient for occasional checks. [Dependency Doctor](https://github.com/shubhamsaboo/awesome-llm-apps/blob/152095ab55af8fcbba36ca560961aedec744ab54/agent_skills/dependency-doctor/SKILL.md) · [Scope Creep Detector](https://github.com/shubhamsaboo/awesome-llm-apps/blob/152095ab55af8fcbba36ca560961aedec744ab54/agent_skills/scope-creep-detector/SKILL.md)
- **First Reader is a reference for 6.1 and 8.17.** On a draft handover guide or important page, check what a first-time reader understands, where instructions stop making sense and what they can recall, while preserving the original draft. Label simulated feedback and use real-reader evidence when the decision depends on actual comprehension. The upstream workflow uses local tooling and delegation, which the editorial method can do without. [First Reader](https://github.com/shubhamsaboo/awesome-llm-apps/blob/152095ab55af8fcbba36ca560961aedec744ab54/agent_skills/first-reader/SKILL.md)

## Cloudflare Security Audit Skill

**Use only as a reference for defensive code review in 4.2.** The useful ideas are a clear record of which parts of the code were reviewed, source evidence tied to the reviewed revision, an explicit unresolved status, and independent review of material claims. For example, a tenant-access finding should include the affected boundary, source evidence, likely impact and any fact that still needs verification. Use approved defensive tooling for the review.

Keep the full audit skill out of the executable recommendation list. Its audit workflow delegates active vulnerability discovery and validation to agents and may execute target code. The root licence is MIT. For Cloudflare platform configuration, consult official platform documentation or R036 in the specialist registry.

[Audit scope and requirements](https://github.com/cloudflare/security-audit-skill/blob/c1c8a8c1471069fb0e188eeaff69b8e8db6564a8/README.md) · [Licence](https://github.com/cloudflare/security-audit-skill/blob/c1c8a8c1471069fb0e188eeaff69b8e8db6564a8/LICENSE)

## VoltAgent Awesome Agent Skills

**Use as a secondary discovery catalogue alongside R028.** When a workflow has a specific gap, search for the relevant provider or domain, then go to the original maintainer's repository. For example, use the catalogue to find a provider's framework skill, then verify the exact upstream file, revision, licence, permissions and dependencies against the project's requirements. The catalogue's MIT licence covers the catalogue. Each listed skill needs its own review. Keep a single record for a specialist even if multiple catalogues list it.

[Catalogue](https://github.com/VoltAgent/awesome-agent-skills/blob/6a3d3a40155deeb34eaa7787d2f960e67171fbc3/README.md) · [Contribution rules](https://github.com/VoltAgent/awesome-agent-skills/blob/6a3d3a40155deeb34eaa7787d2f960e67171fbc3/CONTRIBUTING.md) · [Licence](https://github.com/VoltAgent/awesome-agent-skills/blob/6a3d3a40155deeb34eaa7787d2f960e67171fbc3/LICENSE)

## Anthropic Skills

**Use individual examples when a concrete gap remains.** The `webapp-testing` skill is a useful 5.1 reference for inspecting a rendered page before picking selectors. Use the project's existing browser setup, wait for the expected user-visible state and assert the outcome. Its bundled helper can start local servers, and its blanket `networkidle` readiness advice conflicts with Playwright's current guidance.

Use the available document, spreadsheet and presentation tools first. The reviewed `webapp-testing`, `docx`, `pdf`, `pptx` and `xlsx` folders carry Apache-2.0 licence files at this revision. Check the individual folder and third-party notices before reusing any asset or script.

[Skills overview](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/README.md) · [Web application testing](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/SKILL.md) · [Third-party notices](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/THIRD_PARTY_NOTICES.md) · [Playwright readiness guidance](https://playwright.dev/docs/api/class-page#page-wait-for-load-state)

## Superpowers

**Use selected debugging and verification methods in 4.5 and 5.1.** For a difficult regression, trace a reproducible failure to its source, test one hypothesis at a time and run the focused check again before calling it fixed. Super Skills already requires proportionate testing and fresh verification. The upstream guides can help when a bug has resisted the normal approach.

The full suite overlaps with Super Skills on planning, testing and review. Its automatic skill selection, session hooks, worktree workflow and delegation would add another process layer. Keep the two guides as references. The root licence is MIT.

[Systematic debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) · [Verification before completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md) · [Suite workflow](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md) · [Licence](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)
