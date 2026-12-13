# Actividad II — Benchmarking y Comparativa Morfológica/Sintáctica

Estudio de procesamiento intensivo del Tema 2 para los cuatro entornos exigidos: **R, Python, Rust y Mojo**.

> **Estado actual (11/12/2026):** los cuatro entornos están integrados con el protocolo común ($N=600$, 3 repeticiones, traza `88209.000000`). **R, Python y Rust** se ejecutaron de forma homogénea en una misma máquina de validación (Intel Core i3-4130); **Python y Rust** conservan además la medición de referencia original (Intel Core i5-13420H); **Mojo** se validó con el runtime oficial 1.2.0 en un *runner* de GitHub Actions.

---

## 🧮 Algoritmo Estándar Acordado

**Multiplicación de Matrices Densas $N \times N$ ($N = 600$, precisión doble `f64`, $216,000,000$ operaciones $O(N^3)$)** sin librerías C externas (solo bucles y estructuras nativas del lenguaje):

- Matriz $A[i, j] = ((i \times 1 + j) \bmod 100) \times 0.01$
- Matriz $B[i, j] = ((i \times 2 + j) \bmod 100) \times 0.01$
- Orden de bucles **`i-k-j`** sobre almacenamiento contiguo *row-major*.
- Se promedian **3 ejecuciones** y se imprime la **traza** ($\sum C[i, i]$) como *checksum* de validación (evita *Dead Code Elimination* en compiladores nativos y garantiza igualdad matemática entre los lenguajes).

---

## 💻 Entornos de Prueba

### Máquina de validación homogénea (R, Python y Rust)

- **CPU:** Intel(R) Core(TM) i3-4130 (2 núcleos, 4 hilos, 3.40 GHz)
- **Memoria RAM:** 8 GB
- **Sistema Operativo:** Microsoft Windows 10 Enterprise LTSC
- **GNU R:** 4.6.2 (`Rscript`), `compiler::cmpfun` + `enableJIT(3)`
- **Python:** CPython 3.14.5 (Windows nativo)
- **Rust:** `rustc` 1.100.1, perfil `release` (`opt-level = 3`, `lto = true`)

### Máquina de referencia original (Python y Rust)

- **CPU:** 13th Gen Intel(R) Core(TM) i5-13420H
- **Memoria RAM:** 16 GB (15.71 GB utilizables)
- **Sistema Operativo:** Microsoft Windows 11 Home
- **Rust:** `cargo` + LLVM, perfil `release` (`opt-level = 3`, `lto = true`)
- **Python:** CPython 3.12.2 (Windows nativo)

### Validación de Mojo (runtime 1.2.0)

- **Runtime:** Mojo 1.2.0
- **Entorno reproducible:** [`Mojo/pixi.toml`](Mojo/pixi.toml) (canales oficiales de Modular y conda-forge, `linux-64`)
- **Ejecución:** *runner* `ubuntu-latest` de GitHub Actions mediante [`.github/workflows/mojo-benchmark.yml`](../../.github/workflows/mojo-benchmark.yml)
- **Código:** [`Mojo/benchmark_n600.mojo`](Mojo/benchmark_n600.mojo)
- **Resultado crudo:** [`Mojo/resultado_mojo_n600.txt`](Mojo/resultado_mojo_n600.txt)

> La fila de Mojo se reporta como validación independiente del protocolo; el *runner* CI no expone el modelo de CPU, por lo que no se mezcla con las tablas de las máquinas i3/i5.

---

## ⚙️ Instrucciones de Ejecución

### Rust

```bash
cd Rust
cargo run --release
```

### Python

```bash
cd Python
python benchmark_matrices.py --n 600 --reps 3
```

En Windows, si la consola no está en UTF-8: `set PYTHONUTF8=1` (PowerShell: `$env:PYTHONUTF8='1'`).

### GNU R

```bash
cd R
Rscript --vanilla benchmark_matrices.R 600 3
```

### Mojo (runtime 1.2.0)

```bash
cd Mojo
pixi run build
/usr/bin/time -v ./benchmark_n600
# o directamente: pixi run benchmark
```

El entorno está fijado en `Mojo/pixi.toml` (Mojo 1.2 y canales oficiales de Modular + conda-forge).

### Script unificado (Windows)

```powershell
cd 02_Benchmarking
.\run_benchmark.ps1 -Lang all
```

---

## 📊 Resultados

### Tabla 1 — Medición homogénea (Intel Core i3-4130)

| Lenguaje | Paradigma dominante | Mecanismo de ejecución | Tiempo promedio (ms) | Memoria reportada (MB) |
| :--- | :--- | :--- | ---: | ---: |
| **GNU R 4.6.2** | Imperativo, funcional vectorizado, OO | Intérprete + bytecode/JIT (`compiler::cmpfun`) | **42,246.667** (42,280 / 42,920 / 41,540) | **58.800** (heap máximo `gc()`) |
| **Python 3.14.5** | Multiparadigma (OO, imperativo, funcional) | CPython VM + GIL | **43,918.816** (43,794.533 / 44,465.115 / 43,496.800) | **73.820** (PeakWorkingSet) |
| **Rust 1.100.1** | Multiparadigma (imperativo, funcional, sistemas) | LLVM `--release` (`opt-level = 3`, LTO) | **116.251** (119.797 / 106.579 / 122.376) | **8.240** (3 buffers `f64`) |

**Checksum común:** los tres reportaron `88209.000000`.

### Tabla 2 — Medición de referencia original (Intel Core i5-13420H)

| Lenguaje | Paradigma dominante | Mecanismo de ejecución | Tiempo promedio (ms) | Memoria (MB) |
| :--- | :--- | :--- | ---: | ---: |
| **Python 3.12.2** | Multiparadigma (OO, imperativo, funcional) | CPython 3.12 VM + GIL | **12,709.750** (13,073.520 / 12,342.648 / 12,713.083) | **75.145** (pico real; 8.240 base) |
| **Rust (LLVM `--release`)** | Multiparadigma (imperativo, funcional, sistemas) | Compilación nativa (LLVM) | **39.614** (40.169 / 38.796 / 39.876) | **8.240** (3 buffers `f64`) |

### Tabla 3 — Validación de Mojo (N=600, runtime 1.2.0, GitHub Actions)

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

La traza coincide con la de Rust y Python dentro del error de punto flotante, lo que confirma que la implementación ejecuta el mismo producto matricial.

**Nota sobre memoria:** no es una métrica homogénea. Rust reporta la suma teórica de los tres buffers contiguos (`3 × N × N × 8 bytes`), Python el *peak working set* del proceso, R el máximo del heap de `gc()` y Mojo el Max RSS. Para una comparación estricta de memoria debería medirse RSS en el mismo sistema operativo.

**Relaciones de rendimiento:**

- En la i3: Python es ~1,04× el tiempo de R (≈4 % más lento); Rust es ~363,4× más rápido que R y ~377,8× más rápido que Python.
- En la i5: Rust es ~321× más rápido que Python.
- Mojo se valida aparte por haber corrido en un *runner* CI distinto.
