# Ibexa Agentic Marketing Platform Python API client

Python client for the Ibexa Agentic Marketing Platform REST API, generated with
[openapi-python-client](https://github.com/openapi-generators/openapi-python-client)
from <https://api.ibexa.ai/api/v1/openapi.json>, which contains the public API endpoints.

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
from iamp.api.login import login
from iamp.models import BodyLoginLogin

BASE_URL = "https://api.ibexa.ai"

with Client(base_url=BASE_URL) as anonymous:
    tokens = login.sync(
        client=anonymous,
        body=BodyLoginLogin(username="me@example.com", password="secret"),
    )

if tokens is None:
    raise SystemExit("Login failed")

client = AuthenticatedClient(base_url=BASE_URL, token=tokens.access_token)
```

`AuthenticatedClient` sends `Authorization: Bearer <token>`. When the access token expires, call
`iamp.api.login.refresh_token` with `tokens.refresh_token` to get a new one.

### Creating an agent execution

```python
from iamp.api.executions import create_execution
from iamp.models import CreateExecutionPayloadSchema, CreateExecutionPayloadSchemaArgs

execution = create_execution.sync(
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

The generated `iamp.api.executions.attach_execution_stream` function buffers the whole response, so
use the built-in `iamp.sse` helpers instead. They decode the stream incrementally and, on a dropped
connection, reconnect transparently with the last received `Last-Event-ID` (no duplicated or lost
events). Iteration ends after the terminal event (`done`, `error` or `no_active_run`).

```python
from iamp.sse import EventType, stream_execution

with stream_execution(client, execution.id) as stream:
    for event in stream:
        if event.event == EventType.TOKEN:
            print(event.data, end="", flush=True)
        elif event.event == EventType.DONE:
            print("\nStatus:", event.json()["status"])
```

Each `ServerSentEvent` has `event`, `data`, `id`, `retry` and a `json()` helper. If you only need the
outcome, `stream_execution(client, execution.id).result()` returns the terminal event.

Async variant:

```python
from iamp.sse import astream_execution

async with astream_execution(client, execution.id) as stream:
    async for event in stream:
        ...
```

Conversation messages stream the same way: `stream_message(client, conversation_id, body)` sends a
message (`POST`) and streams the reply, resuming with `GET` so the message is never re-sent, and
`stream_conversation(client, conversation_id)` watches the in-flight response. Async versions are
`astream_message` and `astream_conversation`.

Options (all optional keyword arguments): `max_reconnects` (default 5), `reconnect_delay` in seconds
(default 1.0; overridden by the server's `retry` field), `read_timeout` (default: none) and
`last_event_id` to resume a stream you were watching earlier. `StreamInterruptedError` is raised when
the stream cannot be resumed; non-200 responses raise `iamp.errors.UnexpectedStatus`. A
`streaming_busy` error from the server is retried automatically instead of being surfaced.

The `iamp/sse/` package is hand-written; `scripts/generate.sh` preserves it when regenerating.

## Regenerating

Run the **Update client** GitHub workflow (manual trigger), or locally:

```bash
uv sync --group dev
uv run bash scripts/generate.sh
```

This downloads the official spec, applies generator compatibility fixes
(`scripts/prepare_openapi.py`, output in `spec/openapi.prepared.json`) and regenerates `iamp/`.

## Quality

```bash
uv run ruff check . && uv run ruff format --check .
```

## Publishing

The **Publish to ghcr.io** workflow builds the wheel/sdist and pushes them as an OCI artifact
to `ghcr.io/ibexa/agent-platform-python-api` (tagged with the version and `latest`).
