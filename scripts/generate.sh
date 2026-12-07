#!/usr/bin/env bash
# Regenerate the client from the live spec, keeping only `public` endpoints.
# Usage: scripts/generate.sh [spec-url-or-path]
set -euo pipefail
cd "$(dirname "$0")/.."

SOURCE="${1:-https://api.ibexa.ai/api/v1/openapi.json}"

python scripts/prepare_openapi.py --source "$SOURCE"
openapi-python-client generate \
    --path spec/openapi.public.json \
    --config openapi-python-client-config.yml \
    --meta none \
    --output-path ibexa_agent_platform_client \
    --overwrite
