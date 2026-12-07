# Ibexa Agent Platform Python API client

Python client for the Ibexa Agentic Marketing Platform REST API, generated with
[openapi-python-client](https://github.com/openapi-generators/openapi-python-client)
from <https://api.ibexa.ai/api/v1/openapi.json>. Only endpoints tagged `public` are included.

License: GPL-2.0-only (see `LICENSE`).

## Installation

Requires Python 3.11+. Runtime dependencies: `httpx2` and `attrs`.

```bash
pip install iamp-*.whl   # wheel from `uv build` or the ghcr.io artifact
```

## Usage

Every endpoint is a module under `iamp.api.<tag>` exposing `sync`, `sync_detailed`, `asyncio` and
`asyncio_detailed`. The `*_detailed` variants also return the status code, headers and raw body.

### Authentication

Log in with email and password to get an access token (short-lived JWT) and a refresh token:

```python
from iamp import AuthenticatedClient, Client
from iamp.api.login import login_login
from iamp.models import BodyLoginLogin

BASE_URL = "https://api.ibexa.ai"

with Client(base_url=BASE_URL) as anonymous:
    tokens = login_login.sync(
        client=anonymous,
        body=BodyLoginLogin(username="me@example.com", password="secret"),
    )

if tokens is None:
    raise SystemExit("Login failed")

client = AuthenticatedClient(base_url=BASE_URL, token=tokens.access_token)
```

`AuthenticatedClient` sends `Authorization: Bearer <token>`. When the access token expires, call
`iamp.api.login.login_refresh_token` with `tokens.refresh_token` to get a new one.

### Creating an agent execution

```python
from iamp.api.executions import executions_create_execution
from iamp.models import CreateExecutionPayloadSchema, CreateExecutionPayloadSchemaArgs

execution = executions_create_execution.sync(
    client=client,
    body=CreateExecutionPayloadSchema(
        agent_id=42,
        args=CreateExecutionPayloadSchemaArgs.from_dict({"topic": "spring campaign"}),
    ),
)
print(execution.id)
```

`sync` returns the parsed model on success (`201`) and `None` for error responses such as `401` or
`402` (no credits left). Use `sync_detailed` to inspect the status code, or create the client with
`raise_on_unexpected_status=True` to get exceptions instead.

### Consuming the execution event stream

`GET /api/v1/executions/{execution_id}/stream` is a Server-Sent Events endpoint. It emits `queued`,
`started`, then the agent's frames (`token`, `tool_call_start`, `tool_call_end`, `tool_call_error`,
`mcp_auth_required`, `message`) and finally `done`, carrying the terminal `status` and the `result`.

The generated `executions_attach_execution_stream` function buffers the whole response, so to
consume events as they arrive, stream through the client's underlying HTTP client:

```python
import json
from collections.abc import Iterator


def sse_events(client: AuthenticatedClient, path: str) -> Iterator[tuple[str, str]]:
    headers = {"Accept": "text/event-stream"}
    with client.get_httpx_client().stream("GET", path, headers=headers) as response:
        response.raise_for_status()
        event, data = "message", []
        for line in response.iter_lines():
            if line == "":
                if data:
                    yield event, "\n".join(data)
                event, data = "message", []
            elif line.startswith("event:"):
                event = line.removeprefix("event:").strip()
            elif line.startswith("data:"):
                data.append(line.removeprefix("data:").removeprefix(" "))


with client:
    for event, data in sse_events(client, f"/api/v1/executions/{execution.id}/stream"):
        if event == "token":
            print(data, end="", flush=True)
        elif event == "done":
            outcome = json.loads(data)
            print("\nStatus:", outcome["status"])
            break
```

To resume after a dropped connection, send the id of the last received event in the
`Last-Event-ID` header.

## Regenerating

Run the **Update client** GitHub workflow (manual trigger), or locally:

```bash
uv sync --group dev
uv run bash scripts/generate.sh
```

This downloads the spec, filters it to `public` operations (`scripts/prepare_openapi.py`,
output in `spec/openapi.public.json`) and regenerates `iamp/`.

## Quality

```bash
uv run ruff check . && uv run ruff format --check .
```

## Publishing

The **Publish to ghcr.io** workflow builds the wheel/sdist and pushes them as an OCI artifact
to `ghcr.io/ibexa/agent-platform-python-api` (tagged with the version and `latest`).
