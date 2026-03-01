import os
from datetime import datetime
from pathlib import Path

def generate_task_report(task_description, completion_status):
    """生成任务报告"""
    # 确保报告目录存在
    reports_dir = Path(__file__).parent.parent / "reports"
    reports_dir.mkdir(exist_ok=True)
    
    # 生成报告文件名
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    report_filename = f"task_{timestamp}.txt"
    report_path = reports_dir / report_filename
    
    # 生成项目文件树
    project_tree = generate_project_tree()
    
    # 生成数据库表结构
    db_structure = generate_db_structure()
    
    # 生成主要文件/目录介绍
    file_intro = generate_file_intro()
    
    # 构建报告内容
    report_content = f"""任务描述: {task_description}

完成情况: {completion_status}

当前项目文件树:
{project_tree}

主要文件/目录介绍:
{file_intro}

数据库表结构:
{db_structure}
"""
    
    # 写入报告文件
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report_content)
    
    return str(report_path)

def generate_project_tree():
    """生成项目文件树"""
    tree = []
    base_path = Path(__file__).parent.parent.parent  # 项目根目录
    
    def traverse(path, prefix=""):
        items = sorted(os.listdir(path))
        # 排除的目录列表
        excluded_dirs = ['node_modules', '__pycache__', '.next', 'venv', '.git']
        
        for i, item in enumerate(items):
            # 跳过排除的目录
            if item in excluded_dirs:
                continue
                
            item_path = path / item
            is_last = i == len(items) - 1
            
            if is_last:
                tree.append(f"{prefix}└── {item}")
                new_prefix = f"{prefix}    "
            else:
                tree.append(f"{prefix}├── {item}")
                new_prefix = f"{prefix}│   "
            
            if item_path.is_dir() and not item.startswith('.'):
                traverse(item_path, new_prefix)
    
    traverse(base_path)
    return "\n".join(tree)

def generate_db_structure():
    """生成数据库表结构"""
    from database import get_db_connection
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 获取所有表
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    
    structure = []
    for table in tables:
        table_name = table[0]
        structure.append(f"表名: {table_name}")
        
        # 获取表结构
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()
        
        for col in columns:
            col_id, col_name, col_type, not_null, default, pk = col
            structure.append(f"  - 字段: {col_name}, 类型: {col_type}, 非空: {'是' if not_null else '否'}, 主键: {'是' if pk else '否'}")
        
        structure.append("")
    
    conn.close()
    return "\n".join(structure)

def generate_file_intro():
    """生成主要文件/目录介绍"""
    intro = [
        "backend/",
        "  - main.py: 主应用入口，负责路由注册和数据库初始化",
        "  - database.py: 数据库配置和初始化",
        "  - modules/base_config/: base-config 模块",
        "    - routes.py: 模块路由定义",
        "    - models.py: 数据模型",
        "    - services.py: 业务逻辑",
        "    - mcp.py: MCP 接口实现",
        "    - schemas.py: 数据验证模式",
        "  - utils/task_report.py: 任务报告生成工具",
        "  - reports/: 任务报告存放目录",
        "frontend/",
        "  - app/page.tsx: 聊天页面",
        "  - app/settings/page.tsx: 设置页面",
    ]
    return "\n".join(intro)
