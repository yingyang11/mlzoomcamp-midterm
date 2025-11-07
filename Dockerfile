FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libffi-dev libssl-dev build-essential curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY . /app

ENV PATH="/root/.local/bin:$PATH"
RUN curl -LsSf https://astral.sh/uv/install.sh | sh \
    && if [ -f uv.lock ]; then \
    uv sync --python 3.13 ; \
    else \
    echo "Error: uv.lock file not found. Please run 'uv pip compile requirements.txt' locally first." && exit 1 ; \
    fi

# Add installed packages to PATH
ENV PATH="/app/.venv/bin:$PATH"

RUN useradd --create-home app && chown -R app:app /app

USER app

EXPOSE 80

CMD ["uvicorn", "predict:app", "--host", "0.0.0.0", "--port", "80"]