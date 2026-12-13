# Mojo N=600 — Validación con Mojo 1.2.0

Se añadió `benchmark_n600.mojo` para aplicar el protocolo común del equipo: $N=600$, `Float64`, inicialización determinista, orden `i-k-j`, tres repeticiones y traza $\sum C[i,i]$ como checksum.

- **Código:** [`benchmark_n600.mojo`](benchmark_n600.mojo)
- **Entorno:** [`pixi.toml`](pixi.toml)
- **Workflow CI:** [`.github/workflows/mojo-benchmark.yml`](../../../.github/workflows/mojo-benchmark.yml)

> **Entorno de ejecución:** esta medición se obtuvo en un *runner* `ubuntu-latest` de **GitHub Actions** con Mojo 1.2.0 provisto por `pixi`. El *runner* no expone en el resultado el modelo de CPU ni la RAM asignada, por lo que la fila de Mojo se reporta como **validación independiente** del protocolo y del checksum, no como comparación directa con las máquinas i3/i5. `pixi.toml` declara únicamente `linux-64` y `osx-arm64`, de modo que la validación no puede reproducirse en esta estación Windows sin WSL2/Docker.

## Resultados (N=600, 3 repeticiones)

| Métrica | Valor |
|---|---:|
| Ejecución 1 | 70.222 ms |
| Ejecución 2 | 66.153 ms |
| Ejecución 3 | 65.182 ms |
| **Promedio** | **67.186 ms** |
| Mínimo | 65.182 ms |
| Máximo | 70.222 ms |
| Memoria base (3 buffers `Float64`) | 8.240 MB |
| Pico (Max RSS) | 19.04 MB |
| Checksum (traza) | `88209.00000000003` |

La traza coincide con la de Rust y Python dentro del error de punto flotante, lo que confirma que la implementación ejecuta íntegramente el mismo producto matricial.

## Reproducción

```bash
cd TEMA2/02_Benchmarking/Mojo
pixi run build
/usr/bin/time -v ./benchmark_n600
```

O directamente:

```bash
pixi run benchmark
```

`pixi.toml` fija Mojo 1.2 y los canales oficiales de Modular y conda-forge. El resultado crudo de la corrida está en [`resultado_mojo_n600.txt`](resultado_mojo_n600.txt).
