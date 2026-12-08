
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.core.security import verify_api_key
from app.data.mock_data import mock_orders

router = APIRouter(
    prefix="/refunds",
    tags=["退款管理"]
)


# 定义退款申请的数据结构
class RefundRequest(BaseModel):
    order_id: str
    reason: str


# 退款申请接口
@router.post(
    "",
    dependencies=[Depends(verify_api_key)]
)
def create_refund(request: RefundRequest):

    # 检查订单是否存在
    order = mock_orders.get(request.order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="订单不存在，无法申请退款"
        )

    # 返回模拟退款申请结果
    return {
        "order_id": request.order_id,
        "product_name": order["product_name"],
        "refund_reason": request.reason,
        "status": "退款申请已提交",
        "message": "这是模拟退款申请，尚未连接真实退款系统"
    }
