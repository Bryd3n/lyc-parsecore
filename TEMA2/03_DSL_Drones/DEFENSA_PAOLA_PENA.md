# Guion de Defensa Individual (máx. 10 min) — Paola Peña
## Equipo ParseCore | UNEG 2026-II | Lenguajes y Compiladores
**Tema a defender:** Python/CPython (Actividad II) + gramática EBNF del DSL de drones y cierre APA (Actividad III)

**Duración objetivo:** 9:30 (margen de 30 s)

---

## 0:00 – 0:45 | Apertura (rostro visible)
"Buenos días/tardes. Mi nombre es Paola Peña, integrante del equipo ParseCore — *Estructurando la sintaxis, optimizando la ejecución*. En esta defensa presento mi aporte a la Asignación II: el benchmark en **Python/CPython**, la validación de la **gramática EBNF del DSL de drones** y la revisión de **Normas APA 7ma**."

---

## 0:45 – 2:15 | Contexto y resultados del benchmark (Actividad II)
"Usamos el mismo algoritmo acordado por el equipo: **multiplicación de matrices densas 600×600 en `f64`**, con **216 millones de operaciones** O(N³), **3 repeticiones**, inicialización con las fórmulas acordadas y **checksum = traza de C**. Implementé **CPython puro**, sin NumPy, usando solo listas y bucles nativos, para que se vea el costo real del intérprete.

Resultados **homogéneos en la máquina de validación** (Intel Core i3-4130, 8 GB RAM, Windows 10, CPython 3.14.5):
- **Tiempo promedio: 43,918.816 ms** (43.794,533 / 44.465,115 / 43.496,800 ms).
- **Memoria pico real: 73.820 MB** (PeakWorkingSet; 8.240 MB de buffers teóricos).
- **Checksum: 88209.000000**, idéntico al de Rust y R.

En la **máquina de referencia i5-13420H** (CPython 3.12.2) el promedio fue **12,709.750 ms** y el pico **75.145 MB**. La comparación honesta es: en la i3, **Python es ≈1,04× el tiempo de R** (solo ~4 % más lento) y **Rust es ≈377,8× más rápido que Python**; en la i5, **Rust es ≈321× más rápido que Python**. La cifra histórica de 18.252 ms (Docker/WSL2, CPython 3.12.16, `--cpus=1`) se conserva solo como verificación cruzada."

**Qué mostrar:** `benchmark_matrices.py`, la tabla de `README_PYTHON.md` y la salida de la ejecución en la i3.

---

## 2:15 – 4:15 | CPython: del texto al bytecode (léxico/sintaxis)

### 2:15 – 3:15 | Tokenización e indentación significativa
"CPython primero **tokeniza** el fuente. El tokenizador produce tokens como `NAME`, `NUMBER`, `STRING`, `OP`, `NEWLINE`, `COMMENT`, y dos tokens especiales: **`INDENT`** y **`DEDENT`**.
La indentación es significativa: cuando aumenta la sangría se emite `INDENT`; cuando disminuye, uno o más `DEDENT`. Por eso Python delimita bloques con dos puntos y sangría, no con llaves. Mezclar tabs y espacios de forma inconsistente produce `TabError`.
En el DSL de drones, en cambio, la indentación es solo convencional: los bloques se cierran con `fin_si`, `fin_mientras` y `fin_mision`. Esa diferencia léxica es clave para la comparación morfológica."

**Qué mostrar:** un ejemplo de `dis` o el código con la sangría del bucle.

### 3:15 – 4:15 | AST, bytecode y tipado dinámico
"Después del lexer, CPython construye un **AST**, lo compila a **bytecode** y lo ejecuta en su **VM** (`ceval.c`). No genera código máquina nativo como Rust o Mojo: cada iteración del bucle pasa por despacho de bytecode y chequeos dinámicos.
Además, el **tipado es dinámico**: las variables no declaran tipo; el objeto en ejecución lleva su tipo. Eso da flexibilidad y legibilidad, pero impide optimizaciones estáticas profundas. En nuestro benchmark, los `float` son objetos (`PyFloatObject`), no `double` crudos, y eso también explica el consumo de memoria: 73.8 MB reales en la i3 (75.1 MB en la i5) frente a 8.24 MB teóricos de los tres buffers."

---

## 4:15 – 6:00 | El GIL y la comparación con Rust

"El **GIL (Global Interpreter Lock)** es un cerrojo global que permite que **un solo hilo ejecute bytecode Python a la vez** dentro del proceso. Para cómputo CPU-bound, lanzar varios hilos con `threading` no acelera el cálculo: solo añade contención. En este benchmark usé un solo hilo (99 % CPU), así que el GIL no se sufre directamente, pero sí explica por qué **no se puede paralelizar el bucle con hilos**.

¿Por qué Python es ~378 veces más lento que Rust en la i3 (y ~321 veces en la i5)? Tres capas:
1. **Intérprete:** cada operación se traduce a bytecode y se despacha en la VM.
2. **Tipado dinámico:** hay que verificar tipos y resolver nombres en ejecución.
3. **Objetos:** cada `float` es un objeto con overhead, no un `f64` contiguo.

Rust compila a nativo con LLVM y usa `Vec<f64>` contiguo; Mojo hace algo similar vía MLIR+LLVM. Python prioriza productividad y legibilidad; Rust/Mojo priorizan rendimiento y control. Esa es la tensión central de la Actividad II.

**Alternativas para paralelizar Python:** `multiprocessing` (procesos separados), extensiones C que liberen el GIL (NumPy) o la build *free-threaded* de CPython 3.13+, que es experimental y no es la estándar."

---

## 6:00 – 8:30 | Gramática EBNF del DSL de drones (Actividad III)

### 6:00 – 6:45 | Tokens y reglas
"El DSL tiene un alfabeto en español y tokens claros: `PALABRA_CLAVE`, `IDENTIFICADOR`, `NUMERO_ENTERO`, `NUMERO_REAL`, `CADENA`, `BOOLEANO`, `OPERADOR`, `OPERADOR_LOGICO` y `DELIMITADOR`.
Las palabras clave obligatorias están todas: `armar_motores`, `despegar`, `aterrizar_seguro`, `mover_a`, `leer_altitud`, `leer_bateria`, `distancia_obstaculo`, `activar_retorno_base`, `liberar_carga`, más `si/entonces/sino_si/sino/fin_si` y `mientras/hacer/fin_mientras`."

### 6:45 – 7:45 | EBNF: cómo se lee
"La gramática está en EBNF: `{ ... }` significa repetición, `[ ... ]` opcional y `|` alternativa. Las reglas principales son:
```ebnf
programa    = "mision" cadena bloque "fin_mision" ;
condicional = "si" condicion "entonces" bloque
              { "sino_si" condicion "entonces" bloque }
              [ "sino" bloque ] "fin_si" ;
bucle       = "mientras" condicion "hacer" bloque "fin_mientras" ;
condicion   = disyuncion ;
disyuncion  = conjuncion { "o" conjuncion } ;
conjuncion  = negacion { "y" negacion } ;
negacion    = [ "no" ] comparacion ;
comparacion = expresion comparador expresion | booleano ;
```
Así, `si distancia_obstaculo() < 3.5 entonces` se deriva como: `si` + condición (comparación entre un sensor y un real) + `entonces` + bloque + `fin_si`."

### 7:45 – 8:30 | Validación con los dos escenarios
"Corregí un detalle importante: `verdadero` y `falso` debían ser derivables como expresión para permitir `condiciones_ok = falso` y `mientras ... == falso`. Añadí `booleano` a `primario` y `comparacion`, y también el menos unario para coordenadas negativas.
Luego escribí `validar_gramatica.py`, un lexer + parser recursivo descendente que aplica esta EBNF. Validé los dos escenarios:
- **Escenario A:** evasión de obstáculos a menos de 3.5 m, batería crítica < 18 %, `sino_si`, límite de pasos y aterrizaje seguro.
- **Escenario B:** entrega en `(destino_x, destino_y, altitud_objetivo)`, `liberar_carga()`, retorno y plan alternativo sin armar motores.

Ambos pasan: `Todos los escenarios son sintácticamente válidos`. Eso demuestra que la tabla de tokens y la EBNF son consistentes con los programas, no solo teoría."

**Qué mostrar:** `especificacion_dsl.md`, los dos `.dsl` y la salida del validador.

---

## 8:30 – 9:30 | Cierre APA y despedida
"En la parte APA revisé el informe final con la lista de verificación: portada de estudiante, formato general, citas en texto y lista de referencias con sangría francesa. La regla de oro es que **toda cita en el texto tenga su referencia y toda referencia esté citada**; el informe tiene 10 referencias y todas se citan. El checklist `CHECKLIST_APA7_PAOLA.md` quedó aplicado y documentado sobre el documento final.

En resumen: aporté un benchmark CPython reproducible, con tiempos, memoria y checksum validado contra R y Rust; corregí y validé la gramática EBNF con dos escenarios completos; y revisé el cierre APA del informe. Gracias. Quedo atenta a preguntas."

---

## Preguntas probables (respuestas cortas)
- **¿Por qué Python es tan lento?** VM de bytecode, tipado dinámico y objetos `float`; no hay compilación nativa ni buffers `f64` contiguos.
- **¿El GIL afecta este benchmark?** No directamente porque es single-thread; afecta si se intenta paralelizar con `threading`. La solución es `multiprocessing` o extensiones C.
- **¿Por qué no usaste NumPy?** Porque el objetivo es medir CPython puro y comparar el costo del lenguaje, no una biblioteca C optimizada.
- **¿La memoria de Rust y Python es comparable?** No directamente: Rust reporta 8.240 MB teóricos de buffers; Python reporta 73.8 MB (i3) o 75.1 MB (i5) de proceso real. Hay que medir RSS real en ambos para una comparación estricta.
- **¿Qué es `INDENT`/`DEDENT`?** Tokens que emite el lexer de Python al cambiar la sangría; delimitan bloques. En el DSL no existen porque los bloques se cierran con palabras clave.
- **¿Qué corrigió en la EBNF?** Añadió `booleano` como expresión y el menos unario; sin eso, `x = falso` y `-8.0` no eran derivables.
- **¿Cómo validó los escenarios?** Con `validar_gramatica.py`, un parser recursivo descendente que aplica la EBNF y verifica identificadores usados/asignados.

## Checklist antes de grabar
- [ ] Rostro visible, audio claro, fondo neutro.
- [ ] Tener abierto: `benchmark_matrices.py`, `README_PYTHON.md`, `especificacion_dsl.md`, `escenario_a_evasion.dsl`, `escenario_b_entrega.dsl`, `validar_gramatica.py`.
- [ ] Mostrar la salida real del benchmark y del validador.
- [ ] Cronometrar: 9:00–9:30.
- [ ] Mencionar nombre, equipo ("ParseCore") y asignatura al inicio.
