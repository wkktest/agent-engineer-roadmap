import pytest

from agent_engineer.core.exceptions import OrderNotFoundError
from agent_engineer.schemas.order import OrderQueryRequest
from agent_engineer.services.order_service import OrderService


@pytest.fixture
def order_service() -> OrderService:
    """创建订单服务测试实例。"""
    return OrderService()


def test_get_order_success(order_service: OrderService) -> None:
    """测试正常查询订单。"""
    request = OrderQueryRequest(
        order_id="10001",
        user_id="U001",
    )
    result = order_service.get_order(request)
    assert result.order_id == "10001"
    assert result.status == "shipped"
    assert result.amount == 299.9


# def test_get_order_not_found(order_service: OrderService) -> None:
#     """测试订单不存在。"""
#     request = OrderQueryRequest(
#         order_id="10002",
#         user_id="U001",
#     )
#     with pytest.raises(OrderNotFoundError) as exc_info:
#         order_service.get_order(request)
#     assert exc_info.value.order_id == "10002"


# def test_get_order_user_mismatch(order_service: OrderService) -> None:
#     """测试用户不匹配。"""
#     request = OrderQueryRequest(
#         order_id="10001",
#         user_id="U002",
#     )
#     with pytest.raises(OrderNotFoundError):
#         order_service.get_order(request)


@pytest.mark.parametrize(
    ("order_id", "user_id"),
    [
        ("10002", "U001"),
        ("10001", "U002"),
        ("99999", "U003"),
    ],
)
def test_get_order_invalid(
    order_service: OrderService,
    order_id: str,
    user_id: str,
) -> None:
    request = OrderQueryRequest(
        order_id=order_id,
        user_id=user_id,
    )

    with pytest.raises(OrderNotFoundError):
        order_service.get_order(request)
