from database import get_db_connection


class Settings:
    """设置模型"""
    
    @staticmethod
    def get_current_model():
        """获取当前模型"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT value FROM settings WHERE key = ?", ("current_model",))
        result = cursor.fetchone()
        conn.close()
        return result[0] if result else "gpt-3.5-turbo"
    
    @staticmethod
    def update_model(model_name):
        """更新模型"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE settings SET value = ? WHERE key = ?", (model_name, "current_model"))
        conn.commit()
        conn.close()
    
    @staticmethod
    def get_newapi_base_url():
        """获取 NewAPI 基础 URL"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT value FROM settings WHERE key = ?", ("newapi_base_url",))
        result = cursor.fetchone()
        conn.close()
        return result[0] if result else "http://localhost:3000/v1"
    
    @staticmethod
    def get_newapi_api_key():
        """获取 NewAPI API Key"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT value FROM settings WHERE key = ?", ("newapi_api_key",))
        result = cursor.fetchone()
        conn.close()
        return result[0] if result else ""
    
    @staticmethod
    def update_settings(settings_dict):
        """更新设置"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        for key, value in settings_dict.items():
            cursor.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (key, value))
        
        conn.commit()
        conn.close()
