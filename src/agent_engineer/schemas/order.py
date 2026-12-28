from pydantic import BaseModel, Field


class OrderQueryRequest(BaseModel):
    order_id: str = Field(
        min_length=1,
        description="订单号",
    )
    user_id: str = Field(
        min_length=1,
        description="用户编号",
    )


class OrderQueryResponse(BaseModel):
    order_id: str
    status: str
    amount: float = Field(
        ge=0,
        description="订单金额",
    )
