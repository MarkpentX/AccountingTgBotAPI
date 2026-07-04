from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import api_v1_router

app = FastAPI(docs_url="/docs")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Разрешить любые домены
    allow_credentials=False,  # Для "*" должно быть False
    allow_methods=["*"],      # Все HTTP методы
    allow_headers=["*"],      # Все заголовки
)

app.include_router(api_v1_router, prefix="/api/v1")