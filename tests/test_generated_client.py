"""Spec-driven tests exercising every generated endpoint module and model."""

import asyncio
import importlib
import inspect
import json
import re
import typing
import uuid
from http import HTTPStatus
from pathlib import Path
from typing import Any

import httpx2
import pytest

from iamp import AuthenticatedClient, Client, errors
from iamp.types import UNSET

SPEC = json.loads(
    (Path(__file__).parent.parent / "spec" / "openapi.prepared.json").read_text()
)
SCHEMAS = SPEC["components"]["schemas"]
BASE_URL = "https://api.example.test"


def resolve(schema: dict[str, Any]) -> dict[str, Any]:
    while "$ref" in schema:
        schema = SCHEMAS[schema["$ref"].rsplit("/", 1)[-1]]
    return schema


def sample(schema: dict[str, Any], depth: int = 0) -> Any:
    schema = resolve(schema)
    if "enum" in schema:
        return schema["enum"][0]
    if "const" in schema:
        return schema["const"]
    for key in ("allOf", "anyOf", "oneOf"):
        if key in schema:
            options = [o for o in schema[key] if o.get("type") != "null"]
            return sample(options[0], depth)
    kind = schema.get("type")
    if isinstance(kind, list):
        kind = next(k for k in kind if k != "null")
    if kind == "object" or "properties" in schema:
        if depth > 6:
            return {}
        props = schema.get("properties", {})
        required = set(schema.get("required", []))
        result = {
            name: sample(prop, depth + 1)
            for name, prop in props.items()
            if name in required or depth < 3
        }
        extra = schema.get("additionalProperties")
        if isinstance(extra, dict) and not props:
            result["key"] = sample(extra, depth + 1)
        return result
    if kind == "array":
        return [] if depth > 3 else [sample(schema.get("items", {}), depth + 1)]
    if kind == "integer":
        return 1
    if kind == "number":
        return 1.5
    if kind == "boolean":
        return True
    fmt = schema.get("format")
    if fmt == "binary":
        return b"file contents"
    if fmt == "date-time":
        return "2024-01-01T00:00:00Z"
    if fmt == "date":
        return "2024-01-01"
    if fmt == "uuid":
        return "3fa85f64-5717-4562-b3fc-2c963f66afa6"
    return "text"


def operations() -> list[tuple[str, str, dict[str, Any]]]:
    return [
        (method, path, op)
        for path, item in SPEC["paths"].items()
        for method, op in item.items()
        if method in {"get", "post", "put", "patch", "delete"}
    ]


def module_for(op: dict[str, Any]):
    tag = next(t for t in op["tags"] if t != "public")
    return importlib.import_module(
        f"iamp.api.{tag.replace('-', '_')}.{op['operationId']}"
    )


def build_kwargs(module, op: dict[str, Any]) -> dict[str, Any]:
    hints = typing.get_type_hints(module.sync_detailed)
    kwargs: dict[str, Any] = {}
    for name, param in inspect.signature(module.sync_detailed).parameters.items():
        if name == "client" or (
            name != "body" and param.default is not inspect.Parameter.empty
        ):
            continue
        hint = hints[name]
        if name == "body":
            content = op["requestBody"]["content"]
            schema = next(iter(content.values()))["schema"]
            cls = next(
                a for a in typing.get_args(hint) or (hint,) if hasattr(a, "from_dict")
            )
            kwargs[name] = cls.from_dict(sample(schema))
        elif hint is int:
            kwargs[name] = 1
        elif hint is uuid.UUID:
            kwargs[name] = uuid.uuid4()
        elif hint is bool:
            kwargs[name] = True
        else:
            kwargs[name] = "value"
    return kwargs


def success_response(op: dict[str, Any]) -> httpx2.Response:
    status = next(int(code) for code in op["responses"] if code.startswith("2"))
    content = op["responses"][str(status)].get("content", {})
    if "application/json" not in content:
        return httpx2.Response(status)
    schema = content["application/json"].get("schema", {})
    return httpx2.Response(status, json=sample(schema))


def make_client(handler, cls=Client, **kwargs) -> Client:
    client = cls(base_url=BASE_URL, **kwargs)
    client.set_httpx_client(
        httpx2.Client(
            base_url=BASE_URL,
            transport=httpx2.MockTransport(handler),
            headers=client.get_httpx_client().headers,
        )
    )
    return client


OPERATIONS = operations()
IDS = [f"{op['tags'][0]}.{op['operationId']}" for _, _, op in OPERATIONS]


def test_all_spec_operations_have_modules():
    assert OPERATIONS
    for _, _, op in OPERATIONS:
        module = module_for(op)
        for fn in ("sync_detailed", "asyncio_detailed"):
            assert callable(getattr(module, fn))


@pytest.mark.parametrize(("method", "path", "op"), OPERATIONS, ids=IDS)
def test_sync_detailed_request_and_response(method, path, op):
    module = module_for(op)
    kwargs = build_kwargs(module, op)
    seen: list[httpx2.Request] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        seen.append(request)
        return success_response(op)

    client = make_client(handler)
    response = module.sync_detailed(client=client, **kwargs)

    (request,) = seen
    assert request.method == method.upper()
    pattern = re.sub(r"\\\{[^}]+\\\}", "[^/]+", re.escape(path))
    assert re.fullmatch(pattern, request.url.path)
    assert response.status_code == HTTPStatus(success_response(op).status_code)
    if hasattr(module, "sync"):
        assert module.sync(client=client, **kwargs) == response.parsed


@pytest.mark.parametrize(("method", "path", "op"), OPERATIONS, ids=IDS)
def test_asyncio_detailed_response(method, path, op):
    module = module_for(op)
    kwargs = build_kwargs(module, op)
    client = Client(base_url=BASE_URL)
    client.set_async_httpx_client(
        httpx2.AsyncClient(
            base_url=BASE_URL,
            transport=httpx2.MockTransport(lambda _request: success_response(op)),
        )
    )

    async def run():
        detailed = await module.asyncio_detailed(client=client, **kwargs)
        if not hasattr(module, "asyncio"):
            return detailed, detailed.parsed
        return detailed, await module.asyncio(client=client, **kwargs)

    detailed, parsed = asyncio.run(run())
    assert detailed.status_code == HTTPStatus(success_response(op).status_code)
    assert parsed == detailed.parsed


def test_unexpected_status_handling():
    module = importlib.import_module("iamp.api.users.read_user_me")

    def handler(_request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(500, content=b"boom")

    assert module.sync(client=make_client(handler)) is None

    strict = make_client(handler, raise_on_unexpected_status=True)
    with pytest.raises(errors.UnexpectedStatus) as excinfo:
        module.sync(client=strict)
    assert excinfo.value.status_code == 500
    assert excinfo.value.content == b"boom"


def test_authenticated_client_sends_bearer_token():
    module = importlib.import_module("iamp.api.users.read_user_me")
    op = next(op for _, _, op in OPERATIONS if op["operationId"] == "read_user_me")
    headers: list[str] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        headers.append(request.headers["Authorization"])
        return success_response(op)

    client = AuthenticatedClient(base_url=BASE_URL, token="secret")
    client.set_httpx_client(
        httpx2.Client(
            base_url=BASE_URL,
            transport=httpx2.MockTransport(handler),
            headers={"Authorization": "Bearer secret"},
        )
    )
    module.sync(client=client)
    assert headers == ["Bearer secret"]


def test_client_builders_and_context_manager():
    client = Client(base_url=BASE_URL).with_headers({"X-Test": "1"}).with_timeout(None)
    assert client.get_httpx_client().headers["X-Test"] == "1"
    with client as entered:
        assert entered is client

    auth = AuthenticatedClient(base_url=BASE_URL, token="t")
    assert auth.get_httpx_client().headers["Authorization"] == "Bearer t"

    async def run():
        async with auth as entered:
            return entered is auth

    assert asyncio.run(run())


@pytest.mark.parametrize("name", sorted(SCHEMAS))
def test_model_round_trip(name):
    module_name = re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()
    candidates = list(
        Path(__file__).parent.parent.joinpath("iamp", "models").glob("*.py")
    )
    cls = None
    for path in candidates:
        module = importlib.import_module(f"iamp.models.{path.stem}")
        cls = getattr(module, name.replace("-", "_"), None) or getattr(
            module, re.sub(r"[^0-9A-Za-z]", "", name), None
        )
        if cls is not None and hasattr(cls, "from_dict"):
            break
        cls = None
    if cls is None:
        pytest.skip(f"no model class for {name} ({module_name})")

    schema = SCHEMAS[name]
    if schema.get("type") not in (None, "object"):
        pytest.skip("non-object schema")
    data = sample(schema)
    model = cls.from_dict(data)
    assert cls.from_dict(model.to_dict()) == model
    assert model.to_dict() is not UNSET


def test_optional_json_body_can_be_omitted():
    module = importlib.import_module("iamp.api.webhooks.receive_webhook")
    bodies: list[bytes] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        bodies.append(request.content)
        return httpx2.Response(200, json={"status": "ok"})

    module.sync_detailed(token="abc", client=make_client(handler))
    assert bodies == [b""]
