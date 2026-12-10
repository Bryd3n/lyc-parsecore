# Actividad II — Benchmarking y Comparativa Morfológica/Sintáctica

Estudio de procesamiento intensivo del Tema 2 para los cuatro entornos exigidos: **R, Python, Rust y Mojo**.

> **Estado actual (10/12/2026):** **Rust** y **Python** están integrados y ejecutados en la máquina de referencia con el protocolo común ($N=600$, 3 repeticiones, traza `88209.000000`). **Mojo** se ajustó a $N=600$ y se validó con el runtime oficial 1.2.0. **GNU R** permanece pendiente hasta que Eliseo Meneses, responsable del lenguaje, suba su implementación.

---

## 🧮 Algoritmo Estándar Acordado

**Multiplicación de Matrices Densas $N \times N$ ($N = 600$, precisión doble `f64`, $216,000,000$ operaciones $O(N^3)$)** sin librerías C externas (solo bucles y estructuras nativas del lenguaje):

- Matriz $A[i, j] = ((i \times 1 + j) \bmod 100) \times 0.01$
- Matriz $B[i, j] = ((i \times 2 + j) \bmod 100) \times 0.01$
- Orden de bucles **`i-k-j`** sobre almacenamiento contiguo *row-major*.
- Se promedian **3 ejecuciones** y se imprime la **traza** ($\sum C[i, i]$) como *checksum* de validación (evita *Dead Code Elimination* en compiladores nativos y garantiza igualdad matemática entre los lenguajes).

---

## 💻 Entornos de Prueba

### Máquina de referencia (Rust y Python)

- **CPU:** 13th Gen Intel(R) Core(TM) i5-13420H
- **Memoria RAM:** 16 GB (15.71 GB utilizables)
- **Sistema Operativo:** Microsoft Windows 11 Home
- **Rust:** `cargo` + LLVM, perfil `release` (`opt-level = 3`, `lto = true`)
- **Python:** CPython 3.12.2 (Windows nativo)

### Validación de Mojo (runtime 1.2.0)

- **Runtime:** Mojo 1.2.0
- **Entorno reproducible:** [`Mojo/pixi.toml`](Mojo/pixi.toml) (canales oficiales de Modular y conda-forge)
- **Código:** [`Mojo/benchmark_n600.mojo`](Mojo/benchmark_n600.mojo)
- **Resultado crudo:** [`Mojo/resultado_mojo_n600.txt`](Mojo/resultado_mojo_n600.txt)

> La fila de Mojo se reporta como validación independiente del protocolo; no se mezcla con la tabla de la máquina de referencia.

---

## ⚙️ Instrucciones de Ejecución

### Rust (máquina de referencia)

```bash
cd Rust
cargo run --release
```

### Python (máquina de referencia)

```bash
cd Python
python benchmark_matrices.py --n 600 --reps 3
```

En Windows, si la consola no está en UTF-8: `set PYTHONUTF8=1` (PowerShell: `$env:PYTHONUTF8='1'`).

### Mojo (runtime 1.2.0)

```bash
cd Mojo
pixi run build
/usr/bin/time -v ./benchmark_n600
# o directamente: pixi run benchmark
```

El entorno está fijado en `Mojo/pixi.toml` (Mojo 1.2 y canales oficiales de Modular + conda-forge).

### GNU R (pendiente de entrega)

```bash
cd R
Rscript --vanilla benchmark_matrices.R 600 3
```

La carpeta `R/` no forma parte de la entrega actual hasta que su responsable la suba.

---

## 📊 Resultados

### Tabla principal (máquina de referencia)

| Lenguaje | Paradigma dominante | Mecanismo de ejecución | Tiempo promedio (ms) | Memoria pico / base (MB) |
| :--- | :--- | :--- | ---: | ---: |
| **GNU R** | Imperativo, funcional vectorizado, OO | Interpretado / Bytecode VM (GNU R 4.x) | **Pendiente** | **Pendiente** |
| **Python** | Multiparadigma (OO, imperativo, funcional) | Interpretado (CPython 3.12 VM + GIL) | **12,709.750** (13,073.520 / 12,342.648 / 12,713.083) | **75.145** (pico real; 8.240 base) |
| **Rust** | Multiparadigma (imperativo, funcional, sistemas) | Compilación nativa (LLVM) | **39.614** (40.169 / 38.796 / 39.876) | **8.240** (3 buffers `f64`) |

**Checksum común:** Rust, Python y Mojo reportaron `88209.000000` (Mojo: `88209.00000000003` por punto flotante).

### Validación de Mojo (N=600, runtime 1.2.0)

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

**Nota sobre memoria:** no es una métrica homogénea. Rust reporta la suma teórica de los tres buffers contiguos (`3 × N × N × 8 bytes`), Python el *peak working set* del proceso y Mojo el Max RSS reportado durante su validación. Para una comparación estricta de memoria debería medirse RSS en el mismo sistema operativo.

**Relación de rendimiento:** en la i5, Rust es ~321× más rápido que Python. R queda pendiente.
