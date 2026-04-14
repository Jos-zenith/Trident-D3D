# Trident3D Rural Climate Intelligence

A DiCRA-anchored, open, low-cost climate risk intelligence stack for Indian rural users.

## Mission
Build a national, decision-ready platform that integrates climate and agri-risk data, generates 10-15 year hazard outlooks, and serves three user groups:
- Farmers
- Rural finance institutions
- Public policy and planning teams

## Project Scope (MVP)
- Layer 1: Data integration through interoperable APIs
- Layer 2: Near-term hazard forecasting for rural/agri risks
- Layer 3: Decision-ready dashboards and alerts
- 3D extension: Web 3D maps and printable STL outputs

## Repository Layout
- `backend/`: FastAPI service (catalog, placeholder advice, forecast API stubs)
- `frontend/`: Mobile-first starter web app
- `docs/`: Architecture, roadmap, and dataset onboarding notes

## Quick Start
### 1) Backend
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs at `http://127.0.0.1:8000`.

### 2) Frontend
Use any static server from `frontend/`, for example:
```bash
cd frontend
python -m http.server 5500
```

Open `http://127.0.0.1:5500`.

## Sprint 0 Deliverables
- Unified dataset catalog endpoint
- Hazard and advisory API contracts
- Mobile-first dashboard skeleton
- Documentation for consortium onboarding

## Next Milestones
See `docs/roadmap.md`.
