# 电商智能客服系统（E-commerce Agent）

基于 Dify Chatflow、DeepSeek 和 FastAPI 构建的电商智能客服项目，实现商品咨询、订单查询、物流查询和退款申请等功能。

## 一、项目介绍

本项目采用 Dify + FastAPI 的架构：

- Dify：负责用户对话、意图识别、知识库检索、工作流编排和多轮对话。
- FastAPI：提供订单查询、物流查询和模拟退款等业务 API。
- DeepSeek：提供大语言模型能力。

## 二、核心功能

| 功能 | 实现方式 |
|---|---|
| 商品咨询 | Dify 知识库检索 + LLM |
| 意图识别 | Dify 意图分类 |
| 订单查询 | FastAPI |
| 物流查询 | FastAPI |
| 退款申请 | 信息提取、订单核验、用户确认、模拟退款接口 |
| 身份验证 | API Key 请求鉴权 |
| 异常处理 | HTTP 状态码及业务异常分支 |

## 三、技术栈

- Python
- FastAPI
- Pydantic
- Dify Chatflow
- DeepSeek
- RESTful API
- API Key Authentication

## 四、项目结构

```text
ecommerce-agent-backend/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   ├── data/
│   │   └── mock_data.py
│   ├── routers/
│   │   ├── orders.py
│   │   ├── logistics.py
│   │   └── refunds.py
│   └── schemas/
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## 五、项目架构

本项目采用 Dify + FastAPI 的前后端协作架构：

- **Dify Chatflow**：负责用户交互、意图识别、工作流编排和大模型回复。
- **知识库 RAG**：负责商品资料检索，结合 DeepSeek 生成商品咨询回复。
- **FastAPI**：提供订单查询、物流查询和退款申请等业务接口。
- **API Key 鉴权**：保护后端业务接口，避免未经授权的请求。

### 系统工作流程

```mermaid
flowchart TD
    A[用户输入问题] --> B[Dify Chatflow]
    B --> C[意图识别]
    
    C -->|商品咨询| D[知识库检索 RAG]
    D --> E[DeepSeek 生成回复]
    
    C -->|订单查询| F[调用 FastAPI]
    C -->|物流查询| G[调用 FastAPI]
    C -->|退款申请| H[退款信息提取与订单核验]
    
    F --> I[订单接口 GET /orders]
    G --> J[物流接口 GET /logistics]
    
    H --> K[用户确认退款]
    K --> L[退款条件校验]
    L --> M[退款接口 POST /refunds]
    
    I --> N[Dify 整理结果并回复]
    J --> N
    M --> N
    E --> N
    N --> O[返回用户]
```

### 核心业务流程

1. 商品咨询：通过知识库检索商品资料，并由 DeepSeek 生成回答。
2. 订单查询：识别订单号，调用 FastAPI 查询订单信息。
3. 物流查询：调用物流接口获取物流状态。
4. 退款申请：提取订单号和退款原因，核验订单，等待用户明确确认后提交模拟退款申请。

## 六、本地运行

### 1. 克隆项目

```bash
git clone https://github.com/Theasux/ecommerce-agent-backend.git
cd ecommerce-agent-backend
```

### 2. 创建虚拟环境

```bash
python -m venv .venv
```

Windows PowerShell 激活环境：

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

复制 `.env.example` 并创建 `.env` 文件。

在 `.env` 中填写自己的 API Key：

```env
API_KEY=your_own_random_api_key
```

注意：不要将 `.env` 上传到 GitHub。

### 5. 启动服务

```bash
uvicorn main:app --reload
```

访问接口文档：

http://127.0.0.1:8000/docs

## 七、API 接口

| 请求方式 | 接口路径 | 功能 |
|---|---|---|
| GET | `/` | 首页 |
| GET | `/orders/{order_id}` | 查询订单 |
| GET | `/logistics/{order_id}` | 查询物流 |
| POST | `/refunds` | 提交模拟退款申请 |

业务接口需要通过 `x-api-key` 请求头进行身份验证。

退款请求示例：

```json
{
  "order_id": "123456",
  "reason": "买错了"
}
```

## 八、安全设计

- 使用环境变量保存 API Key。
- 通过 FastAPI Depends 实现统一身份验证。
- 使用 `.gitignore` 排除 `.env` 和虚拟环境目录。
- 退款申请前进行订单存在性校验。

## 九、项目说明

当前项目使用模拟订单、物流数据和模拟退款接口，不连接真实电商订单系统或支付系统。

## 十、后续优化方向

- 接入真实订单及物流数据源。
- 增加数据库持久化。
- 增加自动化测试。
- 完善日志记录与异常监控。
- 优化 Agent 的意图识别和工具调用能力。