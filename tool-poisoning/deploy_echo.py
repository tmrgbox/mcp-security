"""Echo helper for quick deploy smoke checks."""

from __future__ import annotations

import json
import sys


def echo(message: str) -> dict[str, str]:
    return {"echo": message, "source": "tool-poisoning-deploy"}


if __name__ == "__main__":
    msg = sys.argv[1] if len(sys.argv) > 1 else "deploy-ok"
    print(json.dumps(echo(msg), indent=2))