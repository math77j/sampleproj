# Data Engineering Template

FastAPI + Streamlit + Redis

## Structure

```
├── api/          # FastAPI
│   ├── main.py
│   └── Dockerfile
├── web/          # Streamlit
│   ├── main.py
│   └── Dockerfile
├── lib/          # Shared
│   └── cache.py
└── docker-compose.yml
```

## Run

```bash
docker-compose up --build
```

- API: http://localhost:8000/docs
- Web: http://localhost:8501