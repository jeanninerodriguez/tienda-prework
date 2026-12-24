# Etapa 1: instalar dependencias en /install
FROM python:3.12-slim AS builder

WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Etapa 2: imagen final con usuario no root
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN addgroup --system tienda && adduser --system --ingroup tienda tienda

WORKDIR /app
RUN chown -R tienda:tienda /app

COPY --from=builder /install /usr/local
COPY --chown=tienda:tienda app/ ./app/
COPY --chown=tienda:tienda alembic/ ./alembic/
COPY --chown=tienda:tienda alembic.ini ./

USER tienda

CMD ["sh", "-c", "alembic upgrade head && exec uvicorn app.main:app --host 0.0.0.0 --port 8000"]