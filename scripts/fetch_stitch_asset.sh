#!/bin/zsh
set -euo pipefail

if [[ "${1:-}" == "--help" || "$#" -lt 2 || "$#" -gt 3 ]]; then
  cat <<'EOF'
Usage:
  fetch_stitch_asset.sh <download-url> <output-path> [accept-header]

Examples:
  fetch_stitch_asset.sh "https://example.com/file.html" ".stitch/cache/screens/1/2/screen.html"
  fetch_stitch_asset.sh "https://example.com/file.png" ".stitch/cache/screens/1/2/screen.png" "image/png"
EOF
  exit 0
fi

url="$1"
output_path="$2"
accept_header="${3:-}"

if [[ -z "$url" ]]; then
  echo "download-url must not be empty" >&2
  exit 1
fi

mkdir -p "$(dirname "$output_path")"

curl_args=(
  -L
  --fail
  --silent
  --show-error
  "$url"
  -o
  "$output_path"
)

if [[ -n "$accept_header" ]]; then
  curl_args=(
    -H
    "Accept: $accept_header"
    "${curl_args[@]}"
  )
fi

curl "${curl_args[@]}"
echo "$output_path"
