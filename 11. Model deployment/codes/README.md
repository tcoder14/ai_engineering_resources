# FastAPI for ML: from zero to a Dockerized model API

Each module has a diagram in [diagrams/](diagrams/). Open the `.excalidraw` files at https://excalidraw.com (File > Open) or with the VS Code "Excalidraw" extension.

| # | Topic | Diagram | Code |
|---|-------|---------|------|
| 01 | What is an API, HTTP, REST, JSON | `01-intro-to-apis` | none |
| 02 | Project setup with uv | `02-uv-setup` | none |
| 03 | FastAPI CRUD | `03-fastapi-crud` | [03-notes-api/](03-notes-api/) |
| 04 | Frontend + backend (sign up / sign in) | `04-frontend-backend` | [04-auth-app/](04-auth-app/) |
| 05 | Testing with Swagger | `05-swagger` | uses 03 and 04 |
| 06 | ML image classification API | `06-ml-api` | [06-ml-api/](06-ml-api/) |
| 07 | Virtualization and Docker | `07-virtualization-docker` | none |
| 08 | Dockerfile + Docker Compose | `08-dockerfile-compose` | [06-ml-api/backend/](06-ml-api/backend/) |

Install uv once:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh                 # Linux / Mac
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"       # Windows
```

## 03 — Notes API

```bash
# terminal 1
cd 03-notes-api/backend
uv run fastapi dev main.py        # open http://127.0.0.1:8000/docs

# terminal 2
cd 03-notes-api/frontend
uv run python -m http.server 5500        # open http://localhost:5500
```

To build it from scratch: run `uv init notes-api`, `cd notes-api`, `uv add "fastapi[standard]"`, then write `main.py`.

## 04 — Sign up / sign in

```bash
# terminal 1
cd 04-auth-app/backend
uv run fastapi dev main.py

# terminal 2
cd 04-auth-app/frontend
uv run python -m http.server 5500        # open http://localhost:5500
```

## 06 — ML API

```bash
# terminal 1
cd 06-ml-api/backend
uv run fastapi dev main.py        # first run downloads torch (~200 MB) and model weights

# terminal 2
cd 06-ml-api/frontend
uv run python -m http.server 5500        # open http://localhost:5500
```

Or in `/docs`, open `POST /predict`, click "Try it out", choose an image, and click "Execute".

## 08 — Docker

```bash
cd 06-ml-api/backend
docker compose up --build         # http://localhost:8000/docs
docker compose down
```
