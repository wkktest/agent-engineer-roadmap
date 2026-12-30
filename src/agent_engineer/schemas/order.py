"""订单领域的数据模型、枚举及输入校验。"""

from decimal import Decimal
from enum import Enum
from typing import Self

from pydantic import BaseModel, Field, field_validator, model_validator


class OrderQueryRequest(BaseModel):
    """单个订单查询请求模型。"""

    order_id: str = Field(
        min_length=1,
        description="订单编号",
    )
    user_id: str = Field(
        min_length=1,
        description="用户编号",
    )

    @field_validator("user_id", mode="after")
    @classmethod
    def validate_user_id(cls, value: str) -> str:
        """清理用户编号首尾空格，并拒绝空字符串。
        先去除首尾空格，再检查处理后的字符串是否为空。
        返回清理后的用户编号，供模型后续使用。
        """
        value = value.strip()
        if not value:
            raise ValueError("用户编号不能为空或纯空格")

        return value


class OrderQueryResponse(BaseModel):
    """单个订单查询响应模型。"""

    order_id: str = Field(
        description="订单编号",
    )
    status: str = Field(
        description="订单状态",
    )
    amount: Decimal = Field(
        ge=0,
        description="订单金额",
    )


# 保留 str + Enum 的既有运行时行为，不采用 StrEnum 的字符串表现语义。
class OrderStatus(str, Enum):  # noqa: UP042
    """订单状态枚举。

    继承 str 和 Enum，使枚举值兼具字符串特征，
    并限制订单状态只能使用规定的值。
    """

    PENDING = "pending"
    PAID = "paid"
    SHIPPED = "shipped"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class OrderFilter(BaseModel):
    """订单列表查询的嵌套筛选模型。"""

    status: OrderStatus | None = Field(
        default=None,
        description="订单状态筛选条件",
    )
    min_amount: Decimal = Field(
        ge=0,
        description="最低订单金额，必填且不能小于零",
    )
    max_amount: Decimal = Field(
        ge=0,
        description="最高订单金额，必填且不能小于零",
    )

    @model_validator(mode="after")
    def validate_amount_range(self) -> Self:
        """验证最低金额不能大于最高金额。

        after 模式在所有字段完成基础校验后执行，
        适合检查多个字段之间的关联业务规则。
        """
        if self.min_amount > self.max_amount:
            raise ValueError("最低金额不能大于最高金额")

        return self


class OrderListQueryRequest(BaseModel):
    """订单列表查询请求模型。"""

    user_id: str = Field(
        min_length=1,
        description="用户编号，必填且不能只包含空格",
    )
    filters: OrderFilter | None = Field(
        default=None,
        description="订单筛选条件，可选",
    )
    page: int = Field(
        default=1,
        ge=1,
        description="当前页码，从 1 开始",
    )
    page_size: int = Field(
        default=20,
        ge=1,
        le=100,
        description="每页查询数量，范围为 1 到 100",
    )

    @field_validator("user_id", mode="after")
    @classmethod
    def validate_user_id(cls, value: str) -> str:
        """清理用户编号首尾空格，并拒绝空字符串。

        先去除首尾空格，再检查处理后的字符串是否为空。
        返回清理后的用户编号，供模型后续使用。
        """
        value = value.strip()

        if not value:
            raise ValueError("用户编号不能为空或纯空格")

        return value
