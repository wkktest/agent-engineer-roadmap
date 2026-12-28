import httpx
import pytest

from agent_engineer.exercises.async_http import get_order

# 运行测试命令： uv run pytest tests/unit/test_async_http.py -v
# 使用mock验证


@pytest.mark.asyncio
async def test_get_order_success() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/posts/1"

        return httpx.Response(
            200,
            json={
                "id": 1,
                "title": "test order",
            },
        )

    # 定义mock
    transport = httpx.MockTransport(handler)

    async with httpx.AsyncClient(
        transport=transport,
    ) as client:
        result = await get_order(client, 1)

    assert result is not None
    assert result["id"] == 1
    assert result["title"] == "test order"


@pytest.mark.asyncio
async def test_get_order_http_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            404,
            json={"detail": "not found"},
        )

    transport = httpx.MockTransport(handler)
    async with httpx.AsyncClient(
        transport=transport,
    ) as client:
        result = await get_order(client, 99999)
    assert result is None


# 直接返回：ConnectError 异常
@pytest.mark.asyncio
async def test_get_order_request_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError(
            "connection failed",
            request=request,
        )

    transport = httpx.MockTransport(handler)
    async with httpx.AsyncClient(
        transport=transport,
    ) as client:
        result = await get_order(client, 1)

    assert result is None


@pytest.mark.asyncio
async def test_get_order_timeout() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout(
            "request timeout",
            request=request,
        )

    transport = httpx.MockTransport(handler)
    async with httpx.AsyncClient(
        transport=transport,
    ) as client:
        result = await get_order(client, 1)

    assert result is None
