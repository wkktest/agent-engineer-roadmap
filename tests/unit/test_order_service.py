from decimal import Decimal

import pytest

from agent_engineer.core.exceptions import OrderNotFoundError
from agent_engineer.schemas.order import OrderQueryRequest
from agent_engineer.services.order_service import OrderService


@pytest.fixture
def order_service() -> OrderService:
    """创建订单服务测试实例。"""
    return OrderService()


def test_get_order_success(order_service: OrderService) -> None:
    """测试正常查询订单。

    验证内容：
    1. 可以根据订单编号查询订单。
    2. 查询结果返回正确的订单编号。
    3. 查询结果返回正确的订单状态。
    4. 查询结果返回正确的订单金额。
    """
    # 准备：创建有效的订单查询请求。
    request = OrderQueryRequest(
        order_id="10001",
        user_id="U001",
    )

    # 执行：调用 Service 查询订单。
    result = order_service.get_order(request)

    # 断言：返回的订单信息正确。
    assert result.order_id == "10001"
    assert result.status == "shipped"
    assert result.amount == Decimal("299.9")


@pytest.mark.parametrize(
    ("order_id", "user_id"),
    [
        ("10002", "U001"),
        ("10001", "U002"),
    ],
    ids=[
        "order_not_found",
        "user_id_mismatch",
    ],
)
def test_get_order_not_found(
    order_service: OrderService,
    order_id: str,
    user_id: str,
) -> None:
    """测试订单不存在或订单不属于当前用户。

    验证内容：
    1. 订单不存在时抛出 OrderNotFoundError。
    2. 订单不属于当前用户时抛出 OrderNotFoundError。
    3. 异常中保存正确的订单编号。
    4. 异常消息正确。
    """
    # 准备：创建订单查询请求。
    request = OrderQueryRequest(
        order_id=order_id,
        user_id=user_id,
    )

    # 执行：查询订单，验证是否抛出预期异常。
    with pytest.raises(OrderNotFoundError) as exc_info:
        order_service.get_order(request)

    # 断言：异常中保存的订单编号正确。
    assert exc_info.value.order_id == order_id

    # 断言：异常消息正确。
    assert str(exc_info.value) == f"订单不存在：{order_id}"
