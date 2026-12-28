import asyncio

import httpx

# 使用 JSONPlaceholder 模拟订单查询场景，实际接口返回的是文章数据。
BASE_URL = "https://jsonplaceholder.typicode.com"


async def get_order(
    client: httpx.AsyncClient,
    order_id: int,
) -> dict | None:
    url = f"{BASE_URL}/posts/{order_id}"

    try:
        print(f"开始查询订单：{order_id}")

        response = await client.get(url)
        response.raise_for_status()

        order = response.json()

        print(f"查询完成：{order_id}")

        return order

    except httpx.TimeoutException:
        print(f"订单 {order_id} 查询超时")

    except httpx.HTTPStatusError as exc:
        print(f"订单 {order_id} HTTP 状态错误：{exc.response.status_code}")

    except httpx.RequestError as exc:
        print(f"订单 {order_id} 请求失败：{exc}")

    return None


async def main() -> None:
    async with httpx.AsyncClient(
        timeout=10.0,
    ) as client:
        results = await asyncio.gather(
            get_order(client, 1),
            get_order(client, 2),
            get_order(client, 99999),
        )
        for order in results:
            if order is None:
                print("订单查询失败，跳过结果输出")
                continue
            print(f"订单编号：{order['id']},标题：{order['title']},")


if __name__ == "__main__":
    asyncio.run(main())
