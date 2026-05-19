# ============================================================
#  routers/metricas.py — Endpoints da API de monitoramento
#  Cada rota retorna uma fatia diferente das métricas do sistema
# ============================================================

from fastapi import APIRouter
from app import coletor

router = APIRouter()


@router.get("/")
def todas_metricas():
    """Retorna todas as métricas do sistema em uma única chamada."""
    return coletor.coletar_tudo()


@router.get("/cpu")
def cpu():
    """Retorna métricas detalhadas da CPU."""
    return coletor.coletar_cpu()


@router.get("/memoria")
def memoria():
    """Retorna métricas detalhadas da memória RAM."""
    return coletor.coletar_memoria()


@router.get("/disco")
def disco():
    """Retorna métricas detalhadas do disco principal."""
    return coletor.coletar_disco()


@router.get("/rede")
def rede():
    """Retorna métricas de tráfego de rede."""
    return coletor.coletar_rede()


@router.get("/sistema")
def sistema():
    """Retorna informações gerais do sistema operacional."""
    return coletor.coletar_sistema()
