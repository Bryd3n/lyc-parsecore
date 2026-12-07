# Actividad II — Benchmarking y Comparativa Morfológica/Sintáctica

Estudio de procesamiento intensivo del Tema 2 para los cuatro entornos exigidos: **R, Python, Rust y Mojo**.

> **Estado actual:** la implementación de **Rust** está disponible y ejecutada. Las carpetas `R/`, `Python/` y `Mojo/` se integrarán cuando el resto del equipo entregue sus códigos.

---

## 🧮 Algoritmo Estándar Acordado

**Multiplicación de Matrices Densas $N \times N$ ($N = 600$, precisión doble `f64`, $216,000,000$ operaciones $O(N^3)$)** sin librerías C externas (solo bucles y estructuras nativas del lenguaje):

- Matriz $A[i, j] = ((i \times 1 + j) \bmod 100) \times 0.01$
- Matriz $B[i, j] = ((i \times 2 + j) \bmod 100) \times 0.01$
- Se promedian **3 ejecuciones** y se imprime la **traza** ($\sum C[i, i]$) como *checksum* de validación (evita *Dead Code Elimination* en compiladores nativos y garantiza igualdad matemática entre los 4 lenguajes).

---

## 💻 Especificaciones del Entorno de Pruebas (Hardware / OS)

- **CPU:** 13th Gen Intel(R) Core(TM) i5-13420H
- **Memoria RAM:** 16 GB (15.71 GB utilizables)
- **Sistema Operativo:** Microsoft Windows 11 Home

---

## ⚙️ Instrucciones de Compilación y Ejecución

### Rust

```bash
cd Rust
cargo run --release
```

El perfil `release` está configurado con `opt-level = 3` y `lto = true` en `Cargo.toml`.

### R, Python y Mojo

Pendientes de integrar. El script `run_benchmark.ps1` ya contempla los comandos para ejecutar cada lenguaje cuando sus archivos estén disponibles.

---

## 📊 Resultados de Referencia

| Lenguaje | Paradigma dominante | Mecanismo de ejecución | Tiempo promedio (ms) | Memoria pico (MB) |
| :--- | :--- | :--- | ---: | ---: |
| **Rust** | Multiparadigma (imperativo + funcional) | Compilación nativa (LLVM) | **38.401** | **8.240** (3 buffers `f64`) |
| R | Imperativo / OO | Interpretado / Bytecode VM (GNU R) | Pendiente | Pendiente |
| Python | Multiparadigma (OO, imperativo, funcional) | Interpretado (CPython / VM) | Pendiente | Pendiente |
| Mojo | Multiparadigma | Compilación nativa (MLIR + LLVM) | Pendiente | Pendiente |

**Nota:** el tiempo de Rust corresponde a 3 corridas en la máquina indicada; puede variar según la carga del sistema. La memoria reportada en Windows es la suma teórica de los tres buffers contiguos (`3 × N × N × 8 bytes`), no el *working set* completo del proceso.
