from decimal import Decimal
from typing import TypedDict

from agent_engineer.core.exceptions import OrderNotFoundError
from agent_engineer.schemas.order import (
    OrderQueryRequest,
    OrderQueryResponse,
)


class OrderRecord(TypedDict):
    """订单数据结构"""

    user_id: str
    status: str
    amount: Decimal


ORDERS: dict[str, OrderRecord] = {
    "10001": {
        "user_id": "U001",
        "status": "shipped",
        "amount": Decimal("299.90"),
    },
}


class OrderService:
    def get_order(
        self,
        request: OrderQueryRequest,
    ) -> OrderQueryResponse:
        order = ORDERS.get(request.order_id)
        if order is None or order["user_id"] != request.user_id:
            raise OrderNotFoundError(request.order_id)
        return OrderQueryResponse(
            order_id=request.order_id,
            status=order["status"],
            amount=order["amount"],
        )
