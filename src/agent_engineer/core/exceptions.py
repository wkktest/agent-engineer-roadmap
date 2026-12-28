class OrderNotFoundError(Exception):
    """订单不存在异常。"""

    def __init__(self, order_id: str) -> None:
        self.order_id = order_id
        super().__init__(f"订单不存在：{order_id}")
