# ============================================================
#  main.py — Ponto de entrada do DevPanel
#  API REST que coleta e serve métricas do sistema em tempo real
# ============================================================

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import metricas

app = FastAPI(
    title="DevPanel — Painel de Monitoramento",
    description="API REST que coleta métricas do sistema em tempo real — desenvolvida por Janderson Maciel",
    version="1.0.0",
)

# Permite que o dashboard (frontend) acesse a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(metricas.router, prefix="/metricas", tags=["Métricas"])

@app.get("/")
def raiz():
    return {"mensagem": "DevPanel API no ar! Acesse /docs para ver os endpoints."}
