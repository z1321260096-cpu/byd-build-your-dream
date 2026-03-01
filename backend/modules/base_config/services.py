import httpx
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
        try:
            settings = MCP.getSettings()
            current_model = settings.get('current_model', 'gpt-3.5-turbo')
            newapi_base_url = settings.get('newapi_base_url', 'http://localhost:3000/v1')
            newapi_api_key = settings.get('newapi_api_key', '')
            
            headers = {
                'Content-Type': 'application/json'
            }
            
            if newapi_api_key:
                headers['Authorization'] = f'Bearer {newapi_api_key}'
            
            payload = {
                "model": current_model,
                "messages": [{"role": "user", "content": message}]
            }
            
            print(f"尝试连接到: {newapi_base_url}/chat/completions")
            print(f"使用模型: {current_model}")
            
            response = httpx.post(
                f"{newapi_base_url}/chat/completions",
                headers=headers,
                json=payload,
                timeout=30.0
            )
            
            print(f"响应状态码: {response.status_code}")
            
            response.raise_for_status()
            data = response.json()
            return data['choices'][0]['message']['content']
        except httpx.HTTPStatusError as e:
            return f"HTTP 错误: {e.response.status_code} - {e.response.text}"
        except httpx.RequestError as e:
            return f"请求错误: 无法连接到 NewAPI - {str(e)}"
        except Exception as e:
            return f"错误: {str(e)}"
    
    @staticmethod
    def update_settings(settings_dict):
        """更新设置"""
        return MCP.updateSettings(settings_dict)
    
    @staticmethod
    def get_available_models():
        """获取可用模型"""
        try:
            settings = MCP.getSettings()
            newapi_base_url = settings.get('newapi_base_url', 'http://localhost:3000/v1')
            newapi_api_key = settings.get('newapi_api_key', '')
            
            headers = {
                'Content-Type': 'application/json'
            }
            
            if newapi_api_key:
                headers['Authorization'] = f'Bearer {newapi_api_key}'
            
            response = httpx.get(
                f"{newapi_base_url}/models",
                headers=headers,
                timeout=30.0
            )
            
            response.raise_for_status()
            data = response.json()
            
            # 提取模型名称列表
            models = [model['id'] for model in data.get('data', [])]
            return models
        except Exception as e:
            print(f"获取可用模型失败: {str(e)}")
            # 失败时返回空列表
            return []
