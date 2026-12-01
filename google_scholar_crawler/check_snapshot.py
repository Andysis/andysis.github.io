from datetime import datetime, timedelta, timezone
import json
import sys


def refreshed_this_week(snapshot, now):
    """Use the source timestamp, including for snapshots republished on failure."""
    try:
        updated = datetime.fromisoformat(snapshot["updated"])
    except (KeyError, TypeError, ValueError):
        return False

    if updated.tzinfo is None:
        updated = updated.replace(tzinfo=timezone.utc)

    monday = (now - timedelta(days=now.weekday())).replace(
        hour=8, minute=0, second=0, microsecond=0
    )
    return monday <= updated <= now


if __name__ == "__main__":
    try:
        snapshot = json.load(sys.stdin)
    except ValueError:
        snapshot = {}
    print("true" if refreshed_this_week(snapshot, datetime.now(timezone.utc)) else "false")
