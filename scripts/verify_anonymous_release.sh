#!/usr/bin/env bash
set -euo pipefail

REPO="${REPO:-ConPandada/awesome-offroad-path-planning}"
EXPECTED_OWNER="${EXPECTED_OWNER:-ConPandada}"
EXPECTED_OWNER_TYPE="${EXPECTED_OWNER_TYPE:-user}"
EXPECTED_AUTHOR_NAME="${EXPECTED_AUTHOR_NAME:-ConPandada}"
EXPECTED_AUTHOR_EMAIL="${EXPECTED_AUTHOR_EMAIL:-115405919+ConPandada@users.noreply.github.com}"
EXPECTED_VISIBILITY="${EXPECTED_VISIBILITY:-PRIVATE}"
EXPECTED_GH_LOGIN="${EXPECTED_GH_LOGIN:-ConPandada}"
FORBIDDEN_FILE="${FORBIDDEN_FILE:-.anon-forbidden-patterns}"

failures=0

pass() {
  printf 'PASS %s\n' "$1"
}

fail() {
  printf 'FAIL %s\n' "$1" >&2
  failures=$((failures + 1))
}

need_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    fail "missing command: $1"
  else
    pass "found command: $1"
  fi
}

need_cmd git
need_cmd gh
need_cmd curl

if [ "$failures" -ne 0 ]; then
  exit 1
fi

repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"
pass "using repo root: $repo_root"

current_login="$(gh api user --jq .login 2>/dev/null || true)"
if [ "$current_login" = "$EXPECTED_GH_LOGIN" ]; then
  pass "GitHub CLI login matches expected release account"
else
  fail "GitHub CLI login is not the expected release account"
fi

repo_json="$(gh repo view "$REPO" --json nameWithOwner,visibility,isPrivate,url,description,homepageUrl,repositoryTopics 2>/dev/null || true)"
if [ -n "$repo_json" ]; then
  pass "repository is visible through authenticated GitHub API"
else
  fail "repository is not visible through authenticated GitHub API"
fi

visibility="$(gh repo view "$REPO" --json visibility --jq .visibility 2>/dev/null || true)"
if [ "$visibility" = "$EXPECTED_VISIBILITY" ]; then
  pass "repository visibility is $EXPECTED_VISIBILITY"
else
  fail "repository visibility is '$visibility', expected '$EXPECTED_VISIBILITY'"
fi

case "$EXPECTED_OWNER_TYPE" in
  org)
    public_members="$(gh api "orgs/$EXPECTED_OWNER/public_members" --jq length 2>/dev/null || true)"
    if [ "$public_members" = "0" ]; then
      pass "authenticated public organization member count is zero"
    else
      fail "authenticated public organization member count is '$public_members'"
    fi

    unauth_members="$(curl -sS "https://api.github.com/orgs/$EXPECTED_OWNER/public_members" 2>/dev/null || true)"
    unauth_members_compact="$(printf '%s' "$unauth_members" | tr -d '[:space:]')"
    if [ "$unauth_members_compact" = "[]" ]; then
      pass "unauthenticated public organization member list is empty"
    else
      fail "unauthenticated public organization member list is not empty"
    fi
    ;;
  user)
    user_login="$(gh api "users/$EXPECTED_OWNER" --jq .login 2>/dev/null || true)"
    if [ "$user_login" = "$EXPECTED_OWNER" ]; then
      pass "owner is a user account; organization member-list leak gate is not applicable"
    else
      fail "owner user account lookup failed"
    fi
    ;;
  *)
    fail "EXPECTED_OWNER_TYPE must be user or org"
    ;;
esac

unauth_repo_status="$(curl -sS -o /dev/null -w '%{http_code}' "https://api.github.com/repos/$REPO" 2>/dev/null || true)"
case "$EXPECTED_VISIBILITY" in
  PRIVATE)
    if [ "$unauth_repo_status" = "404" ]; then
      pass "unauthenticated repository API returns 404 while private"
    else
      fail "unauthenticated repository API returned '$unauth_repo_status', expected 404 for private"
    fi
    ;;
  PUBLIC)
    if [ "$unauth_repo_status" = "200" ]; then
      pass "unauthenticated repository API returns 200 while public"
    else
      fail "unauthenticated repository API returned '$unauth_repo_status', expected 200 for public"
    fi
    ;;
  *)
    fail "EXPECTED_VISIBILITY must be PRIVATE or PUBLIC"
    ;;
esac

remote_url="$(git remote get-url origin 2>/dev/null || true)"
case "$remote_url" in
  *"github.com/$REPO.git"|*"github.com/$REPO")
    pass "origin remote points to release repository"
    ;;
  *)
    fail "origin remote does not point to release repository"
    ;;
esac

dirty="$(git status --short)"
if [ -z "$dirty" ]; then
  pass "working tree is clean"
else
  fail "working tree has uncommitted changes"
fi

bad_commit_count="$(
  git log --all --format='%an%x09%ae%x09%cn%x09%ce' |
    awk -F '\t' -v n="$EXPECTED_AUTHOR_NAME" -v e="$EXPECTED_AUTHOR_EMAIL" \
      '($1 != n || $2 != e || $3 != n || $4 != e) { count++ } END { print count + 0 }'
)"
if [ "$bad_commit_count" = "0" ]; then
  pass "all local commits use release-account author and committer metadata"
else
  fail "$bad_commit_count local commits do not use release-account metadata"
fi

remote_sha="$(gh api "repos/$REPO/git/ref/heads/main" --jq .object.sha 2>/dev/null || true)"
local_sha="$(git rev-parse HEAD)"
if [ "$remote_sha" = "$local_sha" ]; then
  pass "remote main matches local HEAD"
else
  fail "remote main does not match local HEAD"
fi

remote_author_login="$(gh api "repos/$REPO/commits" --jq '.[0].author.login // ""' 2>/dev/null || true)"
remote_committer_login="$(gh api "repos/$REPO/commits" --jq '.[0].committer.login // ""' 2>/dev/null || true)"
if [ "$remote_author_login" = "$EXPECTED_GH_LOGIN" ] && [ "$remote_committer_login" = "$EXPECTED_GH_LOGIN" ]; then
  pass "remote commit resolves to release GitHub actor"
else
  fail "remote commit actor does not resolve to expected release account"
fi

if [ -f "$FORBIDDEN_FILE" ]; then
  line_no=0
  while IFS= read -r pattern || [ -n "$pattern" ]; do
    line_no=$((line_no + 1))
    case "$pattern" in
      ''|\#*) continue ;;
    esac
    if git grep -q -i -F -- "$pattern"; then
      fail "forbidden content pattern matched repository content at local pattern line $line_no"
    fi
    if git log --all --format='%H %an %ae %cn %ce %s' | grep -q -i -F -- "$pattern"; then
      fail "forbidden content pattern matched git history at local pattern line $line_no"
    fi
  done < "$FORBIDDEN_FILE"
  pass "local forbidden-pattern scan completed"
else
  fail "missing local forbidden-pattern file: $FORBIDDEN_FILE"
fi

junk_count="$(find . -name '.DS_Store' -o -name '__pycache__' -o -name '*.pyc' | wc -l | tr -d ' ')"
if [ "$junk_count" = "0" ]; then
  pass "no local junk files found"
else
  fail "found $junk_count local junk files"
fi

if [ "$failures" -eq 0 ]; then
  printf 'PASS release verification completed\n'
else
  printf 'FAIL release verification failed with %s issue(s)\n' "$failures" >&2
  exit 1
fi
