#!/usr/bin/env bash
#
# Publish one crate directory with the age-encrypted token at /mnt/vault/cargo_token.
#
#   publish.sh x509
#   publish.sh /home/dev/work/rs/x509
#
# The token is decrypted in memory with ~/.config/age/atlas.key and passed to
# cargo through the environment. It is not printed, written to disk, or placed
# on the command line. Override paths with CARGO_TOKEN_FILE / AGE_KEY_FILE.

set -euo pipefail

usage() {
  printf 'usage: %s <crate-dir>\n' "${0##*/}" >&2
  exit 2
}

[ "$#" -eq 1 ] || usage

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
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

dir=$1
if [ ! -d "$dir" ]; then
  dir=$root/$1
fi

if [ ! -f "$dir/Cargo.toml" ]; then
  printf 'error: %s has no Cargo.toml\n' "$dir" >&2
  exit 1
fi

dir=$(cd -- "$dir" && pwd)

# Decrypt in memory and strip trailing CR/LF. Do not echo the value.
token=$(age -d -i "$age_key_file" "$token_file" | tr -d '\r\n')
if [ -z "$token" ]; then
  printf 'error: decrypted %s produced an empty token\n' "$token_file" >&2
  exit 1
fi

export CARGO_REGISTRY_TOKEN=$token
unset token

cd -- "$dir"
cargo publish --locked
