"""Offline Git and package acceptance tests. Writes only disposable test fixtures."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import search_super_skills_guidance as guidance
import validate_super_skills as integrity
import update_super_skills as updater

ROOT=Path(__file__).resolve().parent.parent

def cmd(root,*args):
    return subprocess.run(["git","-C",str(root),*args],check=True,capture_output=True,text=True).stdout.strip()

def manifest(root):
    files=integrity.read_local(root)
    files.pop(integrity.MANIFEST,None)
    (root/integrity.MANIFEST).write_text(json.dumps({"schema_version":1,"files":{p:integrity.blob_sha(b) for p,b in sorted(files.items())}},indent=2)+"\n",encoding="utf-8")

def set_version(root,new):
    old=(root/"VERSION").read_text().strip()
    (root/"VERSION").write_text(new+"\n")
    skill=root/"SKILL.md"
    skill.write_text(skill.read_text().replace(f'version: "{old}"',f'version: "{new}"'))

class PackageTest(unittest.TestCase):
    def test_real_package(self):
        files = integrity.read_local(ROOT)
        report = integrity.validate(files)
        self.assertEqual(report["route_count"], json.loads(files["references/routes.json"])["workflow_count"])
        self.assertIn("prompts/02-product-planning-architecture/2.4-business-financial-modelling-and-decision-support.md", report["pins"])

    def test_workflow_count_must_match_release(self):
        files = integrity.read_local(ROOT)
        wrong = "2.6.0" if len(json.loads(files["references/routes.json"])["prompts"]) == 53 else "2.5.1"
        current = files["VERSION"].strip()
        files["VERSION"] = (wrong + "\n").encode()
        files["SKILL.md"] = files["SKILL.md"].replace(current, wrong.encode())
        files[integrity.MANIFEST] = json.dumps({"schema_version": 1, "files": {
            p: integrity.blob_sha(b) for p, b in files.items() if p != integrity.MANIFEST
        }}).encode()
        with self.assertRaisesRegex(ValueError, "complete workflows"):
            integrity.validate(files)

    def test_offline_guidance_coverage(self):
        files=integrity.read_local(ROOT)
        prompts=set(integrity.validate(files)["pins"])
        indexed={p.relative_to(ROOT).as_posix() for p in guidance.load_sources(ROOT,"all")}
        self.assertTrue(prompts <= indexed)
        for source in sorted(prompts | {"SKILL.md", "references/routing-rules.md"}):
            for ref in re.findall(r"references/[a-z0-9_-]+[.]md",files[source].decode()):
                self.assertIn(ref,indexed,f"{source} refers to unindexed guidance {ref}")

    def test_everyday_search(self):
        for query, source in [
            ("audio editing", "/11.3-"), ("editing audio", "/11.3-"),
            ("How do I install?", "update-policy.md"), ("update my skills", "update-policy.md"),
            ("rollback Super Skills", "update-policy.md"), ("how to upgrade super skills", "update-policy.md"),
            ("reusable templates", "creative-references.md"), ("show past designs", "creative-references.md"),
            ("Browse our previous posters", "creative-references.md"), ("video editing", "/11.2-"),
            ("contract templates", "/1.3-"), ("design system", "/3.2-"),
            ("sound design", "/11.3-"), ("same template", "creative-references.md"),
            ("Combine photos and footage", "creative-references.md"),
            ("How do I plan a Reel?", "creative-references.md"),
            ("Character sheet", "creative-references.md"),
            ("AI video budget", "specialist-policy.md"),
            ("Video job recovery", "specialist-policy.md"),
            ("Mixed footage", "sound-and-picture.md"),
            ("Edit my vlog", "creative-references.md"), ("Solo filming", "creative-references.md"),
            ("Make a Short", "creative-references.md"), ("Avatar video", "creative-references.md"),
            ("Carousel text", "creative-references.md"),
            ("Make a seamless carousel", "creative-references.md"), ("Continuous collage", "creative-references.md"),
            ("Feed overlay", "creative-references.md"), ("Social media safe areas", "creative-references.md"),
            ("Reel cover crop", "creative-references.md"), ("Motion tracking", "sound-and-picture.md"),
            ("Location audio", "sound-and-picture.md"), ("Footage continuity", "sound-and-picture.md"),
            ("Match cut", "sound-and-picture.md"), ("Text behind a moving subject", "sound-and-picture.md"),
            ("Rea Video", "specialist-policy.md"), ("Shot map", "specialist-policy.md"),
            ("Check exported subtitles", "sound-and-picture.md"), ("Subtitle export", "sound-and-picture.md"),
            ("Animated captions", "sound-and-picture.md"), ("Video overlays", "sound-and-picture.md"),
        ]:
            with self.subTest(query=query):
                first = guidance.search(ROOT, query, limit=1)[0]
                self.assertIn(source, first["path"])
                original = (ROOT / first["path"]).read_text(encoding="utf-8").splitlines()
                self.assertEqual(original[first["line"]-1].strip()[:320], first["excerpt"])

    def test_search_preserves_scope_and_qualifiers(self):
        for query in ("install my app", "update my website", "reusable contract templates",
                      "video editing for creator ads", "show my design system files",
                      "image safe area in my app", "feed overlay for a website", "motion tracking budget",
                      "website carousel", "seamless carousel ad budget", "match cut in my app",
                      "vlog sponsorship contract", "reel post caption", "animated captions for an app",
                      "subtitle export pricing", "check post captions", "check captions", "shot map of a website", "Rea Video subscription",
                      "storyboard for a creator ad", "AI video budget for a website"):
            self.assertFalse(guidance.related_phrase(query))
        for query, scope in [("audio editing", "references"), ("show past designs", "prompts")]:
            hits = guidance.search(ROOT, query, scope=scope)
            self.assertTrue(hits)
            self.assertTrue(all(hit["path"].startswith(scope + "/") for hit in hits))
        self.assertEqual(guidance.search(ROOT, "   "), [])

    def test_editorial_guidance_lookup(self):
        for query, expected in [
            ("mixed site", "website-content-strategy.md"),
            ("meaning preservation", "content-quality-acceptance.md"),
            ("opening menu", "creative-writing.md"),
            ("initial views", "instagram-organic.md"),
            ("creative comparison", "marketing-evidence-experiment-acceptance.md"),
            ("campaign delivery checks", "marketing-execution-handoff-acceptance.md"),
        ]:
            with self.subTest(query=query):
                matches = guidance.search(ROOT, query, scope="references")
                self.assertIn("references/" + expected, [hit["path"] for hit in matches])

    def test_audio_has_one_owner_and_no_exclusion(self):
        rules = (ROOT / "references/routing-rules.md").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"^\|[^|]+\| 11\.3 \|", rules, re.M)), 1)
        exclusions = rules.split("## Explicit non-owners", 1)[1].split("\n## ", 1)[0]
        self.assertNotRegex(exclusions.lower(), r"\b(audio|sound|11\.3)\b")

    def test_audio_route_cannot_be_silently_retired(self):
        files = integrity.read_local(ROOT)
        path = "references/routes.json"
        routes = json.loads(files[path])
        audio = next(row for row in routes["prompts"] if row["id"] == "11.3")
        routes["prompts"].remove(audio)
        routes["workflow_count"] -= 1
        files[path] = json.dumps(routes).encode()
        del files[audio["file"]]
        files["CATALOGUE.md"] = b"".join(
            line for line in files["CATALOGUE.md"].splitlines(True)
            if audio["file"].encode() not in line)
        groups = json.loads(files[integrity.DISCOVERY])
        for group in groups:
            if "11.3" in group["workflows"]:
                group["workflows"].remove("11.3")
        files[integrity.DISCOVERY] = json.dumps(groups).encode()
        files[integrity.MANIFEST] = json.dumps({"schema_version": 1, "files": {
            p: integrity.blob_sha(b) for p, b in files.items() if p != integrity.MANIFEST
        }}).encode()
        with self.assertRaisesRegex(ValueError, r"Missing established workflow IDs: 11\.3"):
            integrity.validate(files)

    def test_production_and_interaction_lookup(self):
        for query, expected in [
            ("sync drift", "sound-and-picture.md"),
            ("mono compatibility", "sound-and-picture.md"),
            ("animated preloader", "design-quality-acceptance.md"),
            ("sliding indicator", "design-quality-acceptance.md"),
        ]:
            with self.subTest(query=query):
                hits = guidance.search(ROOT, query, scope="references")
                self.assertEqual(hits[0]["path"], "references/" + expected)

    def test_discovery_and_measurement_lookup(self):
        for query, expected in [
            ("citation share", "seo-url-acceptance.md"),
            ("onward transmission", "journey-measurement.md"),
            ("native app", "journey-measurement.md"),
            ("device hub", "device-and-responsive-testing.md"),
            ("split view", "device-and-responsive-testing.md"),
            ("upgrade in place", "device-and-responsive-testing.md"),
        ]:
            with self.subTest(query=query):
                matches = guidance.search(ROOT, query, scope="references")
                self.assertIn("references/" + expected, [hit["path"] for hit in matches])

    def test_creative_reference_lookup(self):
        for query in ("same template", "visual catalogue", "different style", "after retiming"):
            with self.subTest(query=query):
                hits = guidance.search(ROOT, query, scope="references")
                self.assertIn("references/creative-references.md", [h["path"] for h in hits])

    def test_engineering_and_cost_lookup(self):
        for query, expected in [
            ("technical debt", "engineering-change-review.md"),
            ("test selection", "engineering-change-review.md"),
            ("SDK retries", "project-budget.md"),
            ("hard spending limit", "project-budget.md"),
            ("live prices", "technology-selection.md"),
            ("customer mix", "technology-selection.md"),
            ("premium trial features", "technology-selection.md"),
            ("package profitability", "financial-model-checks.md"),
            ("founder capacity", "financial-model-checks.md"),
            ("self-service", "financial-model-checks.md"),
        ]:
            with self.subTest(query=query):
                matches = guidance.search(ROOT, query, scope="references")
                self.assertIn("references/" + expected, [hit["path"] for hit in matches])

    def test_continuity_lookup(self):
        for query in ("resume project", "pick up where we left off", "fresh chat",
                      "conflicting records", "changed requirements", "late receipt"):
            with self.subTest(query=query):
                hits = guidance.search(ROOT, query, scope="references")
                self.assertEqual(hits[0]["path"], "references/project-continuity-and-review.md")

    def test_continuity_lookup_keeps_qualifiers(self):
        for query in ("resume project budget", "late receipt tax", "fresh chat widget"):
            self.assertEqual(guidance.related_phrase(query), "")
        self.assertTrue(all(hit["path"].startswith("prompts/") for hit in
                            guidance.search(ROOT, "resume project", scope="prompts")))

    def test_privacy_and_recovery_lookup(self):
        for query, expected in [
            ("rights request", "privacy-and-data-governance.md"),
            ("restore point", "release-slo-gate-acceptance.md"),
        ]:
            with self.subTest(query=query):
                matches = guidance.search(ROOT, query, scope="references")
                self.assertIn("references/" + expected, [hit["path"] for hit in matches])

    def test_missing_and_changed_file(self):
        files=integrity.read_local(ROOT)
        files.pop("LICENSE")
        with self.assertRaises(ValueError):
            integrity.validate(files)
        files=integrity.read_local(ROOT)
        files["README.md"]+=b"tampered"
        with self.assertRaises(ValueError):
            integrity.validate(files)

    def test_unknown_route_source_even_with_refreshed_manifest(self):
        files=integrity.read_local(ROOT)
        routes=json.loads(files["references/routes.json"])
        routes["prompts"][0]["optional_external_sources"]=["R999"]
        files["references/routes.json"]=json.dumps(routes).encode()
        files[integrity.MANIFEST]=json.dumps({"schema_version":1,"files":{p:integrity.blob_sha(b) for p,b in files.items() if p!=integrity.MANIFEST}}).encode()
        with self.assertRaisesRegex(ValueError,"Unresolved optional"):
            integrity.validate(files)

    def test_origin_allowlist(self):
        for value in ("https://github.com/arpitexplores/super-skills.git","git@github.com:arpitexplores/super-skills.git"):
            self.assertTrue(updater.trusted_remote(value))
        for value in ("https://github.com/arpitexplores/skills-super","https://github.com/example-org/another-skill",
                      "https://github.com.evil.test/arpitexplores/super-skills","https://user@github.com/arpitexplores/super-skills",
                      "file:///tmp/fake","https://github.com:444/arpitexplores/super-skills"):
            self.assertFalse(updater.trusted_remote(value))

class BundleTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name).resolve()
        self.live = base / "skills"
        self.state = base / ".super-skills-state"
        self.files = integrity.read_local(ROOT)
        updater.stage_copy(base, self.files, False)
        self.source = base / updater.CORE
        self.name = next(iter(integrity.discovery_entries(self.files)))
        self.entry = self.live / self.name / "SKILL.md"

    def invoke(self, action, *extra):
        argv = [action, "--skills", str(self.live)]
        if action in ("apply", "preview"):
            argv.extend(["--source", str(self.source), "--sha256", updater.folder_pin(self.source)])
        with redirect_stdout(StringIO()) as log:
            self.assertEqual(updater.bundle_cli(argv + list(extra)), 0)
        return log.getvalue()

    def newer(self):
        set_version(self.source, "90.0.1")
        manifest(self.source)

    def test_shortcuts_export_the_reviewed_metadata(self):
        entries = integrity.discovery_entries(self.files)
        for row in json.loads(self.files[integrity.DISCOVERY]):
            with self.subTest(name=row["name"]):
                text = entries[row["name"]].decode()
                front = text.split("---\n", 2)[1]
                description = json.loads(re.search(r"^description: (.+)$", front, re.M)[1])
                self.assertTrue(description.startswith(row["description"]))
                self.assertIn("Skip unrelated requests", description)
                self.assertIn(", ".join(row["workflows"]), text)
                self.assertIn("../super-skills/SKILL.md", text)

    def test_cross_group_collision_and_missing_owner(self):
        for duplicate in (True, False):
            rows = json.loads(self.files[integrity.DISCOVERY])
            group = next(row for row in rows if len(row["workflows"]) > 1)
            other = next(row for row in rows if row is not group)
            if duplicate:
                other["workflows"].append(group["workflows"][0])
            else:
                group["workflows"].pop()
            with self.assertRaisesRegex(ValueError, "exactly once"):
                integrity.discovery_entries({**self.files, integrity.DISCOVERY: json.dumps(rows).encode()})

    def test_invalid_discovery(self):
        for key, bad in (("name", "../bad-super-skills"), ("name", "a"*60+"-super-skills"),
                         ("workflows", ["1.1", "1.1"]), ("workflows", ["42.1"]),
                         ("description", "x\ny")):
            rows = json.loads(self.files[integrity.DISCOVERY])
            rows[0][key] = bad
            with self.assertRaises(ValueError):
                integrity.discovery_entries({**self.files, integrity.DISCOVERY: json.dumps(rows).encode()})

    def test_preview_and_refusal_leave_no_files(self):
        self.assertIn("PREVIEW ONLY", self.invoke("preview"))
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("apply", "--sha256", "a"*64)
        self.assertFalse(self.live.exists())
        self.assertFalse(self.state.exists())

    def test_cycle_and_retention(self):
        self.live.mkdir()
        other = self.live / "other"
        other.write_bytes(b"keep")
        self.invoke("apply")
        self.invoke("check")
        first = self.entry.read_bytes()
        self.assertIn("ALREADY CURRENT", self.invoke("apply"))
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("rollback")
        self.newer()
        self.invoke("apply")
        self.assertNotEqual(first, self.entry.read_bytes())
        self.invoke("rollback")
        self.assertEqual(first, self.entry.read_bytes())
        self.invoke("check")
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("rollback")
        self.assertEqual(other.read_bytes(), b"keep")

    def test_renamed_shortcut_is_removed_and_restored(self):
        self.invoke("apply")
        self.newer()
        index = self.source / integrity.DISCOVERY
        groups = json.loads(index.read_bytes())
        groups[0]["name"] = "renamed-entry-super-skills"
        index.write_text(json.dumps(groups))
        manifest(self.source)
        self.assertIn("REMOVE " + self.name, self.invoke("preview"))
        self.invoke("apply")
        self.assertFalse(self.entry.parent.exists())
        self.invoke("rollback")
        self.assertTrue(self.entry.is_file())
        self.assertFalse((self.live / groups[0]["name"]).exists())

    def test_unmanaged_copy_and_git(self):
        self.live.mkdir()
        updater.stage_copy(self.live, self.files, False)
        core = self.live / updater.CORE
        pin = updater.folder_pin(core)
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("apply")
        (core / ".git").mkdir()
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("apply", "--from-sha256", pin)
        (core / ".git").rmdir()
        self.invoke("apply", "--from-sha256", pin)
        self.invoke("rollback")
        self.assertEqual(set(self.live.iterdir()), {core})
        self.assertEqual(updater.folder_pin(core), pin)

    def test_collision_and_local_changes(self):
        self.entry.parent.mkdir(parents=True)
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("apply")
        self.entry.parent.rmdir()
        self.invoke("apply")
        self.entry.write_bytes(b"custom")
        for action in ("preview", "apply", "check", "rollback"):
            with self.assertRaises(updater.UpdateRefused):
                self.invoke(action)
            self.assertEqual(self.entry.read_bytes(), b"custom")

    def test_refuse_links_and_stale_folders(self):
        self.invoke("apply")
        stale = self.live / "old-super-skills"
        stale.mkdir()
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("check")
        stale.rmdir()
        self.entry.unlink()
        self.entry.symlink_to(self.source / "SKILL.md")
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("apply")

    def test_restoration_on_error(self):
        self.invoke("apply")
        first = self.entry.read_bytes()
        self.newer()
        move = updater.move_checked

        def fail(src, dst, pin):
            if dst == self.live / updater.CORE and src.parent.name == "new":
                raise OSError("injected move failure")
            move(src, dst, pin)

        with patch.object(updater, "move_checked", fail), self.assertRaises(OSError):
            self.invoke("apply")
        self.invoke("check")
        self.assertEqual(first, self.entry.read_bytes())

    def test_interruption_and_recovery(self):
        self.invoke("apply")
        self.newer()
        original = updater.verify_backup
        with patch.object(updater, "verify_backup") as verify:
            def stop(job):
                if job.name == "pending":
                    raise OSError("interrupted")
                return original(job)
            verify.side_effect = stop
            with patch.object(updater, "restore_interrupted", side_effect=OSError("power loss")), self.assertRaises(OSError):
                self.invoke("apply")
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("apply")
        self.invoke("recover")
        self.invoke("check")
        self.assertEqual(updater.strict_core(self.live / updater.CORE), self.files)

    def test_lock_and_unsafe_receipt(self):
        self.invoke("apply")
        with updater.bundle_lock(self.state), self.assertRaises(updater.UpdateRefused):
            self.invoke("apply")
        path = self.state / "previous" / updater.PLAN
        plan = json.loads(path.read_bytes())
        plan["after"]["../bad-super-skills"] = "0"*64
        path.write_text(json.dumps(plan))
        with self.assertRaises(updater.UpdateRefused):
            self.invoke("check")

    def test_corrupt_backup_and_downgrade(self):
        self.invoke("apply")
        self.newer()
        self.invoke("apply")
        set_version(self.source, "90.0.0")
        manifest(self.source)
        with self.assertRaisesRegex(updater.UpdateRefused, "downgrade"):
            self.invoke("apply")
        backup = self.state / "previous" / "old" / self.name / "SKILL.md"
        backup.write_text("manual edit")
        for action in ("check", "apply", "rollback"):
            with self.assertRaises(updater.UpdateRefused):
                self.invoke(action)


class UpdateTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        base=Path(self.tmp.name)
        self.remote=base/"remote.git"
        self.src=base/"source"
        self.checkout=base/"installation"
        self.src.mkdir()
        cmd(base,"init","--bare",str(self.remote))
        for path,data in integrity.read_local(ROOT).items():
            p=self.src/path
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)
        set_version(self.src,"2.6.0")
        manifest(self.src)
        cmd(self.src,"init","-b","main")
        cmd(self.src,"config","user.name","Fixture")
        cmd(self.src,"config","user.email","fixture@example.test")
        cmd(self.src,"add","-A")
        cmd(self.src,"commit","-m","Initial")
        cmd(self.src,"tag","v2.6.0")
        cmd(self.src,"remote","add","origin",str(self.remote))
        cmd(self.src,"push","origin","main","--tags")
        cmd(base,"clone","--branch","main",str(self.remote),str(self.checkout))
        self.first=cmd(self.checkout,"rev-parse","HEAD")
        p=patch.object(updater,"trusted_remote",side_effect=lambda url:url==str(self.remote))
        p.start(); self.addCleanup(p.stop)

    def publish(self, change=None, refresh=True):
        set_version(self.src,"2.6.1")
        if change:
            change()
        if refresh:
            manifest(self.src)
        cmd(self.src,"add","-A")
        cmd(self.src,"commit","-m","New version")
        cmd(self.src,"tag","v2.6.1")
        cmd(self.src,"push","origin","main","--tags")
        return cmd(self.src,"rev-parse","HEAD")

    def assert_unchanged(self):
        self.assertEqual(cmd(self.checkout,"rev-parse","HEAD"),self.first)

    def run_cli(self, *args):
        stdout, stderr = StringIO(), StringIO()
        script = self.checkout / "scripts" / "update_super_skills.py"
        with patch.object(updater, "__file__", str(script)), patch.object(sys, "argv", [str(script), *args]), \
                redirect_stdout(stdout), redirect_stderr(stderr):
            return updater.main(), stdout.getvalue(), stderr.getvalue()

    def assert_failed_checkout(self, result, cause, start, intended, observed, worktree, *, previous, last):
        code, stdout, stderr = result
        self.assertEqual(code, 2)
        self.assertNotIn("UPDATED:", stdout)
        self.assertNotIn("ROLLED BACK:", stdout)
        self.assertEqual(stderr.splitlines(), [
            f"FAILED: {cause}", f"Starting commit: {start}", f"Intended commit: {intended}",
            f"Observed HEAD: {observed}", f"Worktree: {worktree}",
            f"{updater.PREVIOUS}: {previous}", f"{updater.LAST}: {last}",
        ])

    def test_apply_and_rollback(self):
        def replace_validator():
            (self.src / "scripts" / "validate_super_skills.py").write_text("raise SystemExit(41)\n")
        target=self.publish(replace_validator)
        code, _, stderr = self.run_cli("--apply", "--tag", "v2.6.1", "--commit", target, "--allow-prompt-changes")
        self.assertEqual((code, stderr), (0, ""))
        self.assertEqual(cmd(self.checkout,"rev-parse","HEAD"),target)
        self.assertEqual(updater.rollback(self.checkout),0)
        self.assert_unchanged()

    def test_post_update_validation_failure_and_recovery_preflight(self):
        target = self.publish()
        read_local = integrity.read_local

        def invalid_read(root):
            files = read_local(root)
            if files["VERSION"].strip() == b"2.6.1":
                files["README.md"] += b"invalid package read"
            return files

        with patch.object(integrity, "read_local", invalid_read):
            result = self.run_cli("--apply", "--tag", "v2.6.1", "--commit", target)
            self.assert_failed_checkout(
                result, "Update: Local package validation failed: Package hash mismatch: README.md",
                self.first, target, target, "clean", previous=self.first, last=target,
            )
            code, _, stderr = self.run_cli("--rollback")
            self.assertEqual(code, 2)
            self.assertTrue(stderr.startswith("REFUSED: Local package validation failed: "))
            self.assertEqual(cmd(self.checkout, "rev-parse", "HEAD"), target)
        self.assertEqual(updater.rollback(self.checkout), 0)
        self.assert_unchanged()

    def test_last_update_reference_failure_after_merge(self):
        target = self.publish()
        git = updater.git

        def fail_last_ref(root, *args, **kwargs):
            if args[:2] == ("update-ref", updater.LAST):
                raise updater.UpdateRefused("fixture last-update write failed")
            return git(root, *args, **kwargs)

        with patch.object(updater, "git", fail_last_ref):
            result = self.run_cli("--apply", "--tag", "v2.6.1", "--commit", target)
        self.assert_failed_checkout(
            result, "Update: fixture last-update write failed",
            self.first, target, target, "clean", previous=self.first, last="missing",
        )
        self.assertEqual(cmd(self.checkout, "rev-parse", "HEAD"), target)

    def test_failure_after_rollback_reset(self):
        target = self.publish()
        self.assertEqual(updater.perform(self.checkout, True, "v2.6.1", target), 0)
        git = updater.git

        def edit_after_reset(root, *args, **kwargs):
            result = git(root, *args, **kwargs)
            if args[0] == "reset":
                (root / "README.md").write_text("fixture local change")
            return result

        with patch.object(updater, "git", edit_after_reset):
            result = self.run_cli("--rollback")
        self.assert_failed_checkout(
            result, "Rollback: Local changes or untracked files exist",
            target, self.first, self.first, "dirty", previous=self.first, last=target,
        )
        self.assert_unchanged()
        self.assertEqual((self.checkout / "README.md").read_text(), "fixture local change")

    def test_unavailable_checkout_inspection(self):
        target = self.publish()
        git = updater.git
        merge_attempted = False

        def fail_inspection(root, *args, **kwargs):
            nonlocal merge_attempted
            if args[0] == "merge":
                git(root, *args, **kwargs)
                merge_attempted = True
                raise OSError("fixture failure after merge")
            if merge_attempted and (args == ("rev-parse", "--verify", "HEAD")
                                    or args[:2] == ("--no-optional-locks", "status")):
                raise PermissionError("fixture checkout inspection denied")
            if args[0] == "for-each-ref" and args[-1] == updater.PREVIOUS:
                return subprocess.CompletedProcess(args, 0, b"", b"fixture reference read warning")
            return git(root, *args, **kwargs)

        with patch.object(updater, "git", fail_inspection):
            result = self.run_cli("--apply", "--tag", "v2.6.1", "--commit", target)
        self.assert_failed_checkout(
            result, "Update: fixture failure after merge",
            self.first, target, "unknown", "unknown", previous="unknown", last="missing",
        )
        self.assertEqual(cmd(self.checkout, "rev-parse", "HEAD"), target)
        self.assertEqual(cmd(self.checkout, "rev-parse", updater.PREVIOUS), self.first)

    def test_check_only(self):
        self.publish()
        self.assertEqual(updater.perform(self.checkout),0)
        self.assert_unchanged()

    def checkout_state(self):
        return {str(path.relative_to(self.checkout)): path.read_bytes()
                for path in self.checkout.rglob("*") if path.is_file()}

    def test_preview_without_pin_changes_does_not_apply(self):
        def replace_validator():
            (self.src / "scripts" / "validate_super_skills.py").write_text("raise SystemExit(41)\n")

        target = self.publish(replace_validator)
        before = self.checkout_state()
        code, stdout, stderr = self.run_cli("--preview", "--tag", "v2.6.1", "--commit", target)
        self.assertEqual((code, stderr), (0, ""))
        self.assertIn("Target release: v2.6.1 " + target, stdout)
        self.assertIn("Changed workflow pins: 0", stdout)
        self.assertIn("PREVIEW ONLY", stdout)
        self.assertEqual(self.checkout_state(), before)

    def test_preview_reports_pin_changes_and_refuses_wrong_commit(self):
        target = self.publish(self.change_workflow_pin)
        before = self.checkout_state()
        code, stdout, stderr = self.run_cli("--preview", "--tag", "v2.6.1", "--commit", target)
        self.assertEqual((code, stderr), (0, ""))
        self.assertIn("Changed workflow pins: 1", stdout)
        self.assertIn("prompts/01-client-engagement-commercial/1.1-", stdout)
        code, _, stderr = self.run_cli("--preview", "--tag", "v2.6.1", "--commit", self.first)
        self.assertEqual(code, 2)
        self.assertIn("Release tag does not match", stderr)
        self.assertEqual(self.checkout_state(), before)

    def test_wrong_commit(self):
        self.publish()
        with self.assertRaisesRegex(updater.UpdateRefused,"does not match"):
            updater.perform(self.checkout,True,"v2.6.1",self.first)
        self.assert_unchanged()

    def test_dirty_checkout(self):
        target=self.publish()
        (self.checkout/"README.md").write_text("local change")
        with self.assertRaisesRegex(updater.UpdateRefused,"Local changes"):
            updater.perform(self.checkout,True,"v2.6.1",target)
        self.assert_unchanged()

    def test_invalid_manifest(self):
        target=self.publish(refresh=False)
        with self.assertRaisesRegex(updater.UpdateRefused,"hash mismatch"):
            updater.perform(self.checkout,True,"v2.6.1",target)
        self.assert_unchanged()

    def test_previous_identity_refused(self):
        def change():
            p=self.src/"SKILL.md"
            p.write_text(p.read_text().replace("name: super-skills","name: another-skill"))
        target=self.publish(change)
        with self.assertRaisesRegex(updater.UpdateRefused,"identity"):
            updater.perform(self.checkout,True,"v2.6.1",target)
        self.assert_unchanged()

    def change_workflow_pin(self):
        routes_path = self.src / "references/routes.json"
        routes = json.loads(routes_path.read_text())
        item = routes["prompts"][0]
        target = self.src / item["file"]
        target.write_bytes(target.read_bytes() + b"\nApproved fixture change.\n")
        item["git_blob_sha"] = integrity.blob_sha(target.read_bytes())
        routes_path.write_text(json.dumps(routes, indent=2))

    def test_apply_updates_verified_workflow_and_reports_changed_pin(self):
        target = self.publish(self.change_workflow_pin)
        code, stdout, stderr = self.run_cli("--apply", "--tag", "v2.6.1", "--commit", target)
        self.assertEqual((code, stderr), (0, ""))
        self.assertIn("Changed workflow pins: 1", stdout)
        self.assertIn("prompts/01-client-engagement-commercial/1.1-", stdout)
        self.assertEqual(cmd(self.checkout, "rev-parse", "HEAD"), target)
        self.assertEqual(cmd(self.checkout, "rev-parse", updater.PREVIOUS), self.first)

    def test_apply_refuses_invalid_workflow_pin_with_valid_manifest(self):
        def change_workflow_without_pin():
            routes = json.loads((self.src / "references/routes.json").read_text())
            workflow = self.src / routes["prompts"][0]["file"]
            workflow.write_bytes(workflow.read_bytes() + b"\nUnpinned fixture change.\n")

        target = self.publish(change_workflow_without_pin)
        code, _, stderr = self.run_cli("--apply", "--tag", "v2.6.1", "--commit", target)
        self.assertEqual(code, 2)
        self.assertIn("Workflow hash mismatch", stderr)
        self.assert_unchanged()

    def test_rollback_refuses_unrecorded_head(self):
        with self.assertRaises(updater.UpdateRefused):
            updater.rollback(self.checkout)
        self.assert_unchanged()

    def test_ignored_collision_refused(self):
        target=self.publish()
        exclude=self.checkout/".git/info/exclude"
        exclude.write_text("extra.txt\n")
        (self.checkout/"extra.txt").write_text("local file")
        with self.assertRaisesRegex(updater.UpdateRefused,"Unexpected file"):
            updater.perform(self.checkout,True,"v2.6.1",target)
        self.assert_unchanged()
        self.assertEqual((self.checkout/"extra.txt").read_text(),"local file")

if __name__=="__main__":
    unittest.main(verbosity=2)
