#!/usr/bin/env python3
"""Explicit versioned Git and copied installation updates for the public Super Skills package.

Python 3.9+. Git mode checks the official origin. Bundle mode uses verified local files.
"""
from __future__ import annotations
import argparse
from contextlib import contextmanager
import hashlib
import json
import shutil
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import os
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
import validate_super_skills as integrity

TRUSTED_REPOSITORY = "arpitexplores/super-skills"
TRUSTED_BRANCH = "main"
PREVIOUS = "refs/super-skills/previous-good"
LAST = "refs/super-skills/last-update"
FETCHED = "refs/super-skills/fetched-release"
MAIN = "refs/remotes/origin/main"
TAG = re.compile(r"v(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)")
COMMIT = re.compile(r"[a-f0-9]{40}")

class UpdateRefused(Exception):
    pass

class CheckoutFailure(UpdateRefused):
    """A checkout operation failed after mutation may have started."""

def require(ok, message):
    if not ok:
        raise UpdateRefused(message)

def git(root, *args, check=True):
    r = subprocess.run(["git","-C",str(root),"-c","core.hooksPath="+os.devnull,
                        "-c","core.fsmonitor=false","-c","submodule.recurse=false",*args],
                       stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=False,
                       env={**os.environ,"GIT_TERMINAL_PROMPT":"0"})
    if check and r.returncode:
        raise UpdateRefused("Git operation failed: "+args[0]+"; check access and repository state")
    return r

def output(root,*args):
    return git(root,*args).stdout.decode("utf-8","strict").strip()

def observe(root, *args):
    try:
        result = git(root, *args, check=False)
        if result.returncode == 0 and not result.stderr:
            return result.stdout.decode("utf-8", "strict").strip()
    except (OSError, UnicodeError):
        pass
    return None

def observed_ref(root, ref):
    listing = observe(root, "for-each-ref", "--format=%(refname) %(objectname)", ref)
    if listing is None:
        return "unknown"
    for line in listing.splitlines():
        name, _, oid = line.partition(" ")
        if name == ref:
            return oid if COMMIT.fullmatch(oid) else "unknown"
    return "missing"

def checkout_failure(root, action, start, target, error):
    head = observe(root, "rev-parse", "--verify", "HEAD") or "unknown"
    status = observe(root, "--no-optional-locks", "status", "--porcelain=v1",
                     "--untracked-files=all", "--ignored")
    worktree = "unknown" if status is None else ("dirty" if status else "clean")
    previous = observed_ref(root, PREVIOUS)
    last = observed_ref(root, LAST)
    return CheckoutFailure(
        f"{action}: {error}\n"
        f"Starting commit: {start}\nIntended commit: {target}\nObserved HEAD: {head}\n"
        f"Worktree: {worktree}\n{PREVIOUS}: {previous}\n{LAST}: {last}"
    )

def trusted_remote(url):
    if url in (f"git@github.com:{TRUSTED_REPOSITORY}", f"git@github.com:{TRUSTED_REPOSITORY}.git",
               f"ssh://git@github.com/{TRUSTED_REPOSITORY}", f"ssh://git@github.com/{TRUSTED_REPOSITORY}.git"):
        return True
    try:
        p=urlsplit(url)
        return (p.scheme=="https" and p.hostname=="github.com" and p.username is None and p.password is None
                and p.port is None and not p.query and not p.fragment
                and p.path in (f"/{TRUSTED_REPOSITORY}",f"/{TRUSTED_REPOSITORY}.git"))
    except ValueError:
        return False

def snapshot(root, commit):
    files={}
    total=0
    for entry in git(root,"ls-tree","-r","-z",commit).stdout.split(b"\0"):
        if not entry:
            continue
        meta, rawpath=entry.split(b"\t",1)
        mode,kind,oid=meta.decode("ascii").split()
        path=rawpath.decode("utf-8","strict")
        require(mode=="100644" and kind=="blob" and integrity.allowed(path),"Unexpected fetched file type/path: "+path)
        size=int(output(root,"cat-file","-s",oid))
        total+=size
        require(size<=integrity.MAX_FILE and total<=integrity.MAX_TOTAL,"Fetched package exceeds size limit")
        files[path]=git(root,"cat-file","blob",oid).stdout
    return files

def verified_tree(root,commit):
    try:
        return integrity.validate(snapshot(root,commit))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        raise UpdateRefused("Package validation failed: "+str(e)) from e

def preflight(root):
    root=root.resolve()
    require(Path(output(root,"rev-parse","--show-toplevel")).resolve()==root,"Not the skill's own Git checkout")
    require(output(root,"symbolic-ref","--quiet","--short","HEAD")==TRUSTED_BRANCH,"Expected local main branch")
    require(trusted_remote(output(root,"config","--local","--get","remote.origin.url")) and
            trusted_remote(output(root,"remote","get-url","origin")),"Origin is not the approved public repository")
    require(not output(root,"--no-optional-locks","status","--porcelain=v1","--untracked-files=all"),
            "Local changes or untracked files exist")
    old=output(root,"rev-parse","HEAD")
    try:
        local=integrity.read_local(root)
        integrity.validate(local)
        require(local==snapshot(root,old),"Working package differs from committed package")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        raise UpdateRefused("Local package validation failed: "+str(e)) from e
    return old,verified_tree(root,old)

def ancestor(root,a,b):
    return git(root,"merge-base","--is-ancestor",a,b,check=False).returncode==0

def numeric_version(v):
    return tuple(int(x) for x in v.split("-")[0].split("."))

def fetch_candidate(root, remote, old, old_version, tag, commit):
    require(isinstance(tag,str) and TAG.fullmatch(tag) and isinstance(commit,str) and COMMIT.fullmatch(commit),
            "Supply a stable tag and exact 40-character commit")
    git(root,"fetch","--no-tags","--no-recurse-submodules",remote,
        "+refs/heads/main:"+MAIN, "+refs/tags/"+tag+":"+FETCHED)
    target=output(root,"rev-parse",FETCHED+"^{commit}")
    require(target==commit,"Release tag does not match the approved commit")
    require(ancestor(root,target,MAIN),"Release is not on public main")
    require(ancestor(root,old,target),"Upstream is not a fast-forward descendant")
    report=verified_tree(root,target)
    require(report["version"]==tag[1:],"Release version and tag disagree")
    if old!=target:
        require(numeric_version(report["version"])>=numeric_version(old_version),"Downgrade requires recorded rollback")
        require(report["version"]!=old_version,"Same version points to a different commit")
    return target,report

def report_pin_changes(old_pins, new_pins):
    changed = sorted(path for path in old_pins.keys() | new_pins.keys()
                     if old_pins.get(path) != new_pins.get(path))
    print("Changed workflow pins:", len(changed))
    for path in changed:
        print(" ", path)

def preview(root, tag, commit):
    old,old_report=preflight(root)
    remote=output(root,"remote","get-url","origin")
    with TemporaryDirectory(prefix="super-skills-preview-") as directory:
        staging=Path(directory)
        git(staging,"init","--bare","--quiet")
        require(trusted_remote(output(staging,"ls-remote","--get-url",remote)),
                "Preview origin is not the approved public repository")
        target,report=fetch_candidate(staging,remote,old,old_report["version"],tag,commit)
        files=output(staging,"diff","--no-ext-diff","--name-only",old,target).splitlines()
    print("Installed version:",old_report["version"],old)
    print("Target release:",tag,target)
    if old==target:
        print("ALREADY CURRENT")
        return 0
    print("Changed package files:",len(files))
    report_pin_changes(old_report["pins"], report["pins"])
    print("PREVIEW ONLY: the installation and its Git refs were not changed")
    return 0

def perform(root, apply=False, tag=None, commit=None):
    root=root.resolve()
    old,old_report=preflight(root)
    print("Installed version:",old_report["version"],old)
    if not apply:
        require(not tag and not commit,"Update arguments require --preview or --apply")
        print("CHECK ONLY: local integrity passed; no remote lookup or change")
        return 0
    target,report=fetch_candidate(root,"origin",old,old_report["version"],tag,commit)
    if old==target:
        print("ALREADY CURRENT")
        return 0
    again,_=preflight(root)
    require(again==old,"Checkout changed during preflight")
    try:
        git(root,"update-ref",PREVIOUS,old)
        git(root,"merge","--ff-only","--no-edit",target)
        git(root,"update-ref",LAST,target)
        now,actual=preflight(root)
        require(now==target and actual["version"]==report["version"],"Post-update verification failed")
    except (UpdateRefused, OSError, ValueError) as error:
        raise checkout_failure(root, "Update", old, target, error) from error
    print("UPDATED:",old,"->",target)
    print("VALIDATED:",actual["route_count"],"workflows; no newly fetched scripts executed")
    report_pin_changes(old_report["pins"], actual["pins"])
    return 0

def rollback(root):
    root=root.resolve()
    current,_=preflight(root)
    last=output(root,"rev-parse","--verify",LAST)
    previous=output(root,"rev-parse","--verify",PREVIOUS)
    require(current==last and ancestor(root,previous,current),"Checkout no longer matches the recorded update")
    verified_tree(root,previous)
    again,_=preflight(root)
    require(again==current,"Checkout changed during rollback preflight")
    try:
        git(root,"reset","--hard",previous)
        actual,_=preflight(root)
        require(actual==previous,"Rollback verification failed")
    except (UpdateRefused, OSError, ValueError) as error:
        raise checkout_failure(root, "Rollback", current, previous, error) from error
    print("ROLLED BACK:",current,"->",previous)
    return 0

# Copied installations. The Git checkout path above remains independent.
CORE = "super-skills"
PLAN = "transaction.json"


def exists(path):
    return os.path.lexists(path)


def plain_dir(path):
    require(path.is_dir() and not path.is_symlink() and path.resolve() == path,
            f"Expected an ordinary directory: {path}")


def strict_core(path):
    plain_dir(path)
    require(not exists(path / ".git"), "Git checkout detected. Use the Git updater.")
    files = integrity.read_local(path)
    integrity.validate(files)
    expected = {part for name in files for part in (path / name).parents if path in part.parents}
    require({p for p in path.rglob("*") if p.is_dir()} == expected,
            "Unexpected folders in the installed core")
    return files


def digest(data):
    return hashlib.sha256(data).hexdigest()


def folder_pin(path):
    plain_dir(path)
    if path.name == CORE:
        return digest(strict_core(path)[integrity.MANIFEST])
    entry = path / "SKILL.md"
    require(list(path.iterdir()) == [entry] and entry.is_file() and not entry.is_symlink()
            and entry.stat().st_size <= integrity.MAX_FILE, f"Unexpected entry contents: {path}")
    return digest(entry.read_bytes())


def bundle_pins(files):
    pins = {CORE: digest(files[integrity.MANIFEST])}
    for name, data in integrity.discovery_entries(files).items():
        pins[name] = digest(data)
    return pins


def validate_inventory(pins):
    require(isinstance(pins, dict) and (not pins or CORE in pins), "Invalid bundle inventory")
    for name, pin in pins.items():
        require((name == CORE or integrity.ENTRY.fullmatch(name)) and len(name) <= 64
                and isinstance(pin, str) and re.fullmatch("[a-f0-9]{64}", pin),
                "Unsafe bundle record")


def check_set(root, pins, exclusive=False):
    plain_dir(root)
    validate_inventory(pins)
    if exclusive:
        require({p.name for p in root.iterdir()} == set(pins), "Unexpected recovery contents")
    else:
        for child in root.iterdir():
            if child.name.lower() == CORE or child.name.lower().endswith("-super-skills"):
                require(child.name in pins, f"Unmanaged or stale entry: {child.name}")
    for name, pin in pins.items():
        require(folder_pin(root / name) == pin, f"Modified folder: {name}")
    if len(pins) > 1:
        require(bundle_pins(strict_core(root / CORE)) == pins, "Entry points do not match core")


def stage_copy(root, files, enhanced=True):
    for name, data in files.items():
        target = root / CORE / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    if enhanced:
        for name, data in integrity.discovery_entries(files).items():
            (root / name).mkdir()
            (root / name / "SKILL.md").write_bytes(data)


def build_bundle(root, archive):
    files = integrity.read_local(root)
    integrity.validate(files)
    payload = {f"{CORE}/{name}": data for name, data in files.items()}
    payload.update({f"{name}/SKILL.md": data for name, data in integrity.discovery_entries(files).items()})
    with ZipFile(archive, "x") as out:
        for name, data in sorted(payload.items()):
            item = ZipInfo(name)
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            out.writestr(item, data, compress_type=ZIP_DEFLATED)
    print("BUILT", archive, "SHA-256", digest(archive.read_bytes()))


def read_plan(folder):
    plain_dir(folder)
    record = folder / PLAN
    require(record.is_file() and not record.is_symlink() and record.stat().st_size < 100000,
            "Missing or invalid transaction record")
    plan = json.loads(record.read_bytes())
    require(isinstance(plan, dict) and set(plan) == {"before", "after", "rollback"}
            and isinstance(plan["rollback"], bool), "Invalid transaction record")
    for key in ("before", "after"):
        validate_inventory(plan[key])
    require(plan["after"], "Missing target inventory")
    return plan


def verify_backup(folder):
    plan = read_plan(folder)
    require({p.name for p in folder.iterdir()} == {PLAN, "old", "new"}, "Unknown recovery files")
    check_set(folder / "old", plan["before"], exclusive=True)
    check_set(folder / "new", {}, exclusive=True)
    return plan


def move_checked(src, dst, pin):
    require(not exists(dst), f"Destination occupied: {dst}")
    require(folder_pin(src) == pin, f"Changed before move: {src}")
    src.rename(dst)


def restore_interrupted(live, state):
    job = state / "pending"
    plan = read_plan(job)
    for sub in ("new", "old"):
        plain_dir(job / sub)
    require({p.name for p in job.iterdir()} == {PLAN, "old", "new"}, "Unknown recovery files")
    for sub, inventory in (("old", plan["before"]), ("new", plan["after"])):
        for path in (job / sub).iterdir():
            require(path.name in inventory and folder_pin(path) == inventory[path.name],
                    f"Unrecognised recovery data: {path}")
    # Each step can be resumed.
    for name, pin in plan["after"].items():
        staged = job / "new" / name
        if not exists(staged):
            move_checked(live / name, staged, pin)
    for name, pin in plan["before"].items():
        saved = job / "old" / name
        if exists(saved):
            move_checked(saved, live / name, pin)
    check_set(live, plan["before"])
    check_set(job / "old", {}, exclusive=True)
    check_set(job / "new", plan["after"], exclusive=True)
    require({p.name for p in job.iterdir()} == {PLAN, "old", "new"}, "Unknown recovery files")
    if exists(state / "retired"):
        require(not exists(state / "previous"), "Ambiguous previous version")
        verify_backup(state / "retired")
        (state / "retired").rename(state / "previous")
    job.rename(state / "discard")
    shutil.rmtree(state / "discard")
    print("RECOVERED: starting installation verified")


def change_bundle(live, state, before, after, files, undo):
    job, previous = state / "pending", state / "previous"
    with TemporaryDirectory(dir=state, prefix="stage-") as temp:
        stage = Path(temp)
        (stage / "old").mkdir()
        (stage / "new").mkdir()
        stage_copy(stage / "new", files, len(after) > 1)
        check_set(stage / "new", after, exclusive=True)
        (stage / PLAN).write_text(json.dumps({"before": before, "after": after, "rollback": undo}))
        check_set(live, before)
        require(not exists(job), "Pending installation exists")
        stage.rename(job)
    try:
        for name, pin in before.items():
            move_checked(live / name, job / "old" / name, pin)
        for name in reversed(after):
            move_checked(job / "new" / name, live / name, after[name])
        check_set(live, after)
        verify_backup(job)
        if exists(previous):
            require(verify_backup(previous)["after"] == before, "Previous record changed")
            previous.rename(state / "retired")
        job.rename(previous)
    except BaseException:
        if exists(job):
            restore_interrupted(live, state)
        raise
    print("ROLLED BACK" if undo else "INSTALLED", files["VERSION"].decode().strip(),
          "verified folders:", len(after))
    if exists(state / "retired"):
        verify_backup(state / "retired")
        shutil.rmtree(state / "retired")


@contextmanager
def bundle_lock(state):
    path = state / "lock"
    require(not exists(path) or (path.is_file() and not path.is_symlink()), "Unsafe lock")
    with path.open("a+b") as handle:
        try:
            if os.name == "nt":
                import msvcrt
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise UpdateRefused("Another operation may be running") from exc
        yield


def inspect_bundle(live, state, args, *, preflight_only=False):
    previous = state / "previous"
    require(not exists(state / "pending"), "Interrupted operation. Review before recover.")
    require(not exists(state / "retired") and not exists(state / "discard"),
            "Check for interrupted cleanup before continuing")
    plan = verify_backup(previous) if exists(previous) else None
    before = plan["after"] if plan else {}
    if not plan and exists(live / CORE):
        require(args.from_sha256, "Existing copy needs the previous official --from-sha256")
        before = {CORE: args.from_sha256}
    if args.from_sha256:
        require(before.get(CORE) == args.from_sha256, "Current version does not match")
    if exists(live):
        check_set(live, before)
    else:
        require(not before, "Missing installation")
    if args.action == "check":
        require(plan, "No managed installation")
        print("VERIFIED", (live / CORE / "VERSION").read_text().strip(), len(before),
              "folders and previous inventory", len(plan["before"]))
        return
    undo = args.action == "rollback"
    if undo:
        require(plan and plan["before"] and not plan["rollback"], "No eligible previous version")
        files = strict_core(previous / "old" / CORE)
        after = plan["before"]
    else:
        source = args.source.expanduser().absolute()
        require(live not in source.parents and state not in source.parents
                and source not in (live, state), "Use separate staging outside the installation")
        files = strict_core(source)
        version = files["VERSION"].decode().strip()
        require(TAG.fullmatch("v" + version) and integrity.DISCOVERY in files, "Expected a stable bundle")
        after = bundle_pins(files)
        require(after[CORE] == args.sha256, "Source manifest does not match the verified release")
        if before:
            old = strict_core(live / CORE)
            old_version = old["VERSION"].decode().strip()
            require(numeric_version(version) > numeric_version(old_version)
                    or before[CORE] == after[CORE], "Refusing downgrade or changed same version")
            if not preflight_only:
                report_pin_changes(integrity.validate(old)["pins"], integrity.validate(files)["pins"])
        if preflight_only:
            return
        print("TARGET", live, "version", version, "folders", len(before), "->", len(after))
        for label, names in (("ADD", after.keys() - before.keys()),
                             ("REMOVE", before.keys() - after.keys()),
                             ("REPLACE", [k for k in before if k in after and before[k] != after[k]])):
            if names:
                print(label, ", ".join(sorted(names)))
        if before == after:
            print("ALREADY CURRENT")
            return
        if args.action == "preview":
            print("PREVIEW ONLY")
            return
    change_bundle(live, state, before, after, files, undo)


def bundle_cli(argv):
    parser = argparse.ArgumentParser(description="Manage a copied Super Skills installation")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("build").add_argument("--output", type=Path, required=True)
    for action in ("preview", "apply", "check", "rollback", "recover"):
        command = commands.add_parser(action)
        command.add_argument("--skills", type=Path, required=True)
        if action in ("preview", "apply"):
            command.add_argument("--sha256", required=True, help="Verified release manifest SHA-256")
            command.add_argument("--from-sha256", help="Verified current manifest for initial migration")
            command.add_argument("--source", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args(argv)
    args.from_sha256 = getattr(args, "from_sha256", None)
    if args.action == "build":
        build_bundle(Path(__file__).resolve().parent.parent, args.output)
        return 0
    live = args.skills.expanduser()
    require(live.is_absolute() and live.name == "skills" and live.resolve() == live,
            "Use the absolute, physical path of the skills directory")
    state = live.parent / ".super-skills-state"
    if exists(live):
        plain_dir(live)
    if exists(state):
        plain_dir(state)
        require(all(p.name in {".gitignore", "lock", "pending", "previous", "discard", "retired"}
                    for p in state.iterdir()), "Unrecognised management files")
    if args.action in ("preview", "check"):
        inspect_bundle(live, state, args)
        return 0
    if args.action in ("rollback", "recover"):
        require(exists(state) and exists(live), "Missing installation or recovery data")
    else:
        # Complete read-only preflight before creating a directory or lock.
        inspect_bundle(live, state, args, preflight_only=True)
    state.mkdir(mode=0o700, parents=True, exist_ok=True)
    plain_dir(state)
    with bundle_lock(state):
        ignore = state / ".gitignore"
        if not exists(ignore):
            with ignore.open("xb") as output:
                output.write(b"*\n")
        require(not ignore.is_symlink() and ignore.is_file() and ignore.read_bytes() == b"*\n",
                "Unsafe state directory")
        live.mkdir(exist_ok=True)
        plain_dir(live)
        if args.action == "recover":
            require(exists(state / "pending") and not exists(state / "discard"), "No recoverable operation")
            restore_interrupted(live, state)
        else:
            inspect_bundle(live, state, args)
    return 0


def main():
    if sys.argv[1:2] == ["bundle"]:
        try:
            return bundle_cli(sys.argv[2:])
        except (OSError, UpdateRefused, ValueError, KeyError, TypeError, AttributeError) as error:
            print("REFUSED:", error, file=sys.stderr)
            return 2
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--preview",action="store_true")
    mode.add_argument("--apply",action="store_true")
    mode.add_argument("--rollback",action="store_true")
    parser.add_argument("--tag")
    parser.add_argument("--commit")
    parser.add_argument("--allow-prompt-changes",action="store_true",
                        help="Legacy compatibility flag for --apply. No longer required.")
    args=parser.parse_args()
    root=Path(__file__).resolve().parent.parent
    try:
        require(not args.allow_prompt_changes or args.apply, "--allow-prompt-changes requires --apply")
        if args.preview:
            return preview(root,args.tag,args.commit)
        if args.rollback:
            require(not args.tag and not args.commit,"Rollback does not accept update arguments")
            return rollback(root)
        return perform(root,args.apply,args.tag,args.commit)
    except CheckoutFailure as e:
        print("FAILED:",str(e),file=sys.stderr)
        return 2
    except (UpdateRefused, OSError, ValueError, UnicodeError) as e:
        print("REFUSED:",str(e),file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
