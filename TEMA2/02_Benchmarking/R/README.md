# Benchmark GNU R — Multiplicación de Matrices (Equipo ParseCore)

Implementación en GNU R del algoritmo estándar de la Actividad II: **multiplicación de matrices densas $C = A \times B$ de $N \times N$ en `Float64` ($N=600$, 3 repeticiones, orden `i-k-j`, checksum = traza de $C$)**.

## Requisitos

- GNU R >= 4.0 (probado con **R 4.6.2**). Sin paquetes externos: solo `compiler`, incluido en la base.

## Instalación de R

- Ubuntu/Debian: `sudo apt update && sudo apt install r-base-core`
- Windows/macOS: https://cran.r-project.org/
- Windows (instalación en modo usuario sin privilegios de administrador): https://github.com/r-lib/rig

## Ejecución

```bash
Rscript --vanilla benchmark_matrices.R            # N=600, 3 repeticiones, variante escalar
Rscript --vanilla benchmark_matrices.R 600 3      # parámetros explícitos: N y repeticiones
Rscript --vanilla benchmark_matrices.R 600 3 vector  # variante vectorizada (referencia)
```

- **Variante escalar (oficial):** tres bucles R explícitos en orden `i-k-j`, comparable 1:1 con Python, Rust y Mojo.
- **Variante vectorizada (referencia):** delega el bucle `j` interno a operaciones vectoriales de R. No se usa en la fila oficial porque el costo del bucle interno sale del lenguaje R puro.

El script activa `compiler::enableJIT(3)` y compila las funciones con `compiler::cmpfun()` antes de medir. Para $N=600$ valida automáticamente que la traza sea `88209.000000` y termina con código de salida 1 si no coincide.

## Qué mide

- **Tiempo promedio / mínimo / máximo (ms):** `proc.time()` (reloj transcurrido) sobre `REPS` repeticiones.
- **Memoria base de estructuras:** `3 * N * N * 8 bytes` (tres buffers `Float64`).
- **Memoria R (heap):** máximo de `gc()` tras `gc(reset = TRUE)`; incluye la memoria base del intérprete.

## Resultado (máquina de validación Intel Core i3-4130)

| Métrica | Valor |
|---|---:|
| Ejecución 1 | 42,280 ms |
| Ejecución 2 | 42,920 ms |
| Ejecución 3 | 41,540 ms |
| **Promedio** | **42,246.667 ms** |
| Memoria base de estructuras | 8.240 MB |
| Heap máximo de R | 58.800 MB |
| Checksum (traza) | `88209.000000` |

Resultado crudo: [`resultado_r_n600.txt`](resultado_r_n600.txt). Entorno: Intel Core i3-4130 (2 núcleos/4 hilos, 3.40 GHz), 8 GB RAM, Windows 10 Enterprise LTSC, GNU R 4.6.2.

## Nota histórica

La carpeta conserva `benchmark_criba.R`, un benchmark previo de la **Criba de Eratóstenes** que no forma parte del protocolo común $N=600$. La fila oficial de R para el informe corresponde a `benchmark_matrices.R`.
