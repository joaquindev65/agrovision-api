FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    libxcb1 \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

RUN pip install uv

COPY pyproject.toml .

RUN uv pip install --system --no-cache \
    fastapi \
    pillow \
    python-multipart \
    uvicorn \
    "ultralytics[export]" \
    --extra-index-url https://download.pytorch.org/whl/cpu \
    torch torchvision --index-url https://download.pytorch.org/whl/cpu

COPY app/ ./app/
COPY model/ ./model/

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]