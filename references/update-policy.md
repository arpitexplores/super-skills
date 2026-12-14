# User-requested updates and rollback

Only the direct official public repository `arpitexplores/super-skills` on GitHub is trusted by this Git updater. The existing installation must be an ordinary clean Git checkout on local `main`, from the approved origin. It must already have the current `super-skills` identity. This is not a migration tool for old standalone skills or another coordinator.

## Local check

`python3 -B scripts/update_super_skills.py`

Checks the installed identity, full package manifest, prompt hashes and clean checkout without network access. A successful check is not proof that a newer release exists.

## Choose and verify the release

An explicit request to update Super Skills authorises replacing the in-scope installation with the verified official release, including its bundled workflow changes. For a general update request, use the official latest stable release. If the user requested a specific release, use that release. Verify the release status, the `vX.Y.Z` tag and its exact peeled commit. A request to check for updates or preview changes is read-only.

## Crossing the 53-workflow limit

For a Git installation with the old 53-workflow validator, a direct preview or update to v2.6.0 will fail. Do not disable validation. For a requested upgrade verify the official stable v2.5.1 tag and commit as well as the intended target. Check that both releases are available, ordered on public main and compatible with the installation. If either is missing, stop. For a preview only, compare in an isolated checkout without moving the installation.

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

Use the Git updater for a Git-backed installation. For a copied or ZIP installation, use the staged replacement and full-folder restoration procedure in README.md. A client without local execution access must report that it cannot perform an update. Do not claim platform compatibility solely from source or unit tests.
