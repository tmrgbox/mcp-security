"""UTC timestamp stamp for deploy smoke tests."""

from __future__ import annotations

from datetime import datetime, timezone

STAMP_LABEL = "tool-poisoning-deploy"


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def stamp_payload() -> dict[str, str]:
    return {"label": STAMP_LABEL, "utc": utc_stamp()}


if __name__ == "__main__":
    import json

    print(json.dumps(stamp_payload(), indent=2))