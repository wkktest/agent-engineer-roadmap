"""订单列表查询模型单元测试。

测试范围：
1. user_id 必填、空值、空格清理。
2. filters 可选性和默认值。
3. 分页字段约束。
4. 嵌套模型转换。
5. Enum 合法值及非法值。
6. Decimal 金额字段约束。
7. model_validator 金额区间关联校验。
"""

import json
from decimal import Decimal

import pytest
from pydantic import ValidationError

from agent_engineer.schemas.order import (
    OrderFilter,
    OrderListQueryRequest,
    OrderStatus,
)

# ============================================================
# 公共测试辅助方法
# ============================================================


def assert_validation_error_location(
    exc_info: pytest.ExceptionInfo[ValidationError],
    expected_loc: tuple[str, ...],
) -> None:
    """检查 Pydantic 异常位置，并输出详细诊断信息。

    Args:
        exc_info: pytest 捕获的 ValidationError。
        expected_loc: 预期的错误字段路径。

    Raises:
        AssertionError: 实际错误路径与预期不一致。
    """
    errors = exc_info.value.errors()
    actual_locations = [tuple(error["loc"]) for error in errors]

    assert expected_loc in actual_locations, (
        "\n========== Pydantic 错误位置不符合预期 =========="
        f"\n预期错误位置：{expected_loc}"
        f"\n实际错误位置：{actual_locations}"
        f"\n完整错误详情：\n"
        f"{json.dumps(errors, ensure_ascii=False, indent=2, default=str)}"
    )


# ============================================================
# 1. user_id 基础字段测试
# ============================================================


@pytest.mark.parametrize(
    "user_id",
    [
        "U001",
        " U001",
        "U001 ",
        " U001 ",
    ],
    ids=[
        "normal",
        "leading_space",
        "trailing_space",
        "both_spaces",
    ],
)
def test_only_user_id_success(user_id: str) -> None:
    """测试正常用户编号，以及首尾空格清理。"""
    request = OrderListQueryRequest(
        user_id=user_id,
    )

    assert request.user_id == user_id.strip()


def test_missing_user_id() -> None:
    """测试缺少必填字段 user_id。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate({})

    assert_validation_error_location(
        exc_info,
        ("user_id",),
    )


@pytest.mark.parametrize(
    "user_id",
    [
        "   ",
        "",
    ],
    ids=[
        "whitespace",
        "empty",
    ],
)
def test_missing_user_id_error(user_id: str) -> None:
    """测试 user_id 为空字符串或纯空格。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": user_id,
            }
        )

    assert_validation_error_location(
        exc_info,
        ("user_id",),
    )


# ============================================================
# 2. filters 可选字段测试
# ============================================================


def test_filters_default_none() -> None:
    """测试不提供 filters 时，默认值为 None。"""
    request = OrderListQueryRequest(
        user_id="U001",
    )

    assert request.filters is None


def test_filters_explicit_none() -> None:
    """测试显式传入 filters=None。"""
    request = OrderListQueryRequest(
        user_id="U001",
        filters=None,
    )

    assert request.filters is None


# ============================================================
# 3. 分页字段测试
# ============================================================


def test_page_default_value() -> None:
    """测试 page 默认值为 1。"""
    request = OrderListQueryRequest(
        user_id="U001",
    )

    assert request.page == 1


def test_page_size_default_value() -> None:
    """测试 page_size 默认值为 20。"""
    request = OrderListQueryRequest(
        user_id="U001",
    )

    assert request.page_size == 20


def test_page_zero_invalid() -> None:
    """测试 page=0 不合法。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest(
            user_id="U001",
            page=0,
        )

    assert_validation_error_location(
        exc_info,
        ("page",),
    )


def test_page_size_zero_invalid() -> None:
    """测试 page_size=0 不合法。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest(
            user_id="U001",
            page_size=0,
        )

    assert_validation_error_location(
        exc_info,
        ("page_size",),
    )


def test_page_size_exceeds_max_invalid() -> None:
    """测试 page_size 超过最大值 100。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest(
            user_id="U001",
            page_size=101,
        )

    assert_validation_error_location(
        exc_info,
        ("page_size",),
    )


def test_page_size_none_invalid() -> None:
    """测试 page_size 不允许传入 None。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "page_size": None,
            }
        )

    assert_validation_error_location(
        exc_info,
        ("page_size",),
    )


# ============================================================
# 4. 嵌套模型测试
# ============================================================


def test_nested_filter_dict_converted_to_model() -> None:
    """测试嵌套字典自动转换为 OrderFilter 实例。"""
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "status": "pending",
                "min_amount": "2.00",
                "max_amount": "5.00",
            },
        }
    )

    assert request.filters is not None
    assert isinstance(request.filters, OrderFilter)

    assert request.filters.status is OrderStatus.PENDING

    assert isinstance(request.filters.min_amount, Decimal)
    assert isinstance(request.filters.max_amount, Decimal)

    assert request.filters.min_amount == Decimal("2.00")
    assert request.filters.max_amount == Decimal("5.00")


def test_filters_status_default_none() -> None:
    """测试嵌套模型不提供 status 时，默认值为 None。"""
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "min_amount": "2.00",
                "max_amount": "5.00",
            },
        }
    )

    assert request.filters is not None
    assert request.filters.status is None


def test_filters_status_none() -> None:
    """测试显式传入 status=None。"""
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "status": None,
                "min_amount": "2.00",
                "max_amount": "5.00",
            },
        }
    )

    assert request.filters is not None
    assert request.filters.status is None


# ============================================================
# 5. Enum 合法值和非法值测试
# ============================================================


@pytest.mark.parametrize(
    "status_value",
    [
        OrderStatus.PAID,
        OrderStatus.CANCELLED,
        OrderStatus.COMPLETED,
        OrderStatus.PENDING,
        OrderStatus.SHIPPED,
    ],
    ids=[
        "paid",
        "cancelled",
        "completed",
        "pending",
        "shipped",
    ],
)
def test_filters_status_valid(
    status_value: OrderStatus,
) -> None:
    """测试五种合法订单状态。"""
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "status": status_value.value,
                "min_amount": "2.00",
                "max_amount": "5.00",
            },
        }
    )

    assert request.filters is not None

    # 使用 is 确认字段最终保存的是对应的 Enum 成员。
    assert request.filters.status is status_value


def test_filters_status_invalid() -> None:
    """测试非法订单状态。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "filters": {
                    "status": "unknown",
                    "min_amount": "2.00",
                    "max_amount": "5.00",
                },
            }
        )

    assert_validation_error_location(
        exc_info,
        ("filters", "status"),
    )


# ============================================================
# 6. Decimal 金额字段基础约束测试
# ============================================================


def test_filters_min_amount_invalid() -> None:
    """测试 min_amount 不允许小于零。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "filters": {
                    "status": "pending",
                    "min_amount": "-1.00",
                    "max_amount": "5.00",
                },
            }
        )

    assert_validation_error_location(
        exc_info,
        ("filters", "min_amount"),
    )


def test_filters_max_amount_invalid() -> None:
    """测试 max_amount 不允许小于零。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "filters": {
                    "status": "pending",
                    "min_amount": "1.00",
                    "max_amount": "-0.01",
                },
            }
        )

    assert_validation_error_location(
        exc_info,
        ("filters", "max_amount"),
    )


def test_filters_missing_min_amount() -> None:
    """测试 min_amount 是必填字段。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "filters": {
                    "status": "pending",
                    "max_amount": "5.00",
                },
            }
        )

    assert_validation_error_location(
        exc_info,
        ("filters", "min_amount"),
    )


def test_filters_missing_max_amount() -> None:
    """测试 max_amount 是必填字段。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "filters": {
                    "status": "pending",
                    "min_amount": "1.00",
                },
            }
        )

    assert_validation_error_location(
        exc_info,
        ("filters", "max_amount"),
    )


def test_filters_min_amount_none_invalid() -> None:
    """测试 min_amount 不允许为 None。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "filters": {
                    "status": "pending",
                    "min_amount": None,
                    "max_amount": "5.00",
                },
            }
        )

    assert_validation_error_location(
        exc_info,
        ("filters", "min_amount"),
    )


def test_filters_max_amount_none_invalid() -> None:
    """测试 max_amount 不允许为 None。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "filters": {
                    "status": "pending",
                    "min_amount": "1.00",
                    "max_amount": None,
                },
            }
        )

    assert_validation_error_location(
        exc_info,
        ("filters", "max_amount"),
    )


def test_filters_amount_zero_valid() -> None:
    """测试最低金额和最高金额都允许为零。"""
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "status": "pending",
                "min_amount": "0.00",
                "max_amount": "0.00",
            },
        }
    )

    assert request.filters is not None
    assert request.filters.min_amount == Decimal("0.00")
    assert request.filters.max_amount == Decimal("0.00")


# ============================================================
# 7. model_validator 金额区间关联校验
# ============================================================


@pytest.mark.parametrize(
    ("min_amount", "max_amount"),
    [
        ("100.00", "500.00"),
        ("100.00", "100.00"),
        ("0.00", "500.00"),
        ("0.00", "0.00"),
    ],
    ids=[
        "normal_range",
        "equal_range",
        "zero_minimum",
        "zero_range",
    ],
)
def test_filters_amount_range_valid(
    min_amount: str,
    max_amount: str,
) -> None:
    """测试合法金额区间。"""
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "status": "pending",
                "min_amount": min_amount,
                "max_amount": max_amount,
            },
        }
    )

    assert request.filters is not None
    assert request.filters.min_amount == Decimal(min_amount)
    assert request.filters.max_amount == Decimal(max_amount)

    assert request.filters.min_amount <= request.filters.max_amount


def test_filters_amount_min_greater_than_max_invalid() -> None:
    """测试最低金额大于最高金额，触发模型级关联校验。"""
    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(
            {
                "user_id": "U001",
                "filters": {
                    "status": "pending",
                    "min_amount": "500.00",
                    "max_amount": "100.00",
                },
            }
        )

    # model_validator(after) 校验整个 OrderFilter，
    # 因此嵌套模型错误位置为 filters。
    assert_validation_error_location(
        exc_info,
        ("filters",),
    )

    assert any("最低金额不能大于最高金额" in error["msg"] for error in exc_info.value.errors())
