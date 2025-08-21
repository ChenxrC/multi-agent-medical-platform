
# MDT Multi-Agent Collaboration Platform (Skeleton)

This is a **downloadable starter skeleton** for the Multidisciplinary Team (MDT) platform using:
- Frontend: Vue (not included here — focus is backend orchestration skeleton)
- Backend: **Django (ASGI) + Django REST Framework + Channels**
- Agents: modular **AI Agents** orchestrated via **Event Bus** and **Celery**
- Deploy: **Docker / docker-compose (dev)**; cloud-ready

> Generated: 2025-08-16T02:49:56.191865Z

## Structure
```
backend/
  config/                 # Django project
  apps/orchestrator/      # Agents & orchestration
  prompts/                # Prompt templates
  tests/                  # Minimal tests (pytest)
docker-compose.yml        # Dev compose
requirements.txt          # Python deps
.cursorrules              # Cursor repo-wide rules
agents/                   # Cursor per-agent guides
.env.example
```

## Quickstart (Dev)
1. Python 3.11+, Docker
2. Copy `.env.example` to `.env` and adjust values.
3. `docker compose up --build`
4. Open http://localhost:8000

## Notes
- This is a minimal skeleton for fast iteration in **Cursor**.
- Agents are **tool-isolated**; replace tool stubs in `apps/orchestrator/tools/` to connect to your RAG/CPG/ICD providers.
- See `agents/*.md` for per-agent implementation tasks.


