# ============================================================
#  coletor.py — Coleta as métricas do sistema usando psutil
#  psutil é uma biblioteca Python famosa usada em projetos
#  reais de monitoramento de servidores e infraestrutura
# ============================================================

import psutil
import platform
from datetime import datetime, timedelta


def coletar_cpu() -> dict:
    """Coleta o uso atual da CPU e informações do processador."""
    return {
        "uso_percent": psutil.cpu_percent(interval=1),
        "nucleos_fisicos": psutil.cpu_count(logical=False),
        "nucleos_logicos": psutil.cpu_count(logical=True),
        "frequencia_mhz": round(psutil.cpu_freq().current, 1) if psutil.cpu_freq() else None,
    }


def coletar_memoria() -> dict:
    """Coleta o uso atual da memória RAM."""
    mem = psutil.virtual_memory()
    return {
        "total_gb": round(mem.total / (1024 ** 3), 2),
        "usado_gb": round(mem.used / (1024 ** 3), 2),
        "livre_gb": round(mem.available / (1024 ** 3), 2),
        "uso_percent": mem.percent,
    }


def coletar_disco() -> dict:
    """Coleta o uso do disco principal."""
    disco = psutil.disk_usage("/") if platform.system() != "Windows" else psutil.disk_usage("C:\\")
    return {
        "total_gb": round(disco.total / (1024 ** 3), 2),
        "usado_gb": round(disco.used / (1024 ** 3), 2),
        "livre_gb": round(disco.free / (1024 ** 3), 2),
        "uso_percent": disco.percent,
    }


def coletar_rede() -> dict:
    """Coleta o tráfego de rede acumulado desde o boot."""
    rede = psutil.net_io_counters()
    return {
        "enviado_mb": round(rede.bytes_sent / (1024 ** 2), 2),
        "recebido_mb": round(rede.bytes_recv / (1024 ** 2), 2),
    }


def coletar_sistema() -> dict:
    """Coleta informações gerais do sistema operacional."""
    boot = datetime.fromtimestamp(psutil.boot_time())
    uptime = datetime.now() - boot
    horas, resto = divmod(int(uptime.total_seconds()), 3600)
    minutos = resto // 60

    return {
        "sistema_operacional": platform.system(),
        "versao": platform.version()[:50],
        "hostname": platform.node(),
        "uptime": f"{horas}h {minutos}min",
        "hora_atual": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
    }


def coletar_tudo() -> dict:
    """Retorna todas as métricas em uma única chamada."""
    return {
        "cpu": coletar_cpu(),
        "memoria": coletar_memoria(),
        "disco": coletar_disco(),
        "rede": coletar_rede(),
        "sistema": coletar_sistema(),
    }
