from fastapi import FastAPI
from app.routes import user_routes
from app.database import Base, engine   # ⬅ 여기 수정됨

# 모델 import (테이블 생성 위해)
from app.models.user import User

app = FastAPI()

# 개발 단계에서는 자동 테이블 생성
Base.metadata.create_all(bind=engine)

app.include_router(user_routes.router)