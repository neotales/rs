#!/usr/bin/env bash
#
# Register one GitHub trusted publisher for a crate.
#
#   trust-publish.sh neotales-dotenv rs-dotenv
#
# The token is decrypted in memory from /mnt/vault/cargo_token with
# ~/.config/age/atlas.key and passed to the API client through the environment.
# It is not printed, written to disk, or placed on the command line. Override
# paths with CARGO_TOKEN_FILE / AGE_KEY_FILE.
#
# Does not enable trustpub_only. If the requested config already exists, it
# is not added again.

set -euo pipefail

usage() {
  printf 'usage: %s <package> <repository_name>\n' "${0##*/}" >&2
  exit 2
}

[ "$#" -eq 2 ] || usage

token_file=${CARGO_TOKEN_FILE:-/mnt/vault/cargo_token}
age_key_file=${AGE_KEY_FILE:-$HOME/.config/age/atlas.key}

if ! command -v age >/dev/null 2>&1; then
  printf 'error: age binary not found on PATH\n' >&2
  exit 1
fi

if [ ! -f "$age_key_file" ] || [ ! -r "$age_key_file" ] || [ ! -s "$age_key_file" ]; then
  printf 'error: age identity %s is missing, unreadable, or empty\n' "$age_key_file" >&2
  exit 1
fi

if [ ! -f "$token_file" ] || [ ! -r "$token_file" ] || [ ! -s "$token_file" ]; then
  printf 'error: encrypted token %s is missing, unreadable, or empty (is /mnt/vault mounted?)\n' "$token_file" >&2
  exit 1
fi

# Decrypt in memory and strip trailing CR/LF. Do not echo the value.
token=$(age -d -i "$age_key_file" "$token_file" | tr -d '\r\n')
if [ -z "$token" ]; then
  printf 'error: decrypted %s produced an empty token\n' "$token_file" >&2
  exit 1
fi

export CARGO_REGISTRY_TOKEN=$token
unset token
export TRUST_CRATE=$1
export TRUST_REPO=$2

python3 - <<'PY'
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

token = os.environ["CARGO_REGISTRY_TOKEN"]
crate = os.environ["TRUST_CRATE"]
repo = os.environ["TRUST_REPO"]
owner = "neotales"
workflow = "release.yml"
list_url = "https://crates.io/api/v1/trusted_publishing/github_configs"
create_url = list_url


def error_message(raw):
    try:
        data = json.loads(raw.decode())
    except Exception:
        return "non-json error body"
    if not isinstance(data, dict):
        return "unexpected error body"
    err = data.get("errors", data.get("error"))
    parts = []
    if isinstance(err, list):
        for item in err:
            if isinstance(item, dict):
                detail = item.get("detail")
                if isinstance(detail, str):
                    parts.append(detail)
            elif isinstance(item, str):
                parts.append(item)
    elif isinstance(err, dict):
        detail = err.get("detail")
        if isinstance(detail, str):
            parts.append(detail)
    elif isinstance(err, str):
        parts.append(err)
    text = "; ".join(parts) if parts else "no error detail"
    return text[:300]


def request(method, url, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", token)
    req.add_header("User-Agent", "neotales-trust-publish (https://github.com/neotales)")
    req.add_header("Accept", "application/json")
    if body is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def fail_status(action, status, raw):
    print(
        f"error: {action} returned {status} ({error_message(raw)})",
        file=sys.stderr,
    )
    if status == 403:
        print("error: stopped on 403; no further trusted-publishing calls", file=sys.stderr)
        sys.exit(3)
    sys.exit(1)


def env_empty(value):
    return value is None or value == ""


def print_config(cfg):
    empty = "empty" if env_empty(cfg.get("environment")) else "set"
    print(
        "crate={crate} owner={owner} repo={repo} workflow={workflow} environment={empty}".format(
            crate=cfg.get("crate"),
            owner=cfg.get("repository_owner"),
            repo=cfg.get("repository_name"),
            workflow=cfg.get("workflow_filename"),
            empty=empty,
        ),
        flush=True,
    )


def matches(cfg):
    return (
        cfg.get("crate") == crate
        and cfg.get("repository_owner") == owner
        and cfg.get("repository_name") == repo
        and cfg.get("workflow_filename") == workflow
        and env_empty(cfg.get("environment"))
    )


def list_configs():
    query = urllib.parse.urlencode({"per_page": 100, "crate": crate})
    status, raw = request("GET", f"{list_url}?{query}")
    if status == 429:
        return "rate", None
    if status != 200:
        fail_status("list", status, raw)
    data = json.loads(raw.decode())
    configs = data.get("github_configs") or []
    meta = data.get("meta") or {}
    if meta.get("next_page"):
        print("error: trusted-publishing list was truncated", file=sys.stderr)
        sys.exit(1)
    if len(configs) >= 100:
        print("error: trusted-publishing list hit the page cap", file=sys.stderr)
        sys.exit(1)
    return "ok", configs


def list_with_retry():
    for attempt in range(5):
        kind, configs = list_configs()
        if kind == "ok":
            return configs
        time.sleep(30 * (attempt + 1))
    print("error: rate-limited while listing trusted publishers", file=sys.stderr)
    sys.exit(1)


configs = list_with_retry()
exact = [cfg for cfg in configs if matches(cfg)]
if exact:
    print("exists: not adding another")
    for cfg in exact:
        print_config(cfg)
    sys.exit(0)

if configs:
    print(
        "error: crate already has a different trusted publisher; not adding another",
        file=sys.stderr,
    )
    for cfg in configs:
        print_config(cfg)
    sys.exit(1)

status, raw = request(
    "POST",
    create_url,
    {
        "github_config": {
            "crate": crate,
            "repository_owner": owner,
            "repository_name": repo,
            "workflow_filename": workflow,
            "environment": None,
        }
    },
)
if status == 429:
    print("error: rate-limited while creating trusted publisher", file=sys.stderr)
    sys.exit(1)
if status not in (200, 201):
    fail_status("create", status, raw)

stored = [cfg for cfg in list_with_retry() if matches(cfg)]
if len(stored) != 1:
    print(
        f"error: expected one matching publisher after create, found {len(stored)}",
        file=sys.stderr,
    )
    sys.exit(1)
print("created")
print_config(stored[0])
PY
