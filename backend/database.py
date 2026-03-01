import sqlite3
from pathlib import Path

# 确保数据库文件所在目录存在
DB_PATH = Path(__file__).parent / "byd.db"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 创建 settings 表 (key-value 结构)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
    )
    ''')
    
    # 插入默认模型配置
    cursor.execute('''
    INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)
    ''', ("current_model", "gpt-3.5-turbo"))
    
    # 插入默认 NewAPI 配置
    cursor.execute('''
    INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)
    ''', ("newapi_base_url", "http://localhost:3000/v1"))
    
    cursor.execute('''
    INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)
    ''', ("newapi_api_key", ""))
    
    conn.commit()
    conn.close()
