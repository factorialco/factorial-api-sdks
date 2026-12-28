"""Every non-2xx response raises UnexpectedStatus, whether or not the spec documents it."""

from __future__ import annotations

import asyncio
import importlib
import json
from collections.abc import Callable
from types import ModuleType
from typing import Any

import httpx
import pytest

DOCUMENTED_STATUSES = [400, 401, 402, 403, 404, 409, 410, 422, 428, 500, 502, 504]
UNDOCUMENTED_STATUSES = [302, 418, 429, 503]

ERROR_BODY = json.dumps(
    {"errors": [{"code": "unauthorized", "message": "expired", "field": None}]}
).encode()

SUBSCRIPTION = {
    "id": "1",
    "target_url": "https://example.com/hook",
    "type": "ats/job_posting/create",
    "subscription_type": "ats/job_posting/create",
    "company_id": "1",
    "name": "Hook",
    "challenge": None,
    "enabled": True,
    "api_version": "2026-10-01",
}

Respond = Callable[[httpx.Request], httpx.Response]
Call = Callable[[Any], Any]


async def _collect(subscriptions: Any) -> list[Any]:
    return [item async for item in await subscriptions.paginate_async()]


CALLS: dict[str, Call] = {
    "list": lambda s: s.list(),
    "get": lambda s: s.get("1"),
    "create": lambda s: s.create(),
    "update": lambda s: s.update("1"),
    "delete": lambda s: s.delete("1"),
    "paginate": lambda s: list(s.paginate()),
    "all": lambda s: s.all(),
    "list_async": lambda s: asyncio.run(s.list_async()),
    "get_async": lambda s: asyncio.run(s.get_async("1")),
    "create_async": lambda s: asyncio.run(s.create_async()),
    "update_async": lambda s: asyncio.run(s.update_async("1")),
    "delete_async": lambda s: asyncio.run(s.delete_async("1")),
    "paginate_async": lambda s: asyncio.run(_collect(s)),
}


@pytest.fixture
def unexpected_status(sdk: ModuleType) -> type[Exception]:
    errors = importlib.import_module(f"{sdk.__name__}.generated.errors")
    error_class: type[Exception] = errors.UnexpectedStatus
    return error_class


@pytest.fixture
def client(sdk: ModuleType) -> Any:
    return sdk.FactorialClient(token="test-token", base_url="https://api.example.com")


@pytest.fixture
def respond_with(monkeypatch: pytest.MonkeyPatch) -> Callable[[Respond], None]:
    """Answer every request of the sync and async httpx transports with a handler."""

    def install(respond: Respond) -> None:
        async def respond_async(_: httpx.AsyncHTTPTransport, req: httpx.Request) -> httpx.Response:
            return respond(req)

        monkeypatch.setattr(httpx.HTTPTransport, "handle_request", lambda _, req: respond(req))
        monkeypatch.setattr(httpx.AsyncHTTPTransport, "handle_async_request", respond_async)

    return install


def _page(ids: list[str], *, end_cursor: str, has_next: bool) -> dict[str, Any]:
    return {
        "data": [{**SUBSCRIPTION, "id": id_} for id_ in ids],
        "meta": {
            "has_previous_page": False,
            "has_next_page": has_next,
            "end_cursor": end_cursor,
            "limit": 2,
            "total": 3,
        },
    }


@pytest.mark.parametrize("status", DOCUMENTED_STATUSES + UNDOCUMENTED_STATUSES)
@pytest.mark.parametrize("call", CALLS.values(), ids=CALLS.keys())
def test_non_2xx_raises_with_status_and_body(
    client: Any,
    respond_with: Callable[[Respond], None],
    unexpected_status: type[Exception],
    call: Call,
    status: int,
) -> None:
    respond_with(lambda _: httpx.Response(status, content=ERROR_BODY))

    with pytest.raises(unexpected_status) as raised:
        call(client.api_public.webhook_subscriptions)

    error: Any = raised.value
    assert error.status_code == status
    assert error.content == ERROR_BODY


@pytest.mark.parametrize(
    "body",
    [b'{"error": "invalid_token"}', b"<html>Bad gateway</html>", b"[]", b""],
    ids=["other-json", "html", "json-array", "empty"],
)
@pytest.mark.parametrize("call", CALLS.values(), ids=CALLS.keys())
def test_error_body_in_another_shape_keeps_the_status(
    client: Any,
    respond_with: Callable[[Respond], None],
    unexpected_status: type[Exception],
    call: Call,
    body: bytes,
) -> None:
    respond_with(lambda _: httpx.Response(401, content=body))

    with pytest.raises(unexpected_status) as raised:
        call(client.api_public.webhook_subscriptions)

    error: Any = raised.value
    assert error.status_code == 401
    assert error.content == body


@pytest.mark.parametrize("name", ["all", "paginate", "paginate_async"])
def test_error_on_a_later_page_raises(
    client: Any,
    respond_with: Callable[[Respond], None],
    unexpected_status: type[Exception],
    name: str,
) -> None:
    def respond(request: httpx.Request) -> httpx.Response:
        if "after_id" in request.url.params:
            return httpx.Response(401, content=ERROR_BODY)
        return httpx.Response(200, json=_page(["1", "2"], end_cursor="c1", has_next=True))

    respond_with(respond)

    with pytest.raises(unexpected_status):
        CALLS[name](client.api_public.webhook_subscriptions)


@pytest.mark.parametrize("name", ["get", "update", "delete", "create"])
@pytest.mark.parametrize("suffix", ["", "_async"], ids=["sync", "async"])
def test_2xx_returns_the_parsed_resource(
    client: Any, respond_with: Callable[[Respond], None], name: str, suffix: str
) -> None:
    status = 201 if name == "create" else 200
    respond_with(lambda _: httpx.Response(status, json=SUBSCRIPTION))

    subscription = CALLS[name + suffix](client.api_public.webhook_subscriptions)

    assert subscription.id == "1"
    assert subscription.target_url == "https://example.com/hook"


@pytest.mark.parametrize("name", ["list", "list_async"])
def test_2xx_list_returns_one_page(
    client: Any, respond_with: Callable[[Respond], None], name: str
) -> None:
    page = _page(["1", "2"], end_cursor="c1", has_next=True)
    respond_with(lambda _: httpx.Response(200, json=page))

    result = CALLS[name](client.api_public.webhook_subscriptions)

    assert [s.id for s in result.data] == ["1", "2"]


@pytest.mark.parametrize("name", ["all", "paginate", "paginate_async"])
def test_2xx_pagination_follows_the_cursor(
    client: Any, respond_with: Callable[[Respond], None], name: str
) -> None:
    def respond(request: httpx.Request) -> httpx.Response:
        if request.url.params.get("after_id") == "c1":
            return httpx.Response(200, json=_page(["3"], end_cursor="c2", has_next=False))
        return httpx.Response(200, json=_page(["1", "2"], end_cursor="c1", has_next=True))

    respond_with(respond)

    result = CALLS[name](client.api_public.webhook_subscriptions)

    assert [s.id for s in result] == ["1", "2", "3"]
