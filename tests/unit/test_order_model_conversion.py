## uv run pytest tests/unit/test_order_model_conversion.py -v
"""Pydantic 模型验证与输入转换测试。

测试范围：
1. Python 字典转换为 Pydantic 模型。
2. 嵌套字典自动转换为 OrderFilter。
3. 字符串金额转换为 Decimal。
4. JSON 字符串转换为 Pydantic 模型。
5. 非法 Enum 值校验。
6. 非法分页参数校验。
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
    """检查 Pydantic 异常路径，并输出完整诊断信息。

    Args:
        exc_info: pytest 捕获的 ValidationError。
        expected_loc: 预期错误字段路径。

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
# 1. model_validate：Python 字典转换
# ============================================================


def test_model_validate_python_dict_success() -> None:
    """测试合法 Python 字典转换为 OrderListQueryRequest。"""

    data = {
        "user_id": " U001 ",
        "filters": {
            "status": "shipped",
            "min_amount": "100.00",
            "max_amount": "500.00",
        },
        "page": 1,
        "page_size": 20,
    }

    request = OrderListQueryRequest.model_validate(data)

    # 验证字段值及 Validator 的空格清理行为。
    assert request.user_id == "U001"

    # 验证分页参数。
    assert request.page == 1
    assert request.page_size == 20


# ============================================================
# 2. model_validate：嵌套模型转换
# ============================================================


def test_model_validate_nested_filter_conversion() -> None:
    """测试嵌套字典自动转换为 OrderFilter 实例。"""

    data = {
        "user_id": "U001",
        "filters": {
            "status": "shipped",
            "min_amount": "100.00",
            "max_amount": "500.00",
        },
    }

    request = OrderListQueryRequest.model_validate(data)

    assert request.filters is not None

    # 验证嵌套字典已经转换为 Pydantic 模型。
    assert isinstance(request.filters, OrderFilter)


# ============================================================
# 3. model_validate：Decimal 类型转换
# ============================================================


def test_model_validate_decimal_conversion() -> None:
    """测试字符串金额转换为 Decimal，并检查转换后的数值。"""

    data = {
        "user_id": "U001",
        "filters": {
            "status": "shipped",
            "min_amount": "100.00",
            "max_amount": "500.00",
        },
    }

    request = OrderListQueryRequest.model_validate(data)

    assert request.filters is not None

    # 验证金额字段的实际类型。
    assert isinstance(request.filters.min_amount, Decimal)
    assert isinstance(request.filters.max_amount, Decimal)

    # 验证金额转换结果。
    assert request.filters.min_amount == Decimal("100.00")
    assert request.filters.max_amount == Decimal("500.00")


# ============================================================
# 4. model_validate_json：合法 JSON 转换
# ============================================================


def test_model_validate_json_success() -> None:
    """测试合法 JSON 字符串转换为 OrderListQueryRequest。"""

    json_data = """
    {
        "user_id": " U001 ",
        "filters": {
            "status": "shipped",
            "min_amount": "100.00",
            "max_amount": "500.00"
        },
        "page": 1,
        "page_size": 20
    }
    """

    request = OrderListQueryRequest.model_validate_json(json_data)

    # 验证 user_id 的空格清理。
    assert request.user_id == "U001"

    # 验证嵌套模型创建。
    assert request.filters is not None
    assert isinstance(request.filters, OrderFilter)

    # 验证 Enum 转换。
    assert request.filters.status is OrderStatus.SHIPPED

    # 验证 Decimal 转换。
    assert request.filters.min_amount == Decimal("100.00")
    assert request.filters.max_amount == Decimal("500.00")


# ============================================================
# 5. model_validate：非法 Enum 校验
# ============================================================


def test_model_validate_invalid_enum() -> None:
    """测试 model_validate 拒绝非法订单状态。"""

    data = {
        "user_id": "U001",
        "filters": {
            "status": "test",
            "min_amount": "100.00",
            "max_amount": "500.00",
        },
        "page": 1,
        "page_size": 20,
    }

    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate(data)

    # 非法枚举值应定位到 filters.status。
    assert_validation_error_location(
        exc_info,
        ("filters", "status"),
    )


# ============================================================
# 6. model_validate_json：非法分页参数校验
# ============================================================


def test_model_validate_json_invalid_page() -> None:
    """测试 model_validate_json 拒绝非法分页参数。"""

    json_data = """
    {
        "user_id": "U001",
        "filters": {
            "status": "shipped",
            "min_amount": "100.00",
            "max_amount": "500.00"
        },
        "page": -11,
        "page_size": 20
    }
    """

    with pytest.raises(ValidationError) as exc_info:
        OrderListQueryRequest.model_validate_json(json_data)

    # page 小于 1，应定位到 page 字段。
    assert_validation_error_location(
        exc_info,
        ("page",),
    )
