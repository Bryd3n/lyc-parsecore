# Imagen reproducible para el benchmark de Mojo (ParseCore / Luis Rojas)
# Uso:
#   docker build -t parsecore-mojo .
#   docker run --rm parsecore-mojo
#   docker run --rm parsecore-mojo /usr/bin/time -v pixi run mojo run benchmark_matriz.mojo
FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive \
    PIXI_HOME=/opt/pixi \
    PATH=/opt/pixi/bin:$PATH \
    PIXI_NO_PATH_UPDATE=1

RUN apt-get update && apt-get install -y --no-install-recommends \
        curl ca-certificates git time procps libgomp1 build-essential \
    && rm -rf /var/lib/apt/lists/*

# Instalaci?n de pixi (gestor oficial recomendado por Modular)
RUN curl -fsSL https://pixi.sh/install.sh | bash

# Proyecto con el canal oficial de Modular (conda.modular.com) + conda-forge
WORKDIR /work
RUN pixi init /work/env -c https://conda.modular.com/max -c conda-forge \
    && cd /work/env \
    && pixi add "mojo=1.2.0"

WORKDIR /work/env
COPY benchmark_matriz.mojo /work/env/benchmark_matriz.mojo

# Compilaci?n expl?cita a binario nativo (MLIR + LLVM)
RUN pixi run mojo build benchmark_matriz.mojo -o benchmark_matriz

CMD ["./benchmark_matriz"]

