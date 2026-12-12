"""Resolve project display state from verified repository activity only."""
from datetime import datetime, timedelta, timezone

IDLE_LIMIT = timedelta(days=2)

def parse_time(value):
    if not isinstance(value,str) or not value:
        return None
    try:
        dt=datetime.fromisoformat(value.replace("Z","+00:00"))
        return dt.astimezone(timezone.utc) if dt.tzinfo is not None else None
    except ValueError:
        return None

def display_status(base_status, pushed_at=None, checked_at=None):
    # Only active projects can become idle; never infer completion from activity.
    if base_status != "active":
        return base_status
    pushed, checked = parse_time(pushed_at), parse_time(checked_at)
    if pushed is None or checked is None or pushed > checked:
        return base_status
    return "analysing" if checked - pushed > IDLE_LIMIT else base_status
