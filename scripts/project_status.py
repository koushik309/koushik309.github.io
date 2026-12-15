"""Resolve project display state from verified GitHub commit activity."""
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode

IDLE_LIMIT = timedelta(days=5)
TRACKED_STATES = frozenset(("planned", "active", "analysing"))

def parse_time(value):
    if not isinstance(value, str) or not value:
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return dt.astimezone(timezone.utc) if dt.tzinfo is not None else None
    except ValueError:
        return None

def display_status(base_status, committed_at=None, checked_at=None):
    # Never infer completion or invent activity when verification is unavailable.
    if base_status not in TRACKED_STATES:
        return base_status
    committed, checked = parse_time(committed_at), parse_time(checked_at)
    if committed is None or checked is None or committed > checked:
        return base_status
    return "analysing" if checked - committed > IDLE_LIMIT else "active"

def latest_commit_at(get_json, repo_url):
    """Return the newest commit timestamp across all currently pushed branches.

    Read branch heads and commit metadata, not files. Fail closed on incomplete
    results so a recent commit on an inaccessible branch cannot be missed.
    """
    heads = set()
    page = 1
    while True:
        branches = get_json(repo_url + "/branches?" + urlencode({"per_page": 100, "page": page}))
        if not isinstance(branches, list):
            raise ValueError("Unexpected branch response")
        for branch in branches:
            sha = branch["commit"]["sha"]
            if not sha:
                raise ValueError("Missing branch head")
            heads.add(sha)
        if len(branches) < 100:
            break
        page += 1

    latest = None
    for sha in sorted(heads):
        commits = get_json(repo_url + "/commits?" + urlencode({"sha": sha, "per_page": 1}))
        if not isinstance(commits, list) or len(commits) != 1 or commits[0]["sha"] != sha:
            raise ValueError("Missing branch-head commit")
        committed = parse_time(commits[0]["commit"]["committer"]["date"])
        if committed is None:
            raise ValueError("Invalid branch-head commit timestamp")
        if latest is None or committed > latest:
            latest = committed
    return latest.isoformat() if latest is not None else None
