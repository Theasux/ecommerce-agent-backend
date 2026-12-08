import os
from pathlib import Path
from dotenv import load_dotenv

# 获取项目根目录
BASE_DIR = Path(__file__).resolve().parents[2]

# 加载项目根目录下的 .env 文件
load_dotenv(BASE_DIR / ".env")

# 读取 API Key
API_KEY = os.getenv("API_KEY")