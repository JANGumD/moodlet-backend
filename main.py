from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from fastapi.staticfiles import StaticFiles
from app.routes import user_routes
from app.database import Base, engine
from app.routes.furniture_routes import router as furniture_router
from app.routes.user_routes import router as user_router
from app.routes.floorplan_router import router as floorplan_router
from app.routes.layout_router import router as layout_router

# 모델 import (테이블 생성 위해)
from app.models.user import User


app = FastAPI()

# ================================
# 🔥⭐ CORS 설정 — 필수 ⭐🔥
# ================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],         # 개발 단계에서는 전체 허용
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 개발 단계에서는 자동 테이블 생성
Base.metadata.create_all(bind=engine)

# 라우터 등록
app.include_router(user_routes.router)
app.include_router(furniture_router)
app.include_router(floorplan_router, prefix="/api")
app.include_router(layout_router, prefix="/api")

# backend 절대경로
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")

app.mount("/static", StaticFiles(directory=UPLOAD_DIR), name="static")

