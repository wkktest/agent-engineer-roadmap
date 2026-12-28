import asyncio
import time

# 并发数限制：2
semaphore = asyncio.Semaphore(2)


async def get_order(order_id: str) -> str:
    async with semaphore:
        print(f"开始查询订单：{order_id}")
        await asyncio.sleep(2)
        print(f"查询完成：{order_id}")
        return f"订单：{order_id}"


async def cancellation_demo() -> None:
    # 1. 创建一个执行 10 秒的异步任务
    # 2. 主任务等待 2 秒
    # 3. 主任务调用 task.cancel()
    # 4. 等待子任务结束
    # 5. 捕获 asyncio.CancelledError
    task = asyncio.create_task(long_running_task())
    await asyncio.sleep(2)
    print("cancel")
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("主任务取消")


async def long_running_task() -> None:
    try:
        print("任务开始")
        await asyncio.sleep(10)
        print("任务结束")
    except asyncio.CancelledError:
        print("任务接收取消信号")
        raise
    finally:
        print("清理资源")


async def timeout_demo() -> None:
    try:
        await asyncio.wait_for(
            long_running_task(),
            timeout=3,
        )
    except TimeoutError:
        print("任务执行超时")


async def main() -> None:
    start_time = time.perf_counter()

    results = await asyncio.gather(
        get_order("10001"),
        get_order("10002"),
        get_order("10003"),
        get_order("10004"),
        get_order("10005"),
    )

    for result in results:
        print(result)

    elapsed = time.perf_counter() - start_time
    print(f"总耗时：{elapsed:.2f} 秒")


if __name__ == "__main__":
    asyncio.run(main())
