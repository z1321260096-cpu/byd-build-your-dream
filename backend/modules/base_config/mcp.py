from .models import Settings


class MCP:
    """MCP 接口实现"""
    
    @staticmethod
    def getSettings():
        """获取设置"""
        current_model = Settings.get_current_model()
        newapi_base_url = Settings.get_newapi_base_url()
        newapi_api_key = Settings.get_newapi_api_key()
        return {
            "current_model": current_model,
            "newapi_base_url": newapi_base_url,
            "newapi_api_key": newapi_api_key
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
    def updateSettings(settings_dict):
        """更新设置"""
        Settings.update_settings(settings_dict)
        return {
            "status": "success",
            "message": "设置已更新"
        }
    
    @staticmethod
    def getComputeBalance():
        """获取计算余额（预留）"""
        # 预留接口，返回默认值
        return {
            "balance": 0.0
        }
