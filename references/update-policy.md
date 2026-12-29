# User-requested updates and rollback

For a first installation, follow the [installation guide](installation.md). For an existing copy, review the [update and rollback instructions](../README.md#updates-and-rollback). A check or preview leaves the installation unchanged.

[With shortcuts](#installation-and-recovery-with-shortcuts) · [One copied folder](#updating-one-copied-folder) · [Older standalone skills](#upgrading-from-standalone-skills) · [Git check](#local-git-check) · [Git recovery](#checkout-failure-and-rollback)

Only the direct official public repository `arpitexplores/super-skills` on GitHub is trusted by this Git updater. The existing installation must be an ordinary clean Git checkout on local `main`, from the approved origin. It must already have the current `super-skills` identity. This is not a migration tool for old standalone skills or another coordinator.

## Installation and recovery with shortcuts

Use this for a copied installation with task entries. Keep a single folder for Git, for clients restricted to one folder, or if Python 3.9+ is unavailable. Do not install tools without approval. An ordinary update keeps the user's current layout. Adding shortcuts needs a request for that option. Before changing anything, inspect user, workspace and shared registrations, links, other clients and local changes. Resolve duplicate or excluded copies first.

1. Verify the official stable GitHub release, exact tag, peeled commit on public main and intended scope. Check the SHA-256 of the ZIP with shortcuts against the release notes before extracting to a new, empty staging area outside discovery. Reject unsafe paths, links, duplicates or unexpected contents. Match every file of its `super-skills` folder to that commit, including hidden files. Review the scripts before use. Do not run a downloaded script based solely on its own manifest.
2. Use an existing Python 3.9+ interpreter in the verified staging copy of `super-skills`. Keep that copy separate throughout the operation. Set `SKILLS` to the absolute physical path of the selected **parent** directory ending in `skills`. Set `PIN` to the SHA-256 of `PACKAGE_MANIFEST.json` independently obtained from the verified target commit. The helper validates the core and generates all entries from its discovery index. Never copy loose sibling folders over an installation.
3. For a first migration from an existing single-folder copy add `--from-sha256 "$OLD_PIN"` to **both** preview and apply. Obtain the previous manifest hash independently from that exact official release. A Git checkout, missing proof, unexpected folder, stale entry, conflicting version or edited file requires investigation. Do not bypass refusals.
4. Check the path, scope and changes in the preview. Run apply only for an authorised install or update. Close active sessions using those folders during changes. The helper moves folders individually. It does not make every change visible at once.

```sh
python3 -B scripts/update_super_skills.py bundle preview --skills "$SKILLS" --sha256 "$PIN"
```

For an authorised change and the local verification afterwards, use

```sh
python3 -B scripts/update_super_skills.py bundle apply --skills "$SKILLS" --sha256 "$PIN"
python3 -B scripts/update_super_skills.py bundle check --skills "$SKILLS"
```

For checks alone use only the last command. Confirm the version, complete inventory and active paths in a fresh client session. Try a typical request and a separate explicit invocation. Report changed workflows, entries, recovery location, any shared clients and what could actually be verified. A local check cannot confirm the latest online release or automatic selection.

The helper stores one previous inventory and its files beside the skills directory in `.super-skills-state/previous`. Keep this private, outside discovery and out of version control. A repeat install of identical contents keeps the previous copy. The first installation has no version to roll back to.

- For a failed move the helper attempts to restore the starting installation. If interrupted, inspect `.super-skills-state/pending` and the destination. After explicit recovery approval, use `python3 -B scripts/update_super_skills.py bundle recover --skills "$SKILLS"` from the separately verified staging copy. This resumes restoration of the interrupted operation. Verify the restored starting state, which may have been an empty directory or an unmanaged copy.
- To undo a completed upgrade, confirm the target and obtain separate rollback approval. Run `python3 -B scripts/update_super_skills.py bundle rollback --skills "$SKILLS"` from the verified staging copy, then check and repeat the fresh-session test. This restores one previous complete set, including a prior single folder on migration. A repeated rollback is refused.
- If any check fails, retain the live files and state for review. Never force a replacement or delete an unknown folder. An abandoned stage, retired backup or partial cleanup requires manual inspection against the verified manifests. Do not assume a failed command means nothing moved. For a restored single-folder copy, review the management record before returning to ordinary single-folder maintenance.

## Updating one copied folder

For a copy without shortcuts, check which clients use it and confirm the requested scope. Follow the [source ZIP checks](installation.md#install-from-zip) for the verified target. A copied installation can go straight to the target release.

For a single folder copied from a ZIP or another verified source, verify a staged replacement first and preserve the prior complete folder outside discovery. If an update fails, stop and preserve both versions. With separate rollback approval, restore the complete prior folder and verify integrity and discovery again. Never merge versions or discard user modifications.

Keep the package directory clean. Git-ignored files are not part of a release. Unexpected local files still cause integrity checks to refuse operation.

## Upgrading from standalone skills

One installation includes all the workflows. You can use it without the older standalone skills. If migrating from an older installation, check any additional tools or integrations you rely on before retiring it. Keep a verified recovery copy and obtain separate approval before removing older or unrelated skills. See the [v2.0.0 release history](https://github.com/arpitexplores/super-skills/releases/tag/v2.0.0) for consolidation details.

## Local Git check

The optional Git updater needs Git and Python 3.9 or later. It defaults to a local check and never updates automatically. Use `--preview` to review changes without replacing anything. Use `--apply` with the verified tag and commit only for a requested update. Check the [v2.5.0 upgrade path](#crossing-the-53-workflow-limit) first if needed.

`python3 -B scripts/update_super_skills.py`

Checks the installed identity, full package manifest, prompt hashes and clean checkout without network access. A successful check is not proof that a newer release exists.

## Choose and verify the release

An explicit request to update Super Skills authorises replacing the in-scope installation with the verified official release, including its bundled workflow changes. For a general update request, use the official latest stable release. If the user requested a specific release, use that release. Verify the release status, the `vX.Y.Z` tag and its exact peeled commit. A request to check for updates or preview changes is read-only.

## Crossing the 53-workflow limit

For a Git installation with the old 53-workflow validator, a direct preview or update to a release with more workflows (v2.6.0 onwards) will fail. Do not disable validation. For a requested upgrade verify the official stable v2.5.1 tag and commit as well as the intended target. Check that both releases are available, ordered on public main and compatible with the installation. If either is missing, stop. For a preview only, compare in an isolated checkout without moving the installation.

Apply v2.5.1 first with the installed updater. Verify its local check and version, then invoke its updater in a new process for the target. Verify and report both steps. Stop on any failure. Each step records its immediate predecessor. A rollback after the second step returns to v2.5.1 with the previous 53 workflows, not directly to v2.5.0. Do not assume this path covers old standalone skills or other incompatible packages.

## Preview without applying

For a read-only release comparison, run:

`python3 -B scripts/update_super_skills.py --preview --tag <stable-tag> --commit <40-character-commit>`

Preview validates the installed checkout and fetches into a temporary bare repository. It leaves the installed worktree and its Git refs intact. It reports the changed file count and lists changed workflow pins. Use it when the user asks what would change or when a closer look would help resolve an issue.

Older updater versions lack `--preview`. For those versions, compare the verified target to the installed commit in an isolated public checkout.

## Apply a requested update

After the user asks to update and the target is verified, run:

`python3 -B scripts/update_super_skills.py --apply --tag <verified-tag> --commit <verified-40-character-commit>`

The updater fetches the named tag and main from the approved origin, rejects a tag/commit mismatch, requires a fast-forward to a commit on public main, checks the complete package and workflow pins with the installed validation code, and refuses a downgrade. It records the prior good commit, checks the resulting tree and reports changed pins for the receipt. It does not execute newly fetched scripts. No private authentication, arbitrary remote/branch or background schedule is required.

If an older installed updater requires `--allow-prompt-changes`, that flag may be used with the same verified tag and commit when the user has requested the update. Current versions accept it for compatibility and apply the same checks with or without it.

If the target cannot be verified, the local tree is dirty, ownership is ambiguous or another check fails, stop and report the issue. Ask only when resolving it requires a user decision or additional permission. Never stash, reset, bypass the checks, repoint the origin or install a duplicate to force success. Installing a specialist, granting new access and rolling back remain separate decisions.

## Checkout failure and rollback

A failure during a checkout change exits nonzero. The report includes the starting and intended commits, observed HEAD, Git worktree status and the two recovery refs. An observation can be unknown, and a recovery ref can be missing. Preserve the checkout and refs for review. The updater performs no automatic retry or rollback.

After an explicit request and explanation of the target, run `python3 -B scripts/update_super_skills.py --rollback`. This checks the saved previous and last-update refs, validates the prior package and refuses if the current checkout is no longer the recorded clean updated commit. It does not restore unrelated files or undo external actions.

Rollback also validates the current package before reset. Unreadable or invalid package data can block rollback even when HEAD is clean and the recovery refs exist. If access can be safely restored, reassess before requesting another rollback. Otherwise preserve the checkout and refs for separately authorised recovery.

Use the Git updater for a Git-backed installation. For a single copied folder use the [staged replacement and full-folder restoration procedure](#updating-one-copied-folder). For a copy with shortcuts follow the bundle procedure above. A client without local execution access must report that it cannot perform an update. Do not claim platform compatibility solely from source or unit tests.
