# P1-00 — Release foundation preflight proposal

Status: PLANNED / DRAFT FOR REVIEW — not a completed preflight or authorization to implement P1-01.

## Proposed scope

Follow [Phase 01 roadmap](ROADMAP.md) and [contributing rules](../../../CONTRIBUTING.md). First restore a green dependency baseline, then execute the read-only P1-00 preflight before release/runtime implementation. This draft is a planning artifact only; it does not replace the required P1-00-PREFLIGHT.md evidence report.

## Repository observations (2026-12-15)

- Repository: keepithandy/stackquay; default branch main; observed main commit `709a9b5d0a9b2380e18cde6b15979dd275c9a714`.
- No AGENTS.md was present in the inspected main tree or active SQ-AUDIT V2 branch. Use the roadmap's development contract and CONTRIBUTING.md as repository guidance.
- Open infrastructure hardening [PR #21](https://github.com/keepithandy/stackquay/pull/21) remains separate from P1.
- [Quality job](https://github.com/keepithandy/stackquay/actions/runs/49457255572/job/152245270970) reports nine Django 5.2.18 vulnerabilities with fixes through 5.2.20.
- [Windows job](https://github.com/keepithandy/stackquay/actions/runs/49468361415/job/152282262512) reports a missing hash-pinned colorama dependency from build. Retain hash enforcement.
- Release workflow already validates a stable tag, protects historical v1.0.0, derives archive names, checks successful CI on HEAD, and uploads without --clobber. Independent verification of exact tag identity, CI selection, archive content and repeat publication behavior remains outstanding.
- Installer currently accepts Python 3.12 or newer; CI tests 3.12. P1 proposes a 3.12.x-only support contract, including checking reused virtual environments before installation.
- No successful run for the observed main SHA was returned by the connector lookup. Local commands, SHA-256 file hashes and runtime checks are NOT RUN / NOT COLLECTED. Re-fetch and freeze the actual baseline after CI recovery.

## Ordered work and gates

1. SQ dependency recovery (separate from P1): resolve Django security updates and cross-platform development lock generation; preserve dependency bounds unless reviewed; regenerate actual package hashes from verified package artifacts using Python 3.12. Reconcile open dependency PRs individually and verify exact-head CI. Do not disable audits, hash verification, or tests. Keep PR #21's scope distinct.
2. P1-00 (owner authorization required): freeze main SHA, tags, reviewed file SHA-256 hashes, interpreter, environment and CI URLs. Review CI/release workflows, setup.py, check_production.py, pyproject.toml, lockfiles, core/tests.py, README, CHANGELOG and INSTALL. Record precise defects, severity, minimal edits, risks and commands in P1-00-PREFLIGHT.md. Stop for review.
3. P1-01 (separate approval): test stable tag handling, exact tagged SHA, expected CI workflow success, version-derived ZIP/prefix/checksum and non-overwriting behavior without publishing.
4. P1-02 (separate approval): enforce supported interpreter before writes; test 3.11/3.12/3.13 and existing incompatible virtual environments; preserve existing .env and database.
5. P1-03 (separate approval): lint/format, migration drift, tests and coverage >=85%, production checks, OpenAPI parity, dependency audit, Windows, PostgreSQL/Redis, container backup/restore and targeted release/runtime tests. Log real commands and results; unavailable gates remain open.
6. P1-04 (separate approval): review evidence, changed files and rollback; merge only on explicit approval and verified CI, then recheck main.

## Non-goals and acceptance

No authentication features, API changes, migration edits, background jobs, release tags, deployment, or modifications to historical release assets. This draft changes documentation only and does not mark any roadmap milestone complete. Approval of this planning draft does not imply authorization to publish or execute later milestones.
