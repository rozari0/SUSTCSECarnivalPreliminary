FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV PATH="/root/.local/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_PROJECT_ENVIRONMENT="/usr/local/"

COPY . /app

WORKDIR /app
RUN uv sync --frozen --no-cache

CMD ["uvicorn", "src.main:app", "--port", "8081", "--host", "0.0.0.0"]