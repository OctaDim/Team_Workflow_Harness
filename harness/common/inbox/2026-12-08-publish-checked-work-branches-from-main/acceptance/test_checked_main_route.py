"""Neutral route tests. All Git writes target disposable local repositories."""

from pathlib import Path

import pytest

from route_checks import (
    CheckError,
    commit_id,
    compare_runs,
    content_digest,
    fast_forward_main,
    git,
    next_version,
    pr_commits,
    push_verified,
    release_range,
    remote_head,
    require_success,
    validate_tag,
    verify_artifact,
)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    remote = tmp_path / "remote.git"
    local = tmp_path / "local"
    remote.mkdir()
    local.mkdir()
    git(remote, "init", "--bare", "-b", "main")
    git(local, "init", "-b", "main")
    git(local, "config", "user.name", "Neutral pilot")
    git(local, "config", "user.email", "pilot@example.invalid")
    git(local, "config", "commit.gpgSign", "false")
    git(local, "config", "core.hooksPath", str(tmp_path / "no-hooks"))
    git(local, "remote", "add", "origin", str(remote))
    git(local, "commit", "--allow-empty", "-m", "Initial revision")
    git(local, "push", "origin", "main")
    return local


def commit(repo: Path, message: str) -> str:
    git(repo, "commit", "--allow-empty", "-m", message)
    return commit_id(repo, "HEAD")


def tag_for(
    repo: Path,
    sha: str,
    *,
    route: str = "staging",
    version: int = 1,
    annotation: str = "match",
) -> str:
    tag = f"{route}-2026-12-09-v{version}-{sha}"
    message = f"Release-SHA: {sha}" if annotation == "match" else annotation
    git(repo, "tag", "-a", tag, "-m", message, sha)
    return tag


def remote_tip(repo: Path, sha: str) -> None:
    git(repo, "push", "origin", f"{sha}:refs/heads/main")


def test_push_verified_sha_and_reject_advanced_main(repo: Path) -> None:
    base = commit_id(repo, "main")
    git(repo, "switch", "-c", "feature")
    sha = commit(repo, "Feature change")
    push_verified(repo, "origin", "feature", sha, base)
    assert remote_head(repo, "origin", "feature") == sha
    git(repo, "switch", "--detach", base)
    advanced = commit(repo, "Main advanced")
    remote_tip(repo, advanced)
    git(repo, "switch", "feature")
    current = commit(repo, "Another feature change")
    with pytest.raises(CheckError, match="remote main changed"):
        push_verified(repo, "origin", "feature", current, base)
    assert remote_head(repo, "origin", "feature") == sha
    assert fast_forward_main(repo, "origin") == (base, advanced, advanced)
    git(repo, "merge", "--no-edit", "main")
    rechecked = commit_id(repo, "HEAD")
    assert rechecked != current
    push_verified(repo, "origin", "feature", rechecked, advanced)
    assert remote_head(repo, "origin", "feature") == rechecked


@pytest.mark.parametrize("state", ["untracked", "staged", "unstaged"])
def test_dirty_tree_blocks_publication(repo: Path, state: str) -> None:
    base = commit_id(repo, "main")
    git(repo, "switch", "-c", "feature")
    local_file = repo / "local.txt"
    if state == "unstaged":
        local_file.write_text("original")
        git(repo, "add", local_file.name)
        commit(repo, "Track a file")
    local_file.write_text("local edit")
    if state == "staged":
        git(repo, "add", local_file.name)
    with pytest.raises(CheckError, match="not clean"):
        push_verified(repo, "origin", "feature", commit_id(repo, "HEAD"), base)
    assert local_file.read_text() == "local edit"


def test_stale_exact_sha_blocks_publication(repo: Path) -> None:
    base = commit_id(repo, "main")
    git(repo, "switch", "-c", "feature")
    old = commit(repo, "Old revision")
    commit(repo, "Unverified revision")
    with pytest.raises(CheckError, match="SHA"):
        push_verified(repo, "origin", "feature", old, base)


def test_fast_forward_and_protect_checked_out_main(repo: Path, tmp_path: Path) -> None:
    old = commit_id(repo, "main")
    git(repo, "switch", "-c", "feature")
    new = commit(repo, "New main revision")
    remote_tip(repo, new)
    worktree = tmp_path / "main-checkout"
    git(repo, "worktree", "add", str(worktree), "main")
    with pytest.raises(CheckError, match="checked out"):
        fast_forward_main(repo, "origin")
    assert commit_id(worktree, "HEAD") == old
    git(repo, "worktree", "remove", str(worktree))
    assert fast_forward_main(repo, "origin") == (old, new, new)


def test_fast_forward_preserves_diverged_main(repo: Path) -> None:
    base = commit_id(repo, "main")
    local = commit(repo, "Local only")
    git(repo, "switch", "--detach", base)
    remote_tip(repo, commit(repo, "Remote only"))
    with pytest.raises(CheckError):
        fast_forward_main(repo, "origin")
    assert commit_id(repo, "main") == local


def test_fast_forward_preserves_dirty_worktree(repo: Path) -> None:
    git(repo, "switch", "-c", "feature")
    work = repo / "work.txt"
    work.write_text("keep")
    old = commit_id(repo, "main")
    with pytest.raises(CheckError, match="not clean"):
        fast_forward_main(repo, "origin")
    assert commit_id(repo, "main") == old
    assert work.read_text() == "keep"


@pytest.mark.parametrize("route", ["staging", "deploy"])
def test_tag_pins_exact_ancestor_after_main_advances(repo: Path, route: str) -> None:
    target = commit_id(repo, "main")
    tag = tag_for(repo, target, route=route)
    main = commit(repo, "Subsequent change on main")
    result = validate_tag(repo, tag, "refs/heads/main", target)
    assert result == {"sha": target, "route": route, "main": main, "version": "1"}
    tag_oid = git(repo, "rev-parse", f"refs/tags/{tag}")
    assert validate_tag(repo, tag, "refs/heads/main", tag_oid) == result


@pytest.mark.parametrize("message", ["", "Missing release SHA", "Release-SHA: wrong"])
def test_tag_rejects_missing_or_wrong_marker(repo: Path, message: str) -> None:
    target = commit_id(repo, "main")
    tag = tag_for(repo, target, annotation=message or "Empty marker")
    with pytest.raises(CheckError, match="SHA mismatch"):
        validate_tag(repo, tag, "refs/heads/main", target)


def test_fetched_tag_keeps_annotation_when_checkout_ref_is_lightweight(repo: Path) -> None:
    sha = commit_id(repo, "main")
    tag = tag_for(repo, sha)
    git(repo, "push", "origin", f"refs/tags/{tag}")
    git(repo, "tag", "-d", tag)
    git(repo, "tag", tag, sha)
    with pytest.raises(CheckError, match="annotated"):
        validate_tag(repo, tag, "refs/heads/main", sha)

    prefix = "refs/pilot/release-tags"
    git(repo, "fetch", "--no-tags", "origin", f"refs/tags/*:{prefix}/*")
    assert validate_tag(repo, tag, "refs/heads/main", sha, prefix)["sha"] == sha

    other = tag_for(repo, sha, route="deploy")
    git(repo, "push", "origin", f"refs/tags/{other}")
    git(repo, "tag", "-d", other)
    git(repo, "fetch", "--no-tags", "origin", f"refs/tags/*:{prefix}/*")
    with pytest.raises(CheckError, match="version v1 is shared"):
        validate_tag(repo, tag, "refs/heads/main", sha, prefix)


def test_tag_rejects_lightweight_tag_and_wrong_event(repo: Path) -> None:
    target = commit_id(repo, "main")
    tag = f"deploy-2026-12-09-v1-{target}"
    git(repo, "tag", tag, target)
    with pytest.raises(CheckError, match="annotated"):
        validate_tag(repo, tag, "refs/heads/main", target)
    annotated = tag_for(repo, target, version=2)
    with pytest.raises(CheckError, match="event SHA"):
        validate_tag(repo, annotated, "refs/heads/main", "0" * len(target))


def test_tag_rejects_unrelated_commit(repo: Path) -> None:
    git(repo, "switch", "-c", "feature")
    sha = commit(repo, "Unmerged feature")
    tag = tag_for(repo, sha)
    with pytest.raises(CheckError, match="not confirmed in main"):
        validate_tag(repo, tag, "refs/heads/main", sha)


def test_version_is_shared_across_routes(repo: Path) -> None:
    sha = commit_id(repo, "main")
    staging = tag_for(repo, sha, version=9)
    deploy = tag_for(repo, sha, route="deploy", version=10)
    assert next_version([]) == 1
    assert next_version([staging, deploy, "v999"]) == 11
    tag_for(repo, sha, route="deploy", version=9)
    with pytest.raises(CheckError, match="version v9 is shared"):
        validate_tag(repo, staging, "refs/heads/main", sha)


def test_release_boundaries(repo: Path) -> None:
    first_base = commit_id(repo, "main")
    first = commit(repo, "First release")
    second = commit(repo, "Second release")
    assert release_range(repo, first_base, first) == [f"{first}\tFirst release"]
    assert release_range(repo, first, second) == [f"{second}\tSecond release"]
    with pytest.raises(CheckError, match="boundary"):
        release_range(repo, None, first)
    with pytest.raises(CheckError):
        release_range(repo, second, first)


def test_pr_commit_list_excludes_target_only_commits(repo: Path) -> None:
    git(repo, "switch", "-c", "feature")
    original = commit(repo, "First feature change")
    latest = commit(repo, "Second feature change")
    git(repo, "switch", "main")
    base = commit(repo, "Target-only change")
    assert pr_commits(repo, base, latest) == [
        f"{latest}\tSecond feature change",
        f"{original}\tFirst feature change",
    ]


def test_squash_adds_only_one_commit_to_main(repo: Path) -> None:
    old = commit_id(repo, "main")
    git(repo, "switch", "-c", "feature")
    output = repo / "feature.txt"
    for text in ("first change", "finished change"):
        output.write_text(text)
        git(repo, "add", output.name)
        commit(repo, text)
    git(repo, "switch", "main")
    git(repo, "merge", "--squash", "feature")
    result = commit(repo, "Squashed feature")
    assert git(repo, "rev-parse", f"{result}^") == old
    assert len(pr_commits(repo, old, result)) == 1
    assert output.read_text() == "finished change"


@pytest.mark.parametrize("status", ["failure", "skipped", "cancelled", "neutral", "missing"])
def test_required_gate_does_not_accept_other_outcomes(status: str) -> None:
    sha = "a" * 40
    result = {"tests": {"result": status, "outputs": {"checked_sha": sha}}}
    if status == "missing":
        result.clear()
    with pytest.raises(CheckError, match="Required tests"):
        require_success(result, ["tests"], sha)


def test_required_gate_rejects_old_or_missing_evidence() -> None:
    sha = "a" * 40
    old = "b" * 40
    for outputs in ({"checked_sha": old}, {}):
        with pytest.raises(CheckError, match="Required tests"):
            require_success({"tests": {"result": "success", "outputs": outputs}}, ["tests"], sha)
    require_success({"tests": {"result": "success", "outputs": {"checked_sha": sha}}}, ["tests"], sha)


def test_comparison_includes_observed_causes_and_missing_checks() -> None:
    context = {"commands": ["pytest"], "config": "fixture", "environment": "same"}
    base = {
        **context,
        "checks": {
            "same": {"status": "fail", "cause": "timeout"},
            "different": {"status": "fail", "cause": "timeout"},
            "new": {"status": "pass"},
            "skipped": {"status": "pass"},
            "unknown": {"status": "fail"},
        },
    }
    feature = {
        **context,
        "checks": {
            "same": {"status": "fail", "cause": "timeout"},
            "different": {"status": "fail", "cause": "assertion"},
            "new": {"status": "fail", "cause": "assertion"},
            "skipped": {"status": "skipped"},
            "unknown": {"status": "fail", "cause": "assertion"},
        },
    }
    assert compare_runs(base, feature) == {
        "existing": ["same"],
        "regression": ["different", "new"],
        "unknown": ["skipped", "unknown"],
    }
    with pytest.raises(CheckError, match="comparable"):
        compare_runs(base, {**feature, "environment": "changed"})
    with pytest.raises(CheckError, match="same required checks"):
        compare_runs(base, {**feature, "checks": {}})


def test_artifact_is_identical_in_runner_staging_and_promotion(tmp_path: Path) -> None:
    sha = "c" * 40
    build = tmp_path / "payload.txt"
    build.write_text(f"synthetic-release-source={sha}\n")
    digest = content_digest(build)
    for role in ("runner", "staging", "pilot-production"):
        copy = tmp_path / role
        copy.write_bytes(build.read_bytes())
        verify_artifact(copy, sha, digest)
    copy.write_text(f"synthetic-release-source={'d' * 40}\n")
    with pytest.raises(CheckError, match="digest"):
        verify_artifact(copy, sha, digest)
