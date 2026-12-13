"""Ready-check payload for deploy verification."""

from __future__ import annotations

import json
import platform


def ready_check() -> dict[str, str | bool]:
    return {
        "ready": True,
        "component": "tool-poisoning",
        "python": platform.python_version(),
        "platform": platform.system().lower(),
    }


if __name__ == "__main__":
    print(json.dumps(ready_check(), indent=2))