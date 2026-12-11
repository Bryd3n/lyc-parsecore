# Imagen reproducible para el benchmark de Python (CPython)
# Uso:
#   docker build -t parsecore-python .
#   docker run --rm --cpus=1 parsecore-python
#   docker run --rm --cpus=1 parsecore-python /usr/bin/time -v python benchmark_matrices.py
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONIOENCODING=UTF-8 \
    LANG=C.UTF-8

# `time` permite verificar el Max RSS de forma externa con /usr/bin/time -v.
RUN apt-get update \
    && apt-get install -y --no-install-recommends time \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY benchmark_matrices.py /app/benchmark_matrices.py

CMD ["python", "benchmark_matrices.py"]
