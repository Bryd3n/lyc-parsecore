# Actividad II — Benchmark en Python (CPython) — Paola Peña

## 1. Algoritmo estándar acordado

Se implementó el mismo algoritmo que fijó el equipo en `TEMA2/02_Benchmarking/README.md`:

- **Multiplicación de matrices densas** $C = A \times B$ de $N \times N$ con $N = 600$.
- Precisión doble (`float` de Python, equivalente a `f64`): **216,000,000 operaciones** $O(N^3)$.
- Inicialización acordada:
  - $A[i,j] = ((i \cdot 1 + j) \bmod 100) \times 0.01$
  - $B[i,j] = ((i \cdot 2 + j) \bmod 100) \times 0.01$
- **3 repeticiones** medidas.
- **Checksum:** traza de $C$ ($\sum C[i,i]$), igual que Rust, para validar que ambos lenguajes calculan lo mismo.
- **Sin NumPy ni extensiones C:** solo listas y bucles de CPython, para evidenciar el costo del intérprete y del GIL.

## 2. Resultados reales

### Fila oficial (Docker / WSL2, CPython 3.12.16)

| Métrica | Valor |
|---|---:|
| Tiempo promedio | **18,252.247 ms** |
| Tiempo mínimo | 18,011.815 ms |
| Tiempo máximo | 18,597.074 ms |
| Memoria pico real (VmHWM) | **71.355 MB** |
| Max RSS (`/usr/bin/time -v`) | 73,068 KB ≈ 71.36 MB |
| Memoria base de estructuras | 8.240 MB |
| Checksum (traza) | **88209.000000** |
| CPU | 99 % (single-thread) |
| Tiempo total del proceso | 55.18 s |

### Verificación cruzada (Windows nativo, CPython 3.14.6)

| Métrica | Valor |
|---|---:|
| Tiempo promedio | 18,461.491 ms |
| Tiempo mínimo | 18,417.319 ms |
| Tiempo máximo | 18,540.638 ms |
| Memoria pico real (PeakWorkingSet) | 77.977 MB |
| Checksum (traza) | 88209.000000 |

> El checksum coincide exactamente con el de Rust (`88209.000000`), lo que confirma la equivalencia matemática del benchmark.

### Medición unificada en la máquina de referencia (Windows nativo, CPython 3.12.2)

Para la tabla oficial del informe se repitió el benchmark el **10/12/2026** en la máquina de referencia del equipo (Intel Core i5-13420H, 16 GB RAM, Windows 11), con `PYTHONUTF8=1`:

| Métrica | Valor |
|---|---:|
| Tiempo promedio | **12,709.750 ms** |
| Corridas | 13,073.520 / 12,342.648 / 12,713.083 ms |
| Tiempo mínimo | 12,342.648 ms |
| Tiempo máximo | 13,073.520 ms |
| Memoria pico real (PeakWorkingSet) | **75.145 MB** |
| Memoria base de estructuras | 8.240 MB |
| Checksum (traza) | **88209.000000** |

La diferencia frente a los 18,252 ms de Docker se explica por el entorno: el contenedor se limitó a `--cpus=1` y una VM con ~3.95 GB, mientras que la corrida nativa usa todos los recursos del host y otra revisión de CPython (3.12.2 frente a 3.12.16). Ambas mediciones son válidas; la fila del informe usa la corrida nativa para que Python y Rust compartan exactamente la misma máquina y sistema operativo. R queda pendiente de la entrega de su responsable.

### Comparación con Rust (referencia del repositorio)

- Rust unificado (misma máquina, 3 corridas): **39.614 ms**; checksum `88209.000000`.
- Python unificado (Windows nativo): **12,709.750 ms**.
- **Python es ≈ 321 veces más lento que Rust** en este algoritmo ($12{,}709.750 / 39.614 \approx 321$).
- Con los valores originales de Paola en Docker (18,252 ms) y la referencia previa de Rust (38.401 ms), la relación era ≈ 475×; la conclusión cualitativa no cambia.

**Sobre la memoria:** Rust reporta **8.240 MB** como suma teórica de los tres buffers `f64` (en Windows no mide RSS real). Python reporta **8.240 MB** teóricos de buffers, pero su **pico real de proceso es 75.1 MB** por el costo de los objetos `float`, los punteros de las listas y el runtime. Para una comparación estrictamente justa, el equipo debería medir el RSS real de Rust en Linux/WSL2; de lo contrario se está comparando "buffers teóricos" contra "proceso completo".

## 3. Entorno de prueba

**Docker:**
- Docker Desktop 29.6.1, contenedor Linux sobre WSL2.
- Kernel: `6.18.33.2-microsoft-standard-WSL2`.
- 12 vCPU visibles, ~3.95 GB de RAM para la VM.
- Imagen: `python:3.12-slim`, CPython **3.12.16**.
- Ejecución con `--cpus=1` para forzar un solo núcleo (coherente con el GIL y con el benchmark single-thread).

**Windows nativo:**
- Windows 11, CPython **3.14.6**.
- Verificación cruzada de tiempos y checksum.

> El equipo reporta como hardware de referencia un Intel Core i5-13420H y 16 GB RAM. Los tiempos absolutos pueden variar; lo relevante es usar el mismo `N`, las mismas 3 repeticiones y el mismo checksum en los cuatro lenguajes.

## 4. Reproducción

### Docker (recomendado)

```bash
cd TEMA2/02_Benchmarking/Python

docker build -t parsecore-python .
docker run --rm --cpus=1 parsecore-python
docker run --rm --cpus=1 parsecore-python /usr/bin/time -v python benchmark_matrices.py
```

### Windows / Linux con Python instalado

```bash
cd TEMA2/02_Benchmarking/Python
python benchmark_matrices.py                 # N=600, 3 repeticiones
python benchmark_matrices.py --n 100 --reps 1  # prueba rápida
```

## 5. Características léxicas y sintácticas de Python (resumen para el informe)

### Léxico: tokens e indentación significativa
- El **tokenizador** de CPython produce tokens como `NAME`, `NUMBER`, `STRING`, `OP`, `NEWLINE`, `INDENT`, `DEDENT`, `COMMENT` (ignorado) y `ENCODING`.
- La **indentación es significativa**: al aumentar la sangría se emite `INDENT`; al disminuir, uno o más `DEDENT`. Por eso un bloque se delimita con dos puntos y sangría, no con llaves.
- Mezclar tabulaciones y espacios de forma inconsistente produce `TabError`; la sangría debe ser uniforme.
- Los comentarios empiezan con `#` y el tokenizador los descarta. Las cadenas pueden ser `'...'`, `"..."`, `'''...'''` o `"""..."""`.

**Ejemplo conceptual:**
```python
for i in range(n):      # NEWLINE, INDENT
    for k in range(n):  # NEWLINE, INDENT
        c[i] += a[k]    # ...
    # DEDENT al salir del for interno
# DEDENT al salir del for externo
```

### Sintaxis y semántica
- **Tipado dinámico:** las variables no declaran tipo; el objeto en tiempo de ejecución lleva su tipo. Una misma variable puede referenciar un `int`, luego un `str`, etc.
- **Todo es un objeto:** los `float` del benchmark son objetos (`PyFloatObject`) con overhead de memoria, no valores `double` "crudos".
- **Enlace tardío:** las referencias a nombres se resuelven en ejecución (legibilidad alta, pero menos verificaciones estáticas que Rust/Mojo).
- **Gramática:** CPython tokeniza → construye el AST (`ast`) → compila a **bytecode** → lo ejecuta en la **VM** (`ceval.c`). El bytecode se puede inspeccionar con `dis`.
- **Sin compilación nativa por defecto:** el bucle de 216 millones de iteraciones se ejecuta como instrucciones de bytecode, con despacho y chequeos dinámicos en cada iteración. Eso explica la diferencia de ~321× frente a Rust en la medición unificada (o ~475× con los valores Docker originales).

### CPython VM y GIL
- **CPython VM:** intérprete de bytecode; no genera código máquina nativo como Rust o Mojo (la JIT experimental de 3.13+ está desactivada por defecto).
- **GIL (Global Interpreter Lock):** un cerrojo global que permite que **un solo hilo ejecute bytecode Python a la vez** dentro del proceso. Para cómputo CPU-bound, lanzar varios hilos no acelera el cálculo; solo añade contención.
- En este benchmark se usa **un solo hilo** (99 % CPU), por lo que el GIL no se "sufre" directamente, pero sí explica por qué **no se puede paralelizar el bucle con `threading`**.
- Alternativas para paralelizar: `multiprocessing` (procesos separados), extensiones C que liberen el GIL (NumPy), o la build *free-threaded* de CPython 3.13+ (experimental, no es la build estándar).

## 6. Archivos
- `benchmark_matrices.py` — implementación CPython pura y medición.
- `Dockerfile` — imagen reproducible `python:3.12-slim` + `time`.
- `.gitignore` / `.dockerignore`.
- `README_PYTHON.md` — este documento.

## 7. Conclusión para la tabla del equipo

| Lenguaje | Tiempo promedio (ms) | Memoria pico real (MB) | Checksum |
|---|---:|---:|---:|
| **Python (CPython 3.12.2, Windows nativo, fila del informe)** | **12,709.750** | **75.145** | 88209.000000 |
| Python (CPython 3.12.16, Docker/WSL2, referencia de Paola) | 18,252.247 | 71.355 | 88209.000000 |
| Rust (misma máquina, fila del informe) | 39.614 | 8.240 (teórica) | 88209.000000 |
| Rust (referencia previa del repositorio) | 38.401 | 8.240 (teórica) | 88209.000000 |

**Lectura:** Python prioriza legibilidad y productividad, pero paga un costo alto en cómputo intensivo por la VM, el tipado dinámico y el GIL. Rust/Mojo priorizan rendimiento y control de memoria. Esa es exactamente la tensión que el informe debe analizar en la Actividad II.
