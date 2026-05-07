# Release Integrity

This repository is organized as a clean companion release for double-blind review and later archival use.

## What Is Included

| Artifact | Purpose |
|---|---|
| `README.md` | Web-facing overview, taxonomy summary, featured papers, curated resources, and benchmark preview. |
| `docs/paper_catalog.md` | Complete 580-paper badge-style catalog. |
| `docs/references.md` | Full reference list used by the companion survey. |
| `docs/resource_index.md` | Curated paper/code/dataset/benchmark/toolkit index. |
| `docs/benchmark.md` | Benchmark design summary, key results, top-20 tables, and publication figures. |
| `docs/benchmark_leaderboard.md` | Full 165-algorithm GitHub-native leaderboard. |
| `data/` | Machine-readable corpus, taxonomy, and Stage 2/Stage 3 ranking exports. |
| `assets/` | GitHub-facing SVG figures, paper-format result figures, and per-algorithm leaderboard bars. |

## Review-Safe Release Checks

The release is intended to contain no personal author identifiers, user-local paths, or unpublished private credentials. Before making the repository public, run an identifier scan with the actual private names, emails, account handles, and local path prefixes that must not appear in the release, then inspect the clean commit metadata:

```bash
printf '%s\n' '<private-account-or-email-1>' '<private-local-path-1>' > .anon-forbidden-patterns
scripts/verify_anonymous_release.sh
git log --format='%h %an <%ae> | %cn <%ce>'
git remote -v
```

The `.anon-forbidden-patterns` file is intentionally ignored by Git so that private identifiers used for scanning are not committed to the public repository. Expected results for the public release are a passing verifier, low-identifiability commit metadata, and a remote under `ConPandada/awesome-offroad-path-planning`.

## Public Visibility Gate

GitHub records a public event when a private repository is made public. For low-identifiability review releases, the final visibility change should therefore be performed by the release owner account, not by a personal account that should remain unlinkable to the submission. Before switching the repository to public:

| Gate | Expected result |
|---|---|
| Owner account | The repository is owned by the intended low-identifiability release account. |
| Organization members | Not applicable for a personal-account release; if an organization is used later, public members must be empty or limited to the release account. |
| Commit metadata | All commits use the release-account author and committer names/emails. |
| Repository contents | Identifier scan returns no private names, emails, usernames, local paths, or old repository URLs. |
| Remote URL | The remote points to the release account. |
| Visibility-change actor | The account making the private-to-public change is the release account. |

After the release account makes the repository public, rerun the verifier in public mode:

```bash
EXPECTED_VISIBILITY=PUBLIC scripts/verify_anonymous_release.sh
```

## Scope

The repository exposes curated metadata, links, benchmark summaries, and reproducible CSV/JSON exports. It does not redistribute third-party papers, datasets, or software; those remain governed by their original licenses and access terms.
