from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import init_database
from modules.base_config.routes import router as base_config_router
from utils.task_report import generate_task_report

# 初始化数据库
init_database()

# 创建 FastAPI 应用
app = FastAPI(title="BYD API", version="1.0.0")

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的前端域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(base_config_router)


@app.on_event("startup")
def startup_event():
    """启动事件"""
    # 生成任务报告
    report_path = generate_task_report(
        task_description="完成 Phase 0 基础框架",
        completion_status="已完成"
    )
    print(f"任务报告已生成: {report_path}")


@app.get("/")
def root():
    """根路径"""
    return {"message": "BYD API 服务正在运行"}
