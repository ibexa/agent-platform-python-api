# Ibexa Agent Platform Python API client

Python client for the Ibexa Agentic Marketing Platform REST API, generated with
[openapi-python-client](https://github.com/openapi-generators/openapi-python-client)
from <https://api.ibexa.ai/api/v1/openapi.json>. Only endpoints tagged `public` are included.

License: GPL-2.0-only (see `LICENSE`).

## Regenerating

Run the **Update client** GitHub workflow (manual trigger), or locally:

```bash
uv sync --group dev
uv run scripts/generate.sh
```

This downloads the spec, filters it to `public` operations (`scripts/prepare_openapi.py`,
output in `spec/openapi.public.json`) and regenerates `ibexa_agent_platform_client/`.

## Quality

```bash
uv run ruff check . && uv run ruff format --check .
```

## Publishing

The **Publish to ghcr.io** workflow builds the wheel/sdist and pushes them as an OCI artifact
to `ghcr.io/ibexa/agent-platform-python-api` (tagged with the version and `latest`).
