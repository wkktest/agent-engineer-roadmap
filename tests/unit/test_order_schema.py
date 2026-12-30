"""订单查询请求与响应模型单元测试。

测试范围：
1. 订单查询请求正常创建。
2. 必填字段缺失校验。
3. 订单编号和用户编号非法输入校验。
4. 订单查询响应正常创建。
5. Decimal 金额允许为零。
6. Decimal 金额不允许小于零。
"""

from decimal import Decimal

import pytest
from pydantic import ValidationError

from agent_engineer.schemas.order import (
    OrderQueryRequest,
    OrderQueryResponse,
)


def test_order_query_request_success() -> None:
    """测试订单查询请求模型创建成功。"""
    # 准备：提供完整的订单编号和用户编号。
    request = OrderQueryRequest(
        order_id="10001",
        user_id="U001",
    )

    # 断言：请求模型正确保存输入数据。
    assert request.order_id == "10001"
    assert request.user_id == "U001"


def test_order_query_request_missing_order_id() -> None:
    """测试缺少必填字段 order_id。"""
    # 执行：使用原始字典模拟缺少订单编号的输入。
    with pytest.raises(ValidationError) as exc_info:
        OrderQueryRequest.model_validate(
            {
                "user_id": "U001",
            }
        )

    # 断言：错误位置为 order_id。
    assert exc_info.value.errors()[0]["loc"] == ("order_id",)


def test_order_query_request_missing_user_id() -> None:
    """测试缺少必填字段 user_id。"""
    # 执行：使用原始字典模拟缺少用户编号的输入。
    with pytest.raises(ValidationError) as exc_info:
        OrderQueryRequest.model_validate(
            {
                "order_id": "10001",
            }
        )

    # 断言：错误位置为 user_id。
    assert exc_info.value.errors()[0]["loc"] == ("user_id",)


@pytest.mark.parametrize(
    "order_id",
    [
        "",
    ],
    ids=[
        "empty",
    ],
)
def test_order_query_request_invalid_order_id(
    order_id: str,
) -> None:
    """测试非法订单编号。"""
    # 执行：传入不符合字段约束的订单编号。
    with pytest.raises(ValidationError):
        OrderQueryRequest(
            order_id=order_id,
            user_id="U001",
        )


def test_order_query_request_invalid_user_id() -> None:
    """测试非法用户编号。"""
    # 执行：传入空字符串用户编号。
    with pytest.raises(ValidationError):
        OrderQueryRequest(
            order_id="10001",
            user_id="",
        )


def test_order_query_response_success() -> None:
    """测试订单查询响应模型创建成功。"""
    # 准备：构造有效的订单响应数据。
    response = OrderQueryResponse(
        order_id="10001",
        status="shipped",
        amount=Decimal("299.90"),
    )

    # 断言：订单基本信息正确。
    assert response.order_id == "10001"
    assert response.status == "shipped"

    # 断言：金额字段为 Decimal 类型，且数值正确。
    assert isinstance(response.amount, Decimal)
    assert response.amount == Decimal("299.90")


def test_order_query_response_zero_amount() -> None:
    """测试订单金额允许等于零。"""
    # 准备：构造金额为零的订单响应。
    response = OrderQueryResponse(
        order_id="10001",
        status="created",
        amount=Decimal("0"),
    )

    # 断言：零金额可以通过校验。
    assert response.amount == Decimal("0")


def test_order_query_response_negative_amount() -> None:
    """测试订单金额不能小于零。"""
    # 执行：传入负数金额，预期触发 ValidationError。
    with pytest.raises(ValidationError) as exc_info:
        OrderQueryResponse(
            order_id="10001",
            status="created",
            amount=Decimal("-1"),
        )

    # 断言：错误位置为 amount。
    assert exc_info.value.errors()[0]["loc"] == ("amount",)
