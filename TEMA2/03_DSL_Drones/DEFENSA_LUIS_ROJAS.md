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
"Para comparar los lenguajes R, Python, Rust y Mojo usamos el **mismo algoritmo** de procesamiento intensivo: multiplicación de matrices cuadradas densas `C = A * B`, con complejidad **O(n^3)**.  
Fijamos parámetros comunes: matriz de `512 x 512` en `Float64`, 1 corrida de calentamiento y 5 repeticiones medidas. El programa reporta **tiempo promedio, mínimo y máximo en milisegundos** y una **memoria pico estimada en MB** calculada como `3 * n * n * 8 bytes` (tres matrices: A, B y C).  
Además calculo un `checksum` para evitar que el compilador elimine el cómputo por optimización.

Los resultados reales, medidos en contenedor Docker sobre WSL2 con 12 vCPU, fueron: para la **fila oficial con `fn`** (Mojo 24.3), **43.7 ms de promedio** (mínimo 40.8 ms, máximo 53.9 ms) y **14.2 MB de memoria pico real** según `Maximum resident set size`. La variante de compatibilidad con `def` (Mojo 1.2) dio 49.8 ms y 16.4 MB. La estimación estructural de las tres matrices es 6.0 MiB; la diferencia es el runtime y el allocator."

**Qué mostrar en pantalla:** `benchmark_matriz.mojo` (cabecera y función `ejecutar_benchmark`) y la tabla de resultados del `README_MOJO.md`.

---

## 2:15 – 5:15 | Por qué Mojo: arquitectura MLIR + LLVM y diferencia con Python (núcleo técnico)

### 2:15 – 3:15 | Modelo de compilación
"Mojo se compila mediante una cadena moderna: el código fuente pasa por el frontend de Mojo a una representación intermedia multinivel llamada **MLIR** (Multi-Level Intermediate Representation) y luego baja a **LLVM**, que genera **código máquina nativo** para la plataforma.  
Esto es clave: el bucle O(n^3) se convierte en instrucciones nativas optimizadas (inlining, vectorización, desenrollado), no en bytecode interpretado."

### 3:15 – 4:15 | `fn` vs `def`, tipado y memoria (léxico/sintaxis)
"Para cumplir el requisito de la asignación, la **implementación oficial es la variante con `fn`**, compilada y ejecutada con **Mojo 24.3.0**: 43.7 ms y 14.2 MB. Usé `fn` (función estricta), una `struct ResultadoBenchmark` (tipo por valor, eficiente), tipos estáticos `Int`/`Float64` y `inout` para el préstamo mutable; el bucle O(n^3) se compila vía **MLIR + LLVM**.  
Ahora, un punto de evolución: en el toolchain actual, Mojo 1.2, `fn` fue unificado en `def` y el compilador rechaza `fn` con el mensaje *“'fn' has been removed; use 'def' instead”*. Por eso también dejé `benchmark_matriz.mojo`, una variante de compatibilidad con `def` **y tipos estáticos obligatorios**, que rinde 49.8 ms. En 1.2 los préstamos pasaron a `imm`/`mut` y el constructor de `struct` usa `out self`. La indentación significativa mantiene una morfología familiar para quien viene de Python, pero con semántica de lenguaje de sistemas."

### 4:15 – 5:15 | Eliminación del GIL frente a Python
"Python (CPython) ejecuta bytecode sobre una VM y posee el **GIL (Global Interpreter Lock)**: un cerrojo global que impide ejecutar bytecode Python en varios hilos a la vez dentro del mismo proceso. Para cargas CPU-bound esto limita el paralelismo real.  
Mojo, al compilar a nativo y no depender del modelo de runtime de CPython, **no impone ese GIL**: el mismo algoritmo puede escalar a paralelismo real de CPU (hilos/SIMD) cuando se explota. En la práctica, para nuestro benchmark esto se traduce en menor sobrecarga por iteración y tiempos mucho más cercanos a Rust/C que a Python puro."

**Frase de cierre del bloque:** "Mojo combina ergonomía tipo Python con rendimiento de sistemas gracias a MLIR+LLVM y ausencia de GIL."

---

## 5:15 – 6:00 | Reproducibilidad (comandos)
"Para reproducirlo sin instalar nada, dejé un `Dockerfile`:
```bash
cd TEMA2/02_Benchmarking/Mojo

# Fila oficial con fn (Mojo 24.3)
docker build -f Dockerfile.legacy -t parsecore-mojo-legacy .
docker run --rm parsecore-mojo-legacy
docker run --rm parsecore-mojo-legacy /usr/bin/time -v ./benchmark_legacy

# Variante actual con def (Mojo 1.2)
docker build -t parsecore-mojo .
docker run --rm parsecore-mojo
docker run --rm parsecore-mojo /usr/bin/time -v ./benchmark_matriz
```
Y en WSL2/Ubuntu con Mojo 1.x instalado:
```bash
mojo build benchmark_matriz.mojo -o benchmark_matriz
./benchmark_matriz
/usr/bin/time -v ./benchmark_matriz     # memoria pico real (Max RSS)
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
"En resumen: aporté un benchmark O(n^3) en Mojo que aprovecha tipado estático y compilación **MLIR+LLVM** para obtener rendimiento nativo sin el **GIL** de Python, con métricas reproducibles: **43.7 ms de promedio y 14.2 MB de memoria pico** en la variante oficial con `fn` (Mojo 24.3), y 49.8 ms / 16.4 MB en la variante de compatibilidad con `def` (Mojo 1.2). Además, un Escenario B de DSL que garantiza chequeo pre-vuelo, entrega con monitoreo de batería y un plan alternativo que nunca deja motores armados.  
Gracias. Quedo atento a preguntas."

---

## Preguntas probables (respuestas cortas)
- **¿Por qué O(n^3) y no otro algoritmo?** Porque es CPU-bound, determinista y fácil de implementar igual en los 4 lenguajes, lo que hace justa la comparación.
- **¿La memoria reportada es real?** El programa reporta estimación teórica (3 matrices); la real se confirma con `/usr/bin/time -v` (Max RSS) en WSL2.
- **¿Qué aporta MLIR frente a ir directo a LLVM?** MLIR permite optimizaciones en múltiples niveles (dominio/tensor/bucle) antes de bajar a LLVM, lo que facilita vectorización y transformaciones de alto nivel.
- **¿Mojo reemplaza a Python?** No; lo complementa. Mantiene sintaxis familiar pero permite escribir el núcleo crítico con semántica de sistemas.
- **¿Qué pasa si falla el sensor en el DSL?** El diseño lo contempla: ante lectura inválida/condición insegura se toma la rama de contingencia y se fuerza estado seguro (aterrizar/desarmado).
- **¿Por qué hay una versión con `def`?** Porque Mojo 1.x eliminó `fn` y unificó todo en `def`; el compilador actual rechaza `fn`. La **fila oficial** del informe usa `fn` sobre Mojo 24.3 (43.7 ms / 14.2 MB); la versión con `def` es una actualización de compatibilidad (49.8 ms / 16.4 MB) que mantiene el tipado estricto.
- **¿Por qué usaste `unsafe_ptr`?** Porque el acceso indexado a `List` en Mojo 1.2 conserva chequeos de límites y el bucle bajaba a ~232 ms. Con `unsafe_ptr` + `unsafe_offset` + `@always_inline` bajó a ~49.8 ms; los índices están garantizados por `n`, así que el acceso es seguro en este contexto.
- **¿El benchmark usa varios hilos?** No; es single-thread (99 % CPU) para comparar el mismo algoritmo en igualdad de condiciones con R/Python/Rust. La ausencia de GIL es una propiedad del modelo de ejecución, no algo que este benchmark necesite para medir.

## Checklist antes de grabar
- [ ] Rostro visible, audio claro, fondo neutro.
- [ ] Tener abierto: `benchmark_matriz.mojo`, `benchmark_matriz_legacy_fn.mojo`, `README_MOJO.md`, `escenario_b_entrega.dsl`, `especificacion_dsl.md`.
- [ ] Cronometrar: 9:00–9:30.
- [ ] Mostrar una ejecución real de `docker run --rm parsecore-mojo` (o captura) y la tabla de resultados.
- [ ] Si preguntan por `fn`: explicar la evolución `fn` → `def` en Mojo 1.x y señalar la variante legacy probada en 24.3.
- [ ] Mencionar nombre, equipo ("ParseCore") y asignatura al inicio.
