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
