from fastapi import Header, HTTPException
from app.core.config import API_KEY


def verify_api_key(x_api_key: str = Header(default=None)):
    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="服务器未配置 API Key"
        )

    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="API Key 无效或缺失"
        )

    return True