FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /src

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN python -m pip install --upgrade pip \
    && pip install --no-cache-dir uv

COPY pyproject.toml README.md ./

RUN uv pip install --system --no-cache-dir -e .

COPY . .

EXPOSE 8051

CMD ["streamlit", "run", "main.py", "--server.port=8051", "--server.address=0.0.0.0", "--server.headless=true"]