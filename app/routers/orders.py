
from fastapi import APIRouter, HTTPException, Depends
from app.core.security import verify_api_key
from app.data.mock_data import mock_orders

# 创建订单路由
router = APIRouter(
    prefix="/orders",
    tags=["订单管理"]
)


# 根据订单号查询订单
@router.get(
    "/{order_id}",
    dependencies=[Depends(verify_api_key)]
)
def get_order(order_id: str):
    order = mock_orders.get(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="订单不存在"
        )

    return order

