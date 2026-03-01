from .mcp import MCP


class BaseConfigService:
    """base-config 模块业务逻辑"""
    
    @staticmethod
    def get_settings():
        """获取设置"""
        return MCP.getSettings()
    
    @staticmethod
    def update_model(model_name):
        """更新模型"""
        return MCP.updateModel(model_name)
    
    @staticmethod
    def get_compute_balance():
        """获取计算余额"""
        return MCP.getComputeBalance()
    
    @staticmethod
    def chat(message):
        """聊天功能（转发到 NewAPI）"""
        # 这里简化处理，实际应该调用 NewAPI
        current_model = MCP.getSettings()['current_model']
        return f"[{current_model}] 收到消息: {message}"
