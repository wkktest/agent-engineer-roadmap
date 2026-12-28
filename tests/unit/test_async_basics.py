import asyncio

import pytest

from agent_engineer.exercises.async_basics import cancellation_demo


# pytest 测试命令：  uv run pytest tests/unit/test_async_basics.py -v
async def async_add(a: int, b: int) -> int:
    await asyncio.sleep(0.1)
    return a + b


# 异步测试  要用 async 定义def
@pytest.mark.asyncio
async def test_async_add() -> None:
    result = await async_add(1, 2)
    # awite 等待协程执行
    assert result == 3


# 标记异步测试
@pytest.mark.asyncio
async def test_async_add_with_zero() -> None:
    result = await async_add(10, 0)
    assert result == 10


async def async_error() -> None:
    await asyncio.sleep(0.1)
    raise ValueError("订单查询失败")


async def async_timeout() -> None:
    await asyncio.sleep(5)


# - pytest.raises()：验证异步函数抛出的异常。
@pytest.mark.asyncio
async def test_async_error() -> None:
    with pytest.raises(ValueError, match="订单查询失败"):
        # 异步报错： ValueError 类型的
        await async_error()


# - asyncio.wait_for()：验证超时行为。
@pytest.mark.asyncio
async def test_async_timeout() -> None:
    with pytest.raises(TimeoutError):
        # 异步报错 超时
        await asyncio.wait_for(
            async_timeout(),
            timeout=0.1,
        )


# - asyncio.gather()：验证并发执行结果及顺序。
@pytest.mark.asyncio
async def test_async_gather() -> None:
    results = await asyncio.gather(
        async_add(1, 2),
        async_add(3, 4),
        async_add(5, 6),
    )
    assert results == [3, 7, 11]


# 验证 异步 cancel
@pytest.mark.asyncio
async def test_async_cancel() -> None:
    await cancellation_demo()


@pytest.mark.asyncio
async def test_async_cancellation() -> None:
    cleanup_called = False

    async def worker() -> None:
        nonlocal cleanup_called
        try:
            await asyncio.sleep(10)
        except asyncio.CancelledError:
            raise
        finally:
            cleanup_called = True

    task = asyncio.create_task(worker())
    await asyncio.sleep(0)
    task.cancel()

    with pytest.raises(asyncio.CancelledError):
        await task

    assert cleanup_called is True
