"""Executable checks for the neutral checked-main pilot."""

import argparse
import hashlib
import json
import re
import subprocess
from datetime import date
from pathlib import Path
from typing import Optional

TAG = re.compile(
    r"(?P<route>staging|deploy)-(?P<date>[0-9]{4}-[0-9]{2}-[0-9]{2})"
    r"-v(?P<version>[1-9][0-9]*)-(?P<sha>[0-9a-f]{64}|[0-9a-f]{40})"
)


class CheckError(Exception):
    """An exact-SHA or evidence gate rejected the operation."""


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=False
    )
    if result.returncode:
        raise CheckError(result.stderr.strip() or f"Git exited {result.returncode}")
    return result.stdout.rstrip("\n")


def commit_id(repo: Path, ref: str) -> str:
    return git(repo, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}")


def remote_head(repo: Path, remote: str, branch: str) -> str:
    ref = f"refs/heads/{branch}"
    lines = git(repo, "ls-remote", "--exit-code", "--refs", "--", remote, ref).splitlines()
    if len(lines) != 1 or lines[0].split("\t")[-1] != ref:
        raise CheckError(f"Expected one remote ref for {ref}")
    return lines[0].split("\t")[0]


def next_version(tags: list[str]) -> int:
    versions = [int(match["version"]) for tag in tags if (match := TAG.fullmatch(tag))]
    return max(versions, default=0) + 1


def validate_tag(
    repo: Path, tag: str, main_ref: str, event_oid: str, tag_prefix: str = "refs/tags"
) -> dict[str, str]:
    match = TAG.fullmatch(tag)
    if match is None:
        raise CheckError("Expected staging/deploy date, version and full SHA in tag name")
    try:
        date.fromisoformat(match["date"])
    except ValueError as error:
        raise CheckError(f"Invalid release date in {tag}") from error
    if not tag_prefix.startswith("refs/"):
        raise CheckError("Expected a full ref namespace for release tags")
    ref = f"{tag_prefix}/{tag}"
    git(repo, "check-ref-format", ref)
    tag_oid = git(repo, "rev-parse", "--verify", "--end-of-options", ref)
    if git(repo, "cat-file", "-t", tag_oid) != "tag":
        raise CheckError(f"{tag} must be an annotated tag")
    raw = git(repo, "cat-file", "-p", tag_oid)
    headers, _, message = raw.partition("\n\n")
    fields = dict(line.split(" ", 1) for line in headers.splitlines())
    target = fields.get("object")
    if fields.get("type") != "commit" or target is None or fields.get("tag") != tag:
        raise CheckError(f"{tag} must directly identify its named commit")
    if event_oid not in (target, tag_oid):
        raise CheckError(f"Release event SHA {event_oid} differs from tag object and target")
    marker = "Release-SHA: "
    annotated = [line[len(marker) :] for line in message.splitlines() if line.startswith(marker)]
    if target != match["sha"] or annotated != [target]:
        raise CheckError(
            f"Target SHA mismatch for {tag}: object={target}, name={match['sha']}, "
            f"annotation={annotated!r}"
        )
    main_sha = commit_id(repo, main_ref)
    try:
        git(repo, "merge-base", "--is-ancestor", target, main_sha)
    except CheckError as error:
        raise CheckError(f"Target {target} is not confirmed in main {main_sha}") from error
    refs = git(repo, "for-each-ref", "--format=%(refname)", f"{tag_prefix}/")
    for full_name in refs.splitlines():
        name = full_name.removeprefix(f"{tag_prefix}/")
        other = TAG.fullmatch(name)
        if name != tag and other is not None and other["version"] == match["version"]:
            raise CheckError(f"Release version v{match['version']} is shared with {name}")
    return {"sha": target, "route": match["route"], "main": main_sha, "version": match["version"]}


def require_success(outcomes: dict, tests: list[str], sha: str) -> None:
    for name in tests:
        check = outcomes.get(name, {})
        inputs = check.get("outputs", {})
        if check.get("result") != "success" or inputs.get("checked_sha") != sha:
            raise CheckError(
                f"Required {name} for {sha}: state={check.get('result', 'missing')}, "
                f"checked_sha={inputs.get('checked_sha', 'missing')}"
            )


def compare_runs(base: dict, candidate: dict) -> dict[str, list[str]]:
    context = ("commands", "config", "environment")
    if any(not base.get(key) or base[key] != candidate.get(key) for key in context):
        raise CheckError("Full runs must use comparable commands, config and environment")
    reference = base.get("checks", {})
    observed = candidate.get("checks", {})
    if not reference or set(reference) != set(observed):
        raise CheckError("Both full runs must cover the same required checks")
    result: dict[str, list[str]] = {"existing": [], "regression": [], "unknown": []}
    for name, current in observed.items():
        previous = reference[name]
        if any(check.get("status") not in ("pass", "fail") for check in (previous, current)):
            result["unknown"].append(name)
        elif current["status"] == "fail":
            if previous["status"] == "pass":
                result["regression"].append(name)
            elif not current.get("cause") or not previous.get("cause"):
                result["unknown"].append(name)
            elif current["cause"] == previous["cause"]:
                result["existing"].append(name)
            else:
                result["regression"].append(name)
    return result


def require_clean(repo: Path) -> None:
    if git(repo, "status", "--porcelain=v1", "--untracked-files=all"):
        raise CheckError("The source worktree is not clean")


def push_verified(repo: Path, remote: str, branch: str, sha: str, base: str) -> None:
    require_clean(repo)
    git(repo, "check-ref-format", f"refs/heads/{branch}")
    if branch == "main" or git(repo, "branch", "--show-current") != branch:
        raise CheckError("The destination must be the same-name working branch")
    if commit_id(repo, "HEAD") != sha or remote_head(repo, remote, "main") != base:
        raise CheckError("Publication SHA or remote main changed; repeat preparation")
    git(repo, "merge-base", "--is-ancestor", base, sha)
    git(repo, "push", "--", remote, f"{sha}:refs/heads/{branch}")
    if remote_head(repo, remote, branch) != sha:
        raise CheckError("Remote branch did not retain the verified SHA")


def fast_forward_main(repo: Path, remote: str) -> tuple[str, str, str]:
    require_clean(repo)
    branches = git(repo, "worktree", "list", "--porcelain").splitlines()
    if "branch refs/heads/main" in branches:
        raise CheckError("main is checked out in a worktree")
    old = commit_id(repo, "refs/heads/main")
    remote_sha = remote_head(repo, remote, "main")
    git(repo, "fetch", "--", remote, "refs/heads/main:refs/heads/main")
    new = commit_id(repo, "refs/heads/main")
    if new != remote_sha or remote_head(repo, remote, "main") != new:
        raise CheckError("Remote main advanced during synchronization")
    return old, remote_sha, new


def pr_commits(repo: Path, base: str, head: str) -> list[str]:
    if commit_id(repo, base) != base or commit_id(repo, head) != head:
        raise CheckError("Both boundaries must be exact commit SHAs")
    return git(repo, "log", "--format=%H%x09%s", f"{base}..{head}", "--").splitlines()


def release_range(repo: Path, previous: Optional[str], target: str) -> list[str]:
    if not previous:
        raise CheckError("An initial release boundary must be agreed")
    commits = pr_commits(repo, previous, target)
    git(repo, "merge-base", "--is-ancestor", previous, target)
    return commits


def content_digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.sha256(stream.read()).hexdigest()


def verify_artifact(path: Path, sha: str, digest: str) -> None:
    expected = f"synthetic-release-source={sha}\n".encode()
    if content_digest(path) != digest or path.read_bytes() != expected:
        raise CheckError("Artifact digest or synthetic source SHA changed")


def main() -> int:
    parser = argparse.ArgumentParser()
    modes = parser.add_subparsers(dest="mode", required=True)
    tag = modes.add_parser("tag")
    tag.add_argument("name")
    tag.add_argument("main_ref")
    tag.add_argument("event_oid")
    tag.add_argument("--tag-prefix", default="refs/tags")
    gate = modes.add_parser("gate")
    gate.add_argument("sha")
    gate.add_argument("checks", nargs="+")
    artifact = modes.add_parser("artifact")
    artifact.add_argument("path", type=Path)
    artifact.add_argument("sha")
    artifact.add_argument("digest")
    args = parser.parse_args()
    try:
        if args.mode == "tag":
            result = validate_tag(Path.cwd(), args.name, args.main_ref, args.event_oid, args.tag_prefix)
            print(json.dumps(result))
        elif args.mode == "gate":
            import sys

            require_success(json.load(sys.stdin), args.checks, args.sha)
        elif args.mode == "artifact":
            verify_artifact(args.path, args.sha, args.digest)
    except (CheckError, OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
