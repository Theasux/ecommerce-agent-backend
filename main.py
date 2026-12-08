
from fastapi import FastAPI

from app.routers import orders, logistics, refunds

# 创建 FastAPI 应用
app = FastAPI(
    title="电商智能客服后端",
    description="基于 FastAPI 的电商智能客服业务接口",
    version="1.0.0"
)


# 注册路由
app.include_router(orders.router)
app.include_router(logistics.router)
app.include_router(refunds.router)


# 首页接口
@app.get("/")
def home():
    return {
        "message": "欢迎来到电商智能客服后端！"
    }
