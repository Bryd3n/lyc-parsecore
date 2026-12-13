# Actividad II — Benchmark en Mojo (Luis Rojas / ParseCore)

> **Nota de vigencia (11/12/2026):** este documento conserva la **medición histórica con $n=512$** (Mojo 24.3.0 con `fn`, 43,7 ms). La **fila canónica** del informe usa el protocolo común del equipo a **$N=600$** con **Mojo 1.2.0** y se documenta en [`README_MOJO_N600.md`](README_MOJO_N600.md) (promedio **67,186 ms**). Las cifras de $n=512$ y $N=600$ **no son comparables** entre sí.

## 1. Algoritmo implementado
- **Problema:** multiplicación de matrices cuadradas densas `C = A * B`.
- **Complejidad:** O(n^3), adecuada como carga de procesamiento intensivo para comparar lenguajes.
- **Tamaño por defecto:** `n = 512` (3 matrices de 512×512 `Float64`).
- **Repeticiones:** 1 corrida de calentamiento (no medida) + 5 repeticiones medidas.
- **Métricas que reporta el programa:**
  - Tiempo promedio / mínimo / máximo (ms).
  - Memoria pico **estimada** por las estructuras principales: `3 * n * n * 8 bytes` = **6.0 MiB**.
  - `checksum` de control para evitar que el optimizador elimine el cálculo.

## 2. Versiones probadas y resultados reales

Medición realizada en contenedor Docker (Ubuntu 24.04) sobre WSL2:
**12 vCPU, ~3.95 GB RAM, kernel 6.18**. El benchmark es de un solo hilo (99 % CPU), para que la comparación con R/Python/Rust sea justa.

| Implementación | Compilador | Promedio | Mínimo | Máximo | Memoria pico real |
|---|---|---:|---:|---:|---:|
| `benchmark_matriz_legacy_fn.mojo` (con `fn`, **fila histórica (N=512)**) | **Mojo 24.3.0** (`9882e19d`) | **43.7 ms** | 40.8 ms | 53.9 ms | **14.2 MB** (Max RSS) |
| `benchmark_matriz.mojo` (actual, compatibilidad) | **Mojo 1.2.0** (`2016d0cd`) | 49.8 ms | 45.1 ms | 63.9 ms | 16.4 MB (Max RSS) |

- `checksum` estable en todas las corridas: `3155171.475456034`.
- Cada promedio de la tabla promedia varias ejecuciones completas del programa (cada una ya promedia 5 repeticiones internas). Los mínimos/máximos son los observados entre ejecuciones.
- **Memoria pico real** = `Maximum resident set size` de `/usr/bin/time -v`, convertido de KB a MB con **1 MB = 1024 KB** (igual que la estimación del programa). La estimación de 6.0 MB solo cuenta las 3 matrices; el Max RSS incluye runtime, stack, allocator y código.
- Los valores dependen del hardware; para el informe oficial deben tomarse en la misma máquina para los 4 lenguajes.

> **Fila histórica:** la variante con `fn` (Mojo 24.3, N=512) es la que cumplía literalmente el requisito original de la asignación. La fila canónica del informe actual usa `benchmark_n600.mojo` con Mojo 1.2.0 (ver [`README_MOJO_N600.md`](README_MOJO_N600.md)). La variante con `def` (Mojo 1.2) se incluye porque el toolchain vigente ya no acepta `fn`.

### ¿Por qué hay dos versiones (`fn` y `def`)?
- **Mojo 24.3** (2024) todavía aceptaba `fn`; esa variante está en `benchmark_matriz_legacy_fn.mojo`, **fue compilada y ejecutada** con `mojo 24.3.0` y es la **fila histórica (N=512)** del informe (43.7 ms / 14.2 MB).
- A partir de **Mojo 1.x**, `fn` fue unificado en `def`; el compilador actual responde: *“'fn' has been removed; use 'def' instead”*. La variante `benchmark_matriz.mojo` reproduce el mismo algoritmo en el toolchain vigente con `def` **y tipos estáticos obligatorios** (el espíritu estricto de `fn` se mantiene).
- En la versión 1.2 también cambiaron los préstamos: `read` → `imm`, y el constructor de `struct` usa `out self`.

### ¿Por qué la versión 1.2 usa punteros en el bucle caliente?
Con `List[Float64]` indexado directamente, Mojo 1.2 conserva chequeos de límites y el bucle bajó a ~232 ms. Al usar `unsafe_ptr()` + `unsafe_offset` + `@always_inline`, el tiempo bajó a ~49.8 ms. Los índices están garantizados por construcción (`i, j, k < n`), por lo que el acceso inseguro es seguro en este contexto. En Mojo 24.3 (variante `fn`) el acceso indexado a `List` ya se optimiza bien y no fue necesario.

## 3. Archivos
- `benchmark_matriz_legacy_fn.mojo` — variante con `fn` (Mojo 24.3, **fila histórica (N=512)**, probada).
- `benchmark_matriz.mojo` — implementación de compatibilidad con el toolchain actual (Mojo 1.2+, probada).
- `Dockerfile.legacy` — imagen reproducible para la variante `fn` (Mojo 24.3).
- `Dockerfile` — imagen reproducible para la variante actual (Mojo 1.2 vía pixi).
- `.gitignore` / `.dockerignore` — evitan subir binarios y entornos locales.
- `README_MOJO.md` — este documento.

## 4. Reproducción con Docker (recomendada, sin instalar Mojo)

```bash
cd TEMA2/02_Benchmarking/Mojo

# --- Variante histórica con fn (Mojo 24.3, N=512) ---
docker build -f Dockerfile.legacy -t parsecore-mojo-legacy .
docker run --rm parsecore-mojo-legacy
docker run --rm parsecore-mojo-legacy /usr/bin/time -v ./benchmark_legacy

# --- Variante actual con def (Mojo 1.2) ---
docker build -t parsecore-mojo .
docker run --rm parsecore-mojo
docker run --rm parsecore-mojo /usr/bin/time -v ./benchmark_matriz
# Buscar: "Maximum resident set size (kbytes)"  -> MB = kbytes / 1024
```

Salida esperada (aprox.):
```
# Variante histórica con fn (Mojo 24.3, N=512)
Tiempo promedio (ms): 43.7
Tiempo mínimo (ms):   40.8
Tiempo máximo (ms):   53.9
Memoria pico estimada (MB): 6.0
Checksum (control): 3155171.475456034

# Variante actual con def (Mojo 1.2)
Tiempo promedio (ms): 49.8
Tiempo mínimo (ms):   45.1
Tiempo máximo (ms):   63.9
Memoria pico estimada (MB): 6.0
Checksum (control): 3155171.475456034
```

## 5. Reproducción en WSL2/Ubuntu con Mojo instalado

```bash
mojo --version
cd TEMA2/02_Benchmarking/Mojo

# Variante actual (Mojo 1.x): ejecución directa
mojo run benchmark_matriz.mojo

# Compilación nativa + ejecución
mojo build benchmark_matriz.mojo -o benchmark_matriz
./benchmark_matriz

# Memoria pico real
/usr/bin/time -v ./benchmark_matriz
```

> La variante con `fn` requiere **Mojo 24.3** (el `fn` ya no existe en Mojo 1.x). Para esa fila usa `Dockerfile.legacy`, que fija la versión histórica y evita conflictos con el toolchain actual.

Si no tienes Mojo, la vía más simple es instalar **pixi** y crear un entorno con el canal oficial de Modular:

```bash
curl -fsSL https://pixi.sh/install.sh | bash
pixi init parsecore -c https://conda.modular.com/max -c conda-forge
cd parsecore
pixi add mojo
pixi run mojo --version
```

## 6. Características léxicas y sintácticas de Mojo (resumen para el informe)

### Léxico / morfología
- **Palabras clave tipadas:** `def`, `struct`, `var`, `for`, `while`, `if`, `return`.
- **Tipado estático explícito:** `Int`, `Float64`, `Bool`, etc. (errores detectados en compilación).
- **Identificadores y literales** estilo Python; separadores numéricos (`1_000_000`).
- **Indentación significativa:** los bloques se delimitan por sangría.
- **Comentarios:** `#` de una línea y docstrings `""" ... """`.

### Sintaxis / estructura
- **`def` vs `fn`:** en Mojo ≤24.x, `fn` era la función estricta y `def` la dinámica compatible con Python. Desde Mojo 1.x, `fn` se eliminó y `def` asume el rol estricto cuando se anotan los tipos.
- **`struct` vs `class`:** `struct` es de valor, eficiente y apilable; ideal para datos de alto rendimiento (aquí, `ResultadoBenchmark`). Su constructor usa `out self` en 1.2.
- **Propiedad de memoria:** `imm` (solo lectura, antes `read`), `mut` (mutación, antes `inout`) y transferencia `owned`/`^`. Seguridad y rendimiento sin recolector de basura.
- **Compilación nativa:** Mojo baja a código máquina mediante **MLIR + LLVM**; por defecto `mojo build` usa `-O3`.
- **Sin GIL:** a diferencia de CPython, el modelo de ejecución de Mojo no impone el *Global Interpreter Lock*, lo que habilita paralelismo real de CPU en cargas intensivas. (El benchmark de la tabla es single-thread para comparar el mismo algoritmo en igualdad de condiciones).
- **Interoperabilidad:** sintaxis familiar para usuarios de Python, pero con semántica de sistemas al usar `struct` y tipos estáticos.

## 7. Cómo encaja en la comparación del equipo (R / Python / Rust / Mojo)
- **Python (baseline):** mismo algoritmo, pero CPython interpreta bytecode y tiene GIL.
- **Mojo:** misma forma legible, pero compilación nativa MLIR/LLVM y tipado estático eliminan la sobrecarga del intérprete.
- **Rust:** control de memoria por ownership/borrow checker; objetivo similar, sintaxis más estricta.
- **R:** orientado a estadística; los bucles puros suelen ser lentos salvo vectorización/C.

## 8. Tabla comparativa del equipo (protocolo común N=600)

La comparación oficial del informe usa $N=600$ y el protocolo común. Las filas de Mojo corresponden a [`README_MOJO_N600.md`](README_MOJO_N600.md); las de R, Python y Rust a la medición homogénea en Intel Core i3-4130 (ver `TEMA2/02_Benchmarking/README.md`).

| Lenguaje | Tiempo prom. (ms) | Memoria (MB) | Observación |
|---|---:|---:|---|
| **Rust 1.100.1** | **116.251** | **8.240** (teórica) | i3-4130, LLVM `--release`, `N=600` |
| **GNU R 4.6.2** | **42,246.667** | **58.800** (heap R) | i3-4130, `cmpfun` + JIT, `N=600` |
| **Python 3.14.5** | **43,918.816** | **73.820** (PeakWorkingSet) | i3-4130, CPython puro, `N=600` |
| **Mojo 1.2.0** | **67.186** | **19.04** (Max RSS) | GitHub Actions `ubuntu-latest`, `N=600` |

> Mojo no se ejecutó en la misma máquina que R/Python/Rust: su fila es una **validación independiente** del protocolo y del checksum (`88209.00000000003`). La medición histórica de Mojo con `fn` a $n=512$ (43,7 ms) **no** entra en esta tabla.
