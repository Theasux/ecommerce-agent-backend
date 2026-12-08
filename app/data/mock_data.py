
# 模拟订单数据库
mock_orders = {
    "123456": {
        "order_id": "123456",
        "product_name": "蓝牙耳机 Pro",
        "price": 199,
        "status": "已发货",
        "tracking_number": "SF123456789"
    },
    "123457": {
        "order_id": "123457",
        "product_name": "机械键盘 K87",
        "price": 299,
        "status": "待发货",
        "tracking_number": None
    }
}


# 模拟物流数据库
mock_logistics = {
    "123456": {
        "order_id": "123456",
        "tracking_number": "SF123456789",
        "carrier": "顺丰速运",
        "logistics_status": "运输中",
        "current_location": "北京市转运中心"
    }
}
