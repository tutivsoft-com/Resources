"""Offline checks for tracked resources. Never print resource values."""

import base64
import json
import re
import subprocess
from pathlib import Path
from uuid import UUID


ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_fields(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate JSON field")
    return result


def check_manifest(data):
    doc = json.loads(data, object_pairs_hook=unique_fields)
    require(re.fullmatch(r"sha256:[0-9a-f]{64}", doc["h"]), "digest format")
    require(all(isinstance(doc[k], str) for k in ("n", "nn")), "metadata type")
    slots = doc["r"]
    require(len(slots) == 2 and doc["a"] != doc["aa"], "slot count or IDs")
    for field, role in (("a", "active"), ("aa", "next")):
        matches = [s for s in slots if s["i"] == doc[field] and s["ii"] == role]
        require(len(matches) == 1, "slot mapping")
        value = matches[0]["v"]
        require(value["x"] == "AES-256-GCM" and value["w"] == "PBKDF2-HMAC-SHA256",
                "algorithm identifiers")
        require(type(value["n"]) is int and value["n"] > 0, "iteration count")
        for key, size in (("a", 16), ("b", 12), ("c", None), ("d", 16)):
            raw = base64.b64decode(value[key], validate=True)
            require(raw and (size is None or len(raw) == size), "envelope field length")


def check_list(lines, domains):
    seen = set()
    for line in lines:
        if domains:
            key = line.lower()
            labels = key.split(".")
            require(len(key) <= 253 and len(labels) > 1 and all(
                re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
                for label in labels), "domain format")
        else:
            identifier, _, label = line.partition(",")
            key = UUID(identifier)
            require(label.strip(), "missing label")
        require(key not in seen, "duplicate entry")
        seen.add(key)
    require(seen, "empty list")


def main():
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "--", ":(top,glob)*.txt"], cwd=ROOT
    ).decode().split("\0")[:-1]
    lists = {"r-dns-allowlist.txt": True, "skye-n8n-chat-ids.txt": False}
    require(lists.keys() <= set(names) and len(names) > len(lists), "missing resources")
    for name in names:
        try:
            data = (ROOT / name).read_text(encoding="utf-8")
            if name in lists:
                check_list(data.splitlines(), lists[name])
            else:
                check_manifest(data)
        except (ValueError, LookupError, TypeError, OSError):
            raise SystemExit(f"Failed resource check for {name}") from None

    version = (ROOT / "VERSION").read_text().strip()
    metadata = (ROOT / "rahul_manifest.yaml").read_text()
    readme = (ROOT / "README.md").read_text()
    require(f'version: "{version}"' in metadata.splitlines(), "metadata version mismatch")
    require(f"Current source version: **{version}**" in readme, "README version mismatch")
    print(f"Passed: {len(names) - len(lists)} manifests, {len(lists)} lists, version {version}")


if __name__ == "__main__":
    main()
