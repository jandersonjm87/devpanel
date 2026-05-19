# 📊 DevPanel — Painel de Monitoramento de Sistema

Painel web em tempo real para monitorar recursos do sistema, desenvolvido com **FastAPI**, **psutil** e **HTML/CSS/JavaScript puro**.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100-green?logo=fastapi)
![psutil](https://img.shields.io/badge/psutil-5.9-orange)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen)

---

## 💡 Sobre o projeto

O **DevPanel** é um sistema completo de monitoramento dividido em duas partes:

- **API REST** (FastAPI) — coleta métricas do sistema em tempo real via endpoints
- **Dashboard Web** (HTML/CSS/JS) — consome a API e exibe os dados visualmente, atualizando automaticamente a cada 3 segundos

Inspirado em ferramentas reais usadas por times de DevOps e infraestrutura para monitorar servidores em produção.

---

## 🖥️ O que monitora

| Métrica | Detalhes |
|---|---|
| **CPU** | Uso em %, núcleos físicos/lógicos, frequência |
| **Memória RAM** | Uso em %, total, usado e livre em GB |
| **Disco** | Uso em %, total, usado e livre em GB |
| **Rede** | Total de dados enviados e recebidos em MB |
| **Sistema** | OS, hostname, uptime, hora atual |

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|---|---|
| [FastAPI](https://fastapi.tiangolo.com/) | API REST com endpoints de métricas |
| [psutil](https://psutil.readthedocs.io/) | Coleta de dados do sistema operacional |
| [Uvicorn](https://www.uvicorn.org/) | Servidor ASGI |
| HTML/CSS/JS | Dashboard web sem frameworks |

---

## 📁 Estrutura do projeto

```
devpanel/
│
├── app/
│   ├── main.py          # Ponto de entrada da API
│   ├── coletor.py       # Coleta de métricas com psutil
│   └── routers/
│       └── metricas.py  # Endpoints da API
│
├── dashboard.html       # Painel web (abre no navegador)
├── requirements.txt
└── README.md
```

---

## ▶️ Como rodar

### 1. Clone o repositório
```bash
git clone https://github.com/jandersonjm87/devpanel.git
cd devpanel
```

### 2. Crie e ative o ambiente virtual
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Rode a API
```bash
uvicorn app.main:app --reload
```

### 5. Abra o dashboard
Abra o arquivo **`dashboard.html`** diretamente no navegador.

A página conecta automaticamente com a API e exibe os dados em tempo real.

---

## 📡 Endpoints da API

| Método | Rota | Descrição |
|--------|------|-----------|
| `GET` | `/metricas/` | Todas as métricas de uma vez |
| `GET` | `/metricas/cpu` | Métricas da CPU |
| `GET` | `/metricas/memoria` | Métricas da RAM |
| `GET` | `/metricas/disco` | Métricas do disco |
| `GET` | `/metricas/rede` | Tráfego de rede |
| `GET` | `/metricas/sistema` | Informações do SO |

---

## 👨‍💻 Autor

**Janderson Maciel Alves da Silva**
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Janderson-blue?logo=linkedin)](https://linkedin.com/in/janderson-maciel-1791872b1)
[![GitHub](https://img.shields.io/badge/GitHub-jandersonjm87-black?logo=github)](https://github.com/jandersonjm87)

---

## 📄 Licença

Este projeto está sob a licença MIT.
