# Mojo N=600 — Validación con Mojo 1.2.0

Se añadió `benchmark_n600.mojo` para aplicar el protocolo común del equipo: $N=600$, `Float64`, inicialización determinista, orden `i-k-j`, tres repeticiones y traza $\sum C[i,i]$ como checksum.

- **Código:** [`benchmark_n600.mojo`](benchmark_n600.mojo)
- **Entorno:** [`pixi.toml`](pixi.toml)

> **Entorno de ejecución:** esta medición corresponde a una **validación independiente** del protocolo con el runtime oficial Mojo 1.2.0 provisto por `pixi`, por lo que la fila de Mojo se reporta como validación del protocolo y del checksum, no como comparación directa con las máquinas i3/i5. `pixi.toml` declara únicamente `linux-64` y `osx-arm64`, de modo que la validación no se reproduce en esta estación Windows sin WSL2/Docker.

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
