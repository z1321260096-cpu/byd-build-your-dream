from .models import Settings


class MCP:
    """MCP 接口实现"""
    
    @staticmethod
    def getSettings():
        """获取设置"""
        current_model = Settings.get_current_model()
        return {
            "current_model": current_model
        }
    
    @staticmethod
    def updateModel(model_name):
        """更新模型"""
        Settings.update_model(model_name)
        return {
            "status": "success",
            "message": f"模型已更新为 {model_name}"
        }
    
    @staticmethod
    def getComputeBalance():
        """获取计算余额（预留）"""
        # 预留接口，返回默认值
        return {
            "balance": 0.0
        }
