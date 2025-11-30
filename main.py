from fastapi import FastAPI
from app.routes import user_routes
from app.database import Base, engine   
from app.routes.furniture_routes import router as furniture_router
from app.routes.user_routes import router as user_router

# 모델 import (테이블 생성 위해)
from app.models.user import User

app = FastAPI()

# 개발 단계에서는 자동 테이블 생성
Base.metadata.create_all(bind=engine)

app.include_router(user_routes.router)
app.include_router(furniture_router)