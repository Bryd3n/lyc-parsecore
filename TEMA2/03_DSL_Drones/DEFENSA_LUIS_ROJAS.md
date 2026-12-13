# Guion de Defensa Individual (máx. 10 min) — Luis Rojas
## Equipo ParseCore | UNEG 2026-II | Lenguajes y Compiladores
**Tema a defender:** Mojo (Actividad II) + Escenario B del DSL de Drones (Actividad III)  
**Duración objetivo:** 9:30 (margen de 30 s)

---

## 0:00 – 0:45 | Apertura (rostro visible)
"Buenos días/tardes. Mi nombre es Luis Rojas, integrante del equipo ParseCore — *Estructurando la sintaxis, optimizando la ejecución*. En esta defensa presento mi aporte a la Asignación II: la implementación y análisis del benchmark en **Mojo** y el diseño del **Escenario Operativo B** de nuestro DSL para control de drones."

**Tip:** mirar a cámara, decir nombre y rol con claridad.

---

## 0:45 – 2:15 | Contexto del benchmark (Actividad II)
"Para comparar los lenguajes R, Python, Rust y Mojo usamos el **mismo algoritmo** de procesamiento intensivo: multiplicación de matrices cuadradas densas `C = A * B`, con complejidad **O(N^3)**.  
Fijamos el **protocolo común del equipo**: matrices de `600 x 600` en `Float64`, inicialización determinista `A[i,j] = ((i*1 + j) % 100) * 0.01` y `B[i,j] = ((i*2 + j) % 100) * 0.01`, orden `i-k-j` y **3 repeticiones medidas**. El programa reporta **tiempo promedio, mínimo y máximo en milisegundos**, la memoria base de las tres matrices (`3 * N * N * 8 bytes = 8.240 MB`) y un `checksum` —la traza `ΣC[i,i]`— para evitar que el compilador elimine el cómputo por optimización.

Para Mojo usé **Mojo 1.2.0** a `N=600` y obtuve **70,222 / 66,153 / 65,182 ms**, con un **promedio de 67,186 ms**, un pico de **19,04 MB (Max RSS)** y checksum `88209.00000000003`, equivalente al de Rust y Python dentro del error de punto flotante. La corrida se ejecutó en un *runner* `ubuntu-latest` de GitHub Actions, porque `pixi.toml` solo declara `linux-64`/`osx-arm64`.  
Antes había medido una versión histórica con `fn` a `n=512` (Mojo 24.3, 43,7 ms); esa cifra **no es comparable** con `N=600` y la presento solo como antecedente del lenguaje."

**Qué mostrar en pantalla:** `benchmark_n600.mojo` (cabecera y bucle `i-k-j`) y la tabla de resultados de `README_MOJO_N600.md`.

---

## 2:15 – 5:15 | Por qué Mojo: arquitectura MLIR + LLVM y diferencia con Python (núcleo técnico)

### 2:15 – 3:15 | Modelo de compilación
"Mojo se compila mediante una cadena moderna: el código fuente pasa por el frontend de Mojo a una representación intermedia multinivel llamada **MLIR** (Multi-Level Intermediate Representation) y luego baja a **LLVM**, que genera **código máquina nativo** para la plataforma.  
Esto es clave: el bucle O(n^3) se convierte en instrucciones nativas optimizadas (inlining, vectorización, desenrollado), no en bytecode interpretado."

### 3:15 – 4:15 | `fn` vs `def`, tipado y memoria (léxico/sintaxis)
"Mi variante histórica con `fn` se compiló y ejecutó con **Mojo 24.3.0** sobre `n=512`. En el toolchain actual, **Mojo 1.2**, `fn` fue unificado en `def` y el compilador rechaza `fn` con el mensaje *“'fn' has been removed; use 'def' instead”*. Por eso el benchmark canónico `benchmark_n600.mojo` usa `def` **con tipos estáticos obligatorios**, `struct ResultadoBenchmark` como tipo por valor y préstamos `imm`/`mut`; el constructor de `struct` usa `out self`. La indentación significativa mantiene una morfología familiar para quien viene de Python, pero con semántica de lenguaje de sistemas."

### 4:15 – 5:15 | Eliminación del GIL frente a Python
"Python (CPython) ejecuta bytecode sobre una VM y posee el **GIL (Global Interpreter Lock)**: un cerrojo global que impide ejecutar bytecode Python en varios hilos a la vez dentro del mismo proceso. Para cargas CPU-bound esto limita el paralelismo real.  
Mojo, al compilar a nativo y no depender del modelo de runtime de CPython, **no impone ese GIL**: el mismo algoritmo puede escalar a paralelismo real de CPU (hilos/SIMD) cuando se explota. En la práctica, para nuestro benchmark esto se traduce en menor sobrecarga por iteración y tiempos mucho más cercanos a Rust/C que a Python puro."

**Frase de cierre del bloque:** "Mojo combina ergonomía tipo Python con rendimiento de sistemas gracias a MLIR+LLVM y ausencia de GIL."

---

## 5:15 – 6:00 | Reproducibilidad (comandos)
"El benchmark canónico se reproduce con `pixi`, que fija Mojo 1.2:
```bash
cd TEMA2/02_Benchmarking/Mojo
pixi run build
/usr/bin/time -v ./benchmark_n600
# o directamente: pixi run benchmark
```
Además dejé un `Dockerfile` y la variante histórica `benchmark_matriz_legacy_fn.mojo` para Mojo 24.3:
```bash
docker build -f Dockerfile.legacy -t parsecore-mojo-legacy .
docker run --rm parsecore-mojo-legacy /usr/bin/time -v ./benchmark_legacy
```
Así Brayan puede reproducir el tiempo promedio y la memoria pico para la tabla comparativa del informe."

---

## 6:00 – 8:45 | Escenario B del DSL de Drones (Actividad III)

### 6:00 – 6:45 | Diseño del DSL (léxico/sintaxis)
"Diseñé el Escenario B sobre un DSL imperativo en español. Léxico: identificadores, enteros/reales, cadenas y comentarios `#`. Palabras clave de control: `mision/fin_mision`, `si/entonces/sino_si/sino/fin_si`, `mientras/hacer/fin_mientras`.  
Comandos del dominio: `armar_motores`, `despegar`, `aterrizar_seguro`, `mover_a`, `activar_retorno_base`, `liberar_carga`. Sensores: `leer_bateria()`, `leer_altitud()`, `distancia_obstaculo()`."

**Qué mostrar:** `especificacion_dsl.md` (tabla de tokens/EBNF) y el archivo `.dsl`.

### 6:45 – 8:00 | Flujo lógico-sintáctico del Escenario B
"El programa `Entrega_Paquete_Escenario_B` hace tres cosas:

1. **Chequeo de condiciones iniciales (pre-vuelo):** lee batería, altitud y obstáculo. Solo pone `condiciones_ok = verdadero` si la batería >= 40%, el dron está en tierra (altitud <= 1 m) y no hay obstáculo cercano (> 2 m).  
2. **Misión nominal:** arma motores, despega a altitud de crucero, entra en un `mientras` que vigila que la batería no sea crítica (< 18%). Se mueve a `(destino_x, destino_y, altitud_objetivo)`, libera la carga, espera 1 s y activa retorno a base. Si la batería cae a crítica, interrumpe y retorna. Al final **siempre** llama a `aterrizar_seguro()`.  
3. **Plan alternativo seguro:** si el pre-vuelo falla, **no se arman motores**. Se registra la causa, se notifica al operador y se verifica defensivamente que el dron esté en tierra; si no lo estuviera, se ejecuta `aterrizar_seguro()`. En ningún camino quedan motores armados."

**Qué mostrar:** recorrer el `.dsl` señalando los bloques `si`, `mientras` y el cierre seguro.

### 8:00 – 8:45 | Por qué es sintácticamente seguro
"La seguridad no es solo operativa, también sintáctica: la estructura `si/sino/fin_si` obliga a cubrir el caso alternativo; el `mientras` condiciona la misión a la batería; y cada rama termina en un estado seguro explícito. Esto hace que el comportamiento sea verificable por lectura y, a futuro, validable por un analizador sintáctico/semántico."

---

## 8:45 – 9:30 | Cierre
"En resumen: aporté un benchmark O(N^3) en Mojo que aprovecha tipado estático y compilación **MLIR+LLVM** para obtener rendimiento nativo sin el **GIL** de Python. Con el protocolo común `N=600` y **Mojo 1.2.0** obtuve **67,186 ms de promedio** y **19,04 MB de pico**, con checksum equivalente al de Rust y Python. Además, un Escenario B de DSL que garantiza chequeo pre-vuelo, entrega con monitoreo de batería y un plan alternativo que nunca deja motores armados.  
Gracias. Quedo atento a preguntas."

---

## Preguntas probables (respuestas cortas)
- **¿Por qué O(n^3) y no otro algoritmo?** Porque es CPU-bound, determinista y fácil de implementar igual en los 4 lenguajes, lo que hace justa la comparación.
- **¿La memoria reportada es real?** El programa reporta estimación teórica (3 matrices); la real se confirma con `/usr/bin/time -v` (Max RSS) en WSL2.
- **¿Qué aporta MLIR frente a ir directo a LLVM?** MLIR permite optimizaciones en múltiples niveles (dominio/tensor/bucle) antes de bajar a LLVM, lo que facilita vectorización y transformaciones de alto nivel.
- **¿Mojo reemplaza a Python?** No; lo complementa. Mantiene sintaxis familiar pero permite escribir el núcleo crítico con semántica de sistemas.
- **¿Qué pasa si falla el sensor en el DSL?** El diseño lo contempla: ante lectura inválida/condición insegura se toma la rama de contingencia y se fuerza estado seguro (aterrizar/desarmado).
- **¿Por qué hay una versión con `def`?** Porque Mojo 1.x eliminó `fn` y unificó todo en `def`; el compilador actual rechaza `fn`. El benchmark **canónico** del informe es `benchmark_n600.mojo` con Mojo 1.2.0 a `N=600` (67,186 ms / 19,04 MB); la versión con `fn` es histórica (`n=512`, Mojo 24.3) y no es comparable.
- **¿Por qué usaste `unsafe_ptr`?** Porque el acceso indexado a `List` en Mojo 1.2 conserva chequeos de límites y el bucle bajaba a ~232 ms. Con `unsafe_ptr` + `unsafe_offset` + `@always_inline` bajó a ~67 ms a `N=600`; los índices están garantizados por `n`, así que el acceso es seguro en este contexto.
- **¿El benchmark usa varios hilos?** No; es single-thread (99 % CPU) para comparar el mismo algoritmo en igualdad de condiciones con R/Python/Rust. La ausencia de GIL es una propiedad del modelo de ejecución, no algo que este benchmark necesite para medir.

## Checklist antes de grabar
- [ ] Rostro visible, audio claro, fondo neutro.
- [ ] Tener abierto: `benchmark_n600.mojo`, `README_MOJO_N600.md`, `escenario_b_entrega.dsl`, `especificacion_dsl.md`.
- [ ] Cronometrar: 9:00–9:30.
- [ ] Mostrar una ejecución real o captura de `pixi run benchmark` y la tabla de resultados de `N=600`.
- [ ] Si preguntan por `fn`: explicar la evolución `fn` → `def` en Mojo 1.x y aclarar que `n=512` es histórico.
- [ ] Mencionar nombre, equipo ("ParseCore") y asignatura al inicio.
