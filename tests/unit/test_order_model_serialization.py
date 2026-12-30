#  uv run pytest tests/unit/test_order_model_serialization.py -v

import json
from decimal import Decimal

from agent_engineer.schemas.order import OrderListQueryRequest, OrderStatus


def test_model_dump_python_mode() -> None:
    """测试 model_dump 默认使用 Python mode。

    验证内容：
    1. model_dump() 默认返回 Python 字典。
    2. Enum 字段保留 Enum 类型。
    3. Decimal 字段保留 Decimal 类型。
    4. 未设置的可选字段和默认字段仍然参与导出。
    """
    # 准备：构造包含嵌套模型、Enum 和 Decimal 的请求数据。
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "status": "paid",
                "min_amount": "100.00",
                "max_amount": "500.00",
            },
        }
    )

    # 执行：使用默认 Python mode 导出模型数据。
    result = request.model_dump()

    # 断言：结果为字典。
    assert isinstance(result, dict)

    # 断言：Enum 字段保留为 OrderStatus 类型。
    assert isinstance(result["filters"]["status"], OrderStatus)
    assert result["filters"]["status"] == OrderStatus.PAID

    # 断言：Decimal 字段保留为 Decimal 类型。
    assert isinstance(result["filters"]["min_amount"], Decimal)
    assert isinstance(result["filters"]["max_amount"], Decimal)

    # 断言：默认分页字段正常导出。
    assert result["page"] == 1
    assert result["page_size"] == 20


def test_model_dump_json_mode() -> None:
    """测试 model_dump(mode='json') 的 JSON 兼容转换。

    验证内容：
    1. 返回值仍然是 Python 字典。
    2. Enum 类型转换为字符串。
    3. Decimal 类型转换为字符串。
    4. 导出结果可以用于 JSON 数据处理。
    """
    # 准备：构造包含 Enum 和 Decimal 的请求数据。
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "status": "paid",
                "min_amount": "100.00",
                "max_amount": "500.00",
            },
        }
    )

    # 执行：指定 JSON mode 导出 JSON 兼容数据。
    result = request.model_dump(mode="json")

    # 断言：结果为字典，而不是 JSON 字符串。
    assert isinstance(result, dict)

    # 断言：Enum 转换为字符串。
    assert result["filters"]["status"] == "paid"
    assert isinstance(result["filters"]["status"], str)

    # 断言：Decimal 转换为字符串。
    assert result["filters"]["min_amount"] == "100.00"
    assert isinstance(result["filters"]["min_amount"], str)

    assert result["filters"]["max_amount"] == "500.00"
    assert isinstance(result["filters"]["max_amount"], str)


def test_model_dump_json_returns_json_string() -> None:
    """测试 model_dump_json() 返回 JSON 字符串。

    验证内容：
    1. 返回值为字符串。
    2. JSON 字符串可以被 json.loads() 正常解析。
    3. Enum 和 Decimal 按 JSON 兼容格式输出。
    """
    # 准备：构造订单列表查询请求。
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "status": "paid",
                "min_amount": "100.00",
                "max_amount": "500.00",
            },
        }
    )

    # 执行：将模型序列化为 JSON 字符串。
    result = request.model_dump_json()

    # 断言：model_dump_json() 返回字符串。
    assert isinstance(result, str)

    # 执行：将 JSON 字符串解析回 Python 字典。
    parsed_result = json.loads(result)

    # 断言：JSON 数据可以正常解析，且关键字段正确。
    assert parsed_result["user_id"] == "U001"
    assert parsed_result["filters"]["status"] == "paid"
    assert parsed_result["filters"]["min_amount"] == "100.00"
    assert parsed_result["filters"]["max_amount"] == "500.00"


def test_model_dump_exclude_none() -> None:
    """测试 exclude_none=True 排除值为 None 的字段。

    验证内容：
    1. 顶层 filters 为 None 时会被排除。
    2. 嵌套模型中的 status 为 None 时会被排除。
    3. 非 None 的字段正常保留。
    """
    # 准备一：构造没有传入 filters 的请求。
    request_without_filters = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
        }
    )

    # 执行一：排除值为 None 的字段。
    result_without_filters = request_without_filters.model_dump(
        exclude_none=True,
    )

    # 断言一：顶层 filters 不出现在结果中。
    assert "filters" not in result_without_filters

    # 准备二：构造包含嵌套模型、但 status 为 None 的请求。
    request_with_filters = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "min_amount": "100.00",
                "max_amount": "500.00",
            },
        }
    )

    # 执行二：排除顶层和嵌套模型中值为 None 的字段。
    result_with_filters = request_with_filters.model_dump(
        exclude_none=True,
    )

    # 断言二：filters 保留，但其中的 status 被排除。
    assert "filters" in result_with_filters
    assert "status" not in result_with_filters["filters"]

    # 断言：非 None 的金额字段正常保留。
    assert result_with_filters["filters"]["min_amount"] == Decimal("100.00")
    assert result_with_filters["filters"]["max_amount"] == Decimal("500.00")


def test_model_dump_exclude_unset() -> None:
    """测试 exclude_unset=True 排除未显式设置的字段。

    验证内容：
    1. 用户显式传入的字段会被保留。
    2. 用户没有传入的默认字段会被排除。
    3. 显式传入默认值的字段仍然会被保留。
    """
    # 准备：显式传入 user_id 和 page。
    # page 虽然使用模型默认值 1，但本次输入中明确传入了该字段。
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "page": 1,
        }
    )

    # 执行：排除未显式传入的字段。
    result = request.model_dump(
        exclude_unset=True,
    )

    # 断言：显式传入的字段正常保留。
    assert result == {
        "user_id": "U001",
        "page": 1,
    }

    # 断言：未传入的 filters 和 page_size 被排除。
    assert "filters" not in result
    assert "page_size" not in result


def test_model_dump_exclude_defaults() -> None:
    """测试 exclude_defaults=True 排除值等于默认值的字段。

    验证内容：
    1. 显式传入的默认值仍可能被排除。
    2. 与默认值不同的字段正常保留。
    3. exclude_defaults 与 exclude_unset 的判断依据不同。
    """
    # 准备：显式传入 page 和 page_size，但它们的值都等于模型默认值。
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "page": 1,
            "page_size": 20,
        }
    )

    # 执行：排除值等于模型默认值的字段。
    result = request.model_dump(
        exclude_defaults=True,
    )

    # 断言：user_id 没有默认值，因此正常保留。
    assert result == {
        "user_id": "U001",
    }

    # 断言：page 和 page_size 虽然显式传入，但因为等于默认值而被排除。
    assert "page" not in result
    assert "page_size" not in result


def test_model_dump_include_nested_field() -> None:
    """测试 include 仅导出嵌套模型中的指定字段。

    验证内容：
    1. include 可以指定嵌套模型的字段。
    2. 未指定的顶层字段不会出现在结果中。
    3. 未指定的嵌套字段不会出现在结果中。
    4. 默认 Python mode 保留 Decimal 类型。
    """
    # 准备：构造包含嵌套金额字段的请求。
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "min_amount": "100.00",
                "max_amount": "500.00",
            },
        }
    )

    # 执行：仅导出 filters 中的 min_amount 字段。
    result = request.model_dump(
        include={"filters": {"min_amount"}},
    )

    # 断言：未指定的顶层字段不会出现在结果中。
    assert "user_id" not in result

    # 断言：嵌套模型中只保留指定的 min_amount 字段。
    assert result == {
        "filters": {
            "min_amount": Decimal("100.00"),
        }
    }

    # 断言：默认 Python mode 保留 Decimal 类型。
    assert isinstance(result["filters"]["min_amount"], Decimal)


def test_model_dump_exclude_nested_field() -> None:
    """测试 exclude 排除嵌套模型中的指定字段。

    验证内容：
    1. exclude 可以指定嵌套模型的字段。
    2. 指定排除的字段不会出现在结果中。
    3. 其他顶层字段和嵌套字段正常保留。
    """
    # 准备：构造包含两个金额字段的嵌套请求。
    request = OrderListQueryRequest.model_validate(
        {
            "user_id": "U001",
            "filters": {
                "min_amount": "100.00",
                "max_amount": "500.00",
            },
        }
    )

    # 执行：排除 filters 中的 max_amount 字段。
    result = request.model_dump(
        exclude={"filters": {"max_amount"}},
    )

    # 断言：顶层字段 user_id 正常保留。
    assert result["user_id"] == "U001"

    # 断言：嵌套字段 max_amount 被排除。
    assert "max_amount" not in result["filters"]

    # 断言：其他嵌套字段 min_amount 正常保留。
    assert result["filters"]["min_amount"] == Decimal("100.00")

    # 断言：Python mode 下 Decimal 类型没有发生变化。
    assert isinstance(result["filters"]["min_amount"], Decimal)
