from fastapi import APIRouter, HTTPException
from .schemas import ModelUpdate, SettingsResponse, ChatRequest, ChatResponse, ComputeBalanceResponse
from .services import BaseConfigService

router = APIRouter(prefix="/api/v1/base", tags=["base-config"])


@router.get("/settings", response_model=SettingsResponse)
def get_settings():
    """获取设置"""
    settings = BaseConfigService.get_settings()
    return SettingsResponse(current_model=settings["current_model"])


@router.post("/settings/model")
def update_model(model_update: ModelUpdate):
    """更新模型"""
    result = BaseConfigService.update_model(model_update.model_name)
    return result


@router.get("/balance", response_model=ComputeBalanceResponse)
def get_compute_balance():
    """获取计算余额"""
    balance = BaseConfigService.get_compute_balance()
    return ComputeBalanceResponse(balance=balance["balance"])


@router.post("/chat", response_model=ChatResponse)
def chat(chat_request: ChatRequest):
    """聊天功能"""
    response = BaseConfigService.chat(chat_request.message)
    return ChatResponse(response=response)
