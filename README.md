```
uv init test002 --python 3.12
uv add "fastapi[standard]" "sqlalchemy[asyncio]" aiomysql alembic pydantic-settings
uv add --dev ruff pytest pytest-asyncio mypy
uv add langchain langchain-openai langchain-community langgraph
uv add langchain-chroma chromadb fastembed
uv sync
```

```
mkdir app
```
```
uv run alembic init -t async alembic
```