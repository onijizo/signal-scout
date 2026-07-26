#!/usr/bin/env python3
"""Read-only public metadata collector. It never downloads or executes artifacts."""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

UA = "signal-scout/1.0 (+metadata-only)"


def _get_json(url: str, token: str | None = None) -> dict:
    headers = {"Accept": "application/json", "User-Agent": UA}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=20) as response:
        if int(response.headers.get("Content-Length", "0") or 0) > 5_000_000:
            raise ValueError("metadata response too large")
        return json.loads(response.read(5_000_001).decode("utf-8"))


def github(repo: str) -> dict:
    parts = repo.strip("/").split("/")
    if len(parts) != 2 or not all(parts):
        raise ValueError("GitHub identifier must be owner/repo")
    encoded = "/".join(urllib.parse.quote(part, safe="") for part in parts)
    data = _get_json(
        f"https://api.github.com/repos/{encoded}", os.environ.get("GITHUB_TOKEN")
    )
    return {
        "platform": "github",
        "identifier": repo,
        "url": data.get("html_url"),
        "name": data.get("name"),
        "authors": [data.get("owner", {}).get("login")],
        "declared_purpose": data.get("description"),
        "license": (data.get("license") or {}).get("spdx_id"),
        "published_at": data.get("created_at"),
        "updated_at": data.get("updated_at"),
        "default_branch": data.get("default_branch"),
        "popularity_signals": {
            "stars": data.get("stargazers_count"),
            "forks": data.get("forks_count"),
            "subscribers": data.get("subscribers_count"),
        },
    }


def huggingface(model_id: str) -> dict:
    encoded = urllib.parse.quote(model_id.strip("/"), safe="/")
    data = _get_json(
        f"https://huggingface.co/api/models/{encoded}",
        os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN"),
    )
    card = data.get("cardData") or {}
    return {
        "platform": "huggingface",
        "identifier": model_id,
        "url": f"https://huggingface.co/{model_id}",
        "name": data.get("modelId") or model_id,
        "authors": [model_id.split("/", 1)[0]] if "/" in model_id else [],
        "license": card.get("license"),
        "updated_at": data.get("lastModified"),
        "base_models": card.get("base_model"),
        "pipeline_tag": data.get("pipeline_tag"),
        "library_name": data.get("library_name"),
        "sha": data.get("sha"),
        "popularity_signals": {
            "downloads": data.get("downloads"),
            "likes": data.get("likes"),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("platform", choices=["github", "huggingface"])
    parser.add_argument("identifier")
    args = parser.parse_args()
    try:
        result = github(args.identifier) if args.platform == "github" else huggingface(args.identifier)
        result["retrieved_at"] = datetime.now(timezone.utc).isoformat()
        json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
        return 0
    except (ValueError, urllib.error.URLError, json.JSONDecodeError) as exc:
        print(f"metadata retrieval failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
