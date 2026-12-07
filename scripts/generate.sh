#!/usr/bin/env bash
# Regenerate the client from the live spec, keeping only `public` endpoints.
# Hand-written code (iamp/sse) is preserved.
# Usage: scripts/generate.sh [spec-url-or-path]
set -euo pipefail
cd "$(dirname "$0")/.."

SOURCE="${1:-https://api.ibexa.ai/api/v1/openapi.json}"
HANDWRITTEN=(sse)
KEEP="$(mktemp -d)"
restore() {
    for name in "${HANDWRITTEN[@]}"; do
        [ -e "$KEEP/$name" ] && rm -rf "iamp/$name" && mv "$KEEP/$name" "iamp/$name"
    done
    rm -rf "$KEEP"
}
trap restore EXIT

python scripts/prepare_openapi.py --source "$SOURCE"
for name in "${HANDWRITTEN[@]}"; do
    [ -e "iamp/$name" ] && mv "iamp/$name" "$KEEP/$name"
done
rm -rf iamp
openapi-python-client generate \
    --path spec/openapi.public.json \
    --config openapi-python-client-config.yml \
    --meta none \
    --output-path iamp \
    --overwrite
python scripts/patch_generated.py iamp/api
