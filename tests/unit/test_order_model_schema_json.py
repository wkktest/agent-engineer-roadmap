# uv run pytest tests/unit/test_order_model_schema_json.py -v

import json

from agent_engineer.schemas.order import OrderListQueryRequest


def test_model_json_schema_returns_dict() -> None:
    """测试 model_json_schema() 可以正常生成 JSON Schema。

    验证内容：
    1. 返回结果为 Python 字典。
    2. Schema 包含模型名称。
    3. Schema 类型为 object。
    4. Schema 包含 properties 字段定义。
    5. Schema 包含 required 必填字段定义。
    """
    # 执行：根据订单列表查询模型生成 JSON Schema。
    schema = OrderListQueryRequest.model_json_schema()

    # 断言：生成结果为 Python 字典。
    assert isinstance(schema, dict)

    # 断言：模型名称正确。
    assert schema["title"] == "OrderListQueryRequest"

    # 断言：顶层模型类型为 object。
    assert schema["type"] == "object"

    # 断言：Schema 中包含字段定义。
    assert "properties" in schema

    # 断言：user_id 是唯一必填字段。
    assert schema["required"] == ["user_id"]

    # 输出：格式化 JSON Schema，方便开发期间观察。
    print(
        json.dumps(
            schema,
            ensure_ascii=False,
            indent=2,
        )
    )


def test_model_json_schema_user_id_constraints() -> None:
    """测试 user_id 字段的 JSON Schema 约束。

    验证内容：
    1. user_id 的类型为 string。
    2. user_id 的最小长度为 1。
    3. user_id 包含正确的字段描述。
    """
    # 执行：生成订单列表查询模型的 JSON Schema。
    schema = OrderListQueryRequest.model_json_schema()

    # 获取所有字段的 Schema 定义。
    properties = schema["properties"]

    # 获取 user_id 字段的 Schema 定义。
    user_id_schema = properties["user_id"]

    # 断言：字段类型为 string。
    assert user_id_schema["type"] == "string"

    # 断言：字段最小长度为 1。
    assert user_id_schema["minLength"] == 1

    # 断言：字段描述正确。
    assert user_id_schema["description"] == "用户编号，必填且不能只包含空格"


def test_model_json_schema_pagination_defaults() -> None:
    """测试分页字段的 JSON Schema 默认值和类型。

    验证内容：
    1. page 默认值为 1。
    2. page_size 默认值为 20。
    3. page 和 page_size 的类型均为 integer。
    """
    # 执行：生成订单列表查询模型的 JSON Schema。
    schema = OrderListQueryRequest.model_json_schema()

    # 获取所有字段的 Schema 定义。
    properties = schema["properties"]

    # 断言：page 默认值为 1。
    assert properties["page"]["default"] == 1

    # 断言：page_size 默认值为 20。
    assert properties["page_size"]["default"] == 20

    # 断言：page 类型为 integer。
    assert properties["page"]["type"] == "integer"

    # 断言：page_size 类型为 integer。
    assert properties["page_size"]["type"] == "integer"


def test_model_json_schema_pagination_boundaries() -> None:
    """测试分页字段的 JSON Schema 数值边界。

    验证内容：
    1. page 最小值为 1。
    2. page_size 最小值为 1。
    3. page_size 最大值为 100。
    """
    ...
    # 执行：生成订单列表查询模型的 JSON Schema。
    schema = OrderListQueryRequest.model_json_schema()

    # 获取所有字段的 Schema 定义。
    properties = schema["properties"]

    # 断言：page 最小值 1。
    assert properties["page"]["minimum"] == 1

    # 断言：page_size 最小值 最大值。
    assert properties["page_size"]["minimum"] == 1
    assert properties["page_size"]["maximum"] == 100

    # 断言：page 类型为 integer。
    assert properties["page"]["type"] == "integer"

    # 断言：page_size 类型为 integer。
    assert properties["page_size"]["type"] == "integer"


def test_model_json_schema_nested_model_refs() -> None:
    """测试嵌套模型的 $defs 和 $ref 引用关系。

    验证内容：
    1. 顶层 filters 引用 OrderFilter。
    2. $defs 中定义了 OrderFilter。
    3. OrderFilter 的 status 引用 OrderStatus。
    4. $defs 中定义了 OrderStatus。
    """
    # 执行：生成订单列表查询模型的 JSON Schema。
    schema = OrderListQueryRequest.model_json_schema()

    # 获取顶层 filters 字段的 Schema 定义。
    filters_schema = schema["properties"]["filters"]

    # 断言一：filters 通过 $ref 引用 OrderFilter。
    assert {"$ref": "#/$defs/OrderFilter"} in filters_schema["anyOf"]

    # 获取 Schema 中集中定义的嵌套模型和枚举。
    definitions = schema["$defs"]

    # 断言二：$defs 中存在 OrderFilter 定义。
    assert "OrderFilter" in definitions

    # 获取 OrderFilter 的 Schema 定义。
    order_filter_schema = definitions["OrderFilter"]

    # 获取 OrderFilter 中 status 字段的 Schema 定义。
    status_schema = order_filter_schema["properties"]["status"]

    # 断言三：status 通过 $ref 引用 OrderStatus。
    assert {"$ref": "#/$defs/OrderStatus"} in status_schema["anyOf"]

    # 断言四：$defs 中存在 OrderStatus 定义。
    assert "OrderStatus" in definitions


def test_model_json_schema_enum_values() -> None:
    """测试 OrderStatus 枚举的 JSON Schema 定义。

    验证内容：
    1. OrderStatus 的类型为 string。
    2. OrderStatus 包含五个合法枚举值。
    3. 枚举值及顺序与业务定义一致。
    """
    # 执行：生成订单列表查询模型的 JSON Schema。
    schema = OrderListQueryRequest.model_json_schema()

    # 获取 OrderStatus 的 Schema 定义。
    order_status_schema = schema["$defs"]["OrderStatus"]

    # 断言：枚举类型为 string。
    assert order_status_schema["type"] == "string"

    # 定义预期的合法订单状态。
    expected_statuses = [
        "pending",
        "paid",
        "shipped",
        "completed",
        "cancelled",
    ]

    # 断言：Schema 中的枚举值与预期完全一致。
    assert order_status_schema["enum"] == expected_statuses

    # 断言：枚举值数量为 5。
    assert len(order_status_schema["enum"]) == 5


def test_model_json_schema_decimal_constraints() -> None:
    """测试 Decimal 金额字段的 JSON Schema 约束。

    验证内容：
    1. min_amount 支持 number 和 string 类型。
    2. min_amount 的 number 分支最小值为 0。
    3. max_amount 具有相同约束。
    """
    # 执行：生成 JSON Schema。
    schema = OrderListQueryRequest.model_json_schema()

    # 获取 OrderFilter 的字段定义。
    properties = schema["$defs"]["OrderFilter"]["properties"]

    # 获取两个金额字段的 Schema 定义。
    min_amount_schema = properties["min_amount"]
    max_amount_schema = properties["max_amount"]

    # 获取 min_amount 的 anyOf 分支。
    min_amount_variants = min_amount_schema["anyOf"]

    # 查找 number 分支。
    min_amount_number = next(item for item in min_amount_variants if item["type"] == "number")

    # 查找 string 分支。
    min_amount_string = next(item for item in min_amount_variants if item["type"] == "string")

    # 断言：min_amount 支持 number 和 string。
    assert min_amount_number["type"] == "number"
    assert min_amount_number["minimum"] == 0
    assert min_amount_string["type"] == "string"

    # 获取 max_amount 的 anyOf 分支。
    max_amount_variants = max_amount_schema["anyOf"]

    # 查找 number 分支。
    max_amount_number = next(item for item in max_amount_variants if item["type"] == "number")

    # 查找 string 分支。
    max_amount_string = next(item for item in max_amount_variants if item["type"] == "string")

    # 断言：max_amount 支持 number 和 string。
    assert max_amount_number["type"] == "number"
    assert max_amount_number["minimum"] == 0
    assert max_amount_string["type"] == "string"
