# Team Workflow Harness

[English](README.md) · [Русский](README_RU.md) · [English (PDF)](README.pdf) · [Русский (PDF)](README_RU.pdf)

## One rule set for two clients

Team Workflow Harness keeps a team’s working agreements for AI coding agents in Git. When a review procedure changes, the team can edit one source, test it in Codex and Claude Code, and deliver it to both clients.

![Architecture — One rule set for two clients](docs/readme/architecture-en.png)

Both clients read published instructions from the working tree. A SKILL.md file defines a procedure. Its references/ directory holds details for individual steps.

| Material | When to use it |
| --- | --- |
| Rule | At session start. A rule sets a standing constraint, such as who may change the client entry points. |
| Skill | When a task matches a procedure’s name and description. For example, moving the harness calls for comm-install-harness. |
| Decision record | When someone needs to understand why the team chose a procedure. The rationale lives separately from the executable check. |

[AGENTS.md](AGENTS.md) · [harness/common/INDEX.md](harness/common/INDEX.md)

## Where to find things

The common package travels between repositories. The project package adds the agreements for one project and depends on common. Start with the appropriate package index, then choose a directory by the kind of material you need.

![Repository map — Where to find things](docs/readme/structure-en.png)

The map shows the main paths. The two packages share category names. The clients discover installed copies in hidden directories at the repository root.

| Question | Path within a package |
| --- | --- |
| How should the agent act? | rules/ sets constraints, skills/ holds procedures, and checks/ contains executable checks. |
| What did the team agree on? | decisions/ holds decisions and rationale, specs/ holds requirements, and docs/plans/ holds plans. |
| Where is the supporting evidence? | testing/acceptance/ holds criteria, testing/tests/ holds tests, and testing/evidence/ holds recorded results. |

[harness/common/INDEX.md](harness/common/INDEX.md) · [harness/project/INDEX.md](harness/project/INDEX.md) · [harness/common/base/project-skeleton.json](harness/common/base/project-skeleton.json)

## What crosses the repository boundary

The harness stores its working data in a local Git checkout. Agents read instructions from disk. Individual operations use the network, for example to fetch a branch from GitHub or download a missing test dependency.

![Connections and storage — What crosses the repository boundary](docs/readme/connections-en.png)

The arrows name the operations. Git communicates with GitHub, and uv retrieves Python packages. The startup checker works with local files.

| Source or destination | What moves |
| --- | --- |
| GitHub ↔ local Git | Clone and fetch retrieve versioned files and history. Push sends selected commits. Uncommitted changes stay in the checkout. |
| Package index → .venv/ | uv reads testing/requirements.lock and retrieves pytest dependencies from the configured source when needed. |
| Checks → evidence | The team preserves version-specific reports and observations in testing/evidence/. Ordinary pytest output appears in the terminal. |

[harness/common/skills/comm-install-harness/references/testing.md](harness/common/skills/comm-install-harness/references/testing.md) · [harness/common/skills/comm-protect-harness-evidence/SKILL.md](harness/common/skills/comm-protect-harness-evidence/SKILL.md)

## How a correction reaches both clients

Suppose the shared installation procedure omits a step for an existing project. The team prepares a complete revised skill in common/inbox/ and defines the acceptance condition: after installation, the existing project files must still match their original bytes.

![Worked example — How a correction reaches both clients](docs/readme/publication-en.png)

Opening a request, executing the work and publishing each require authorization. Test results belong to the particular candidate version that was checked.

| Stage | What the next person can inspect |
| --- | --- |
| Request and candidate | A problem statement, an expected result and the complete revised skill directory. Clients can still use the published version. |
| Validate the revision | Test Codex and Claude Code in both installation modes. Record discovery, skill selection and behavior for each combination. A revised candidate needs fresh results. |
| Publish and close | Once authorized, copy the revision to common/skills/ and both clients’ skills/ directories. Compare the files and bytes, retain the report and update the request status. |

[harness/common/skills/comm-process-harness-inbox/SKILL.md](harness/common/skills/comm-process-harness-inbox/SKILL.md) · [harness/common/skills/comm-publish-harness-instructions/SKILL.md](harness/common/skills/comm-publish-harness-instructions/SKILL.md)

## First startup and verification

In an existing checkout, start with the entry-point check from the repository root. It requires only Python. To run the core test suite, prepare a separate environment with pytest.

**Check entry points**

```sh
python3 -B harness/common/checks/ensure_entrypoint_links.py
```

**Prepare the environment and run the tests**

```sh
uv venv .venv
uv pip sync --python .venv/bin/python harness/common/testing/requirements.lock
.venv/bin/python -m pytest
```

Run the commands from the repository root. The test block assumes a Unix-like shell, Python 3.9+ and an installed copy of uv.

| Situation | Expected result |
| --- | --- |
| Transfer common only | When project is absent, the startup checker creates an empty project package from common/base/project-skeleton.json. |
| Transfer common and project | Existing project files retain their original bytes. Running the checker again on a healthy installation leaves the contents unchanged. |
| Verify client behavior | Open a fresh session in each client and check whether it selects the intended skill on a matching task. pytest covers file contracts. A session shows the actual selection. |

To include historical test editions from INBOX, run `.venv/bin/python harness/common/scripts/run_tests.py`. The runner executes each discovered suite separately.

[harness/common/checks/ensure_entrypoint_links.py](harness/common/checks/ensure_entrypoint_links.py) · [harness/common/skills/comm-install-harness/SKILL.md](harness/common/skills/comm-install-harness/SKILL.md) · [harness/common/scripts/run_tests.py](harness/common/scripts/run_tests.py)
