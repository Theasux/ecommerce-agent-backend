
from fastapi import APIRouter, HTTPException, Depends
from app.core.security import verify_api_key
from app.data.mock_data import mock_logistics

router = APIRouter(
    prefix="/logistics",
    tags=["物流管理"]
)


# 根据订单号查询物流
@router.get(
    "/{order_id}",
    dependencies=[Depends(verify_api_key)]
)
def get_logistics(order_id: str):
    logistics = mock_logistics.get(order_id)

    if logistics is None:
        raise HTTPException(
            status_code=404,
            detail="未找到该订单的物流信息"
        )

    return logistics
