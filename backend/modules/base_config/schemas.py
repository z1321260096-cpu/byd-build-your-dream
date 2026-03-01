from pydantic import BaseModel


class ModelUpdate(BaseModel):
    """模型更新请求"""
    model_name: str


class SettingsResponse(BaseModel):
    """设置响应"""
    current_model: str
    newapi_base_url: str = "http://localhost:3000/v1"
    newapi_api_key: str = ""


class SettingsUpdate(BaseModel):
    """设置更新请求"""
    current_model: str
    newapi_base_url: str = "http://localhost:3000/v1"
    newapi_api_key: str = ""


class ChatRequest(BaseModel):
    """聊天请求"""
    message: str


class ChatResponse(BaseModel):
    """聊天响应"""
    response: str


class ComputeBalanceResponse(BaseModel):
    """计算余额响应"""
    balance: float
