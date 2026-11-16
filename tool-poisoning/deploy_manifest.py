"""Build manifest for deploy verification (version stamp + file inventory)."""

from __future__ import annotations

from pathlib import Path

MANIFEST_BUILD = "2026-11-16-deploy-manifest-1"


def list_deploy_helpers(directory: Path | None = None) -> list[str]:
    directory = directory or Path(__file__).parent
    return sorted(
        p.name
        for p in directory.iterdir()
        if p.is_file() and p.name.startswith("deploy_") and p.suffix == ".py"
    )


def manifest() -> dict[str, object]:
    return {
        "build": MANIFEST_BUILD,
        "deploy_modules": list_deploy_helpers(),
        "leak_simulation": "simulated_torq_fat_leak.jsonl",
    }


if __name__ == "__main__":
    import json

    print(json.dumps(manifest(), indent=2))