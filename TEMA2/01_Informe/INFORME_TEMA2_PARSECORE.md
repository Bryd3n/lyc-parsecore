# UNIVERSIDAD NACIONAL EXPERIMENTAL DE GUAYANA
**Vicerrectorado Académico**  
**Proyecto de carrera:** Ingeniería en Informática  
**Asignatura:** Lenguajes y Compiladores  
**Semestre VII (Lapso 2026-II — Sección 01)**  

---

<div align="center">

# TEMA 2: LOS LENGUAJES DE PROGRAMACIÓN
### *Paradigmas, Propósito, Estructuras Morfológicas, Estructuras Sintácticas, Benchmarking Comparativo (R, Python, Rust, Mojo) y Diseño del DSL Ciberfísico AERO-PC*

**Equipo ParseCore** — *"Estructurando la sintaxis, optimizando la ejecución."*

</div>

---

| **Docente:** | **Integrantes (Equipo ParseCore):** |
| :--- | :--- |
| **Ing. Félix Márquez, Msc.**<br>`lyc.fmarquez@e.uneg.edu.ve` | **Brayan Carreño** — C.I: V-32.015.527 (Líder — Sección 01)<br>**Eliseo Meneses** — C.I: V-31.809.899 (Sección 03)<br>**Luis Rojas** — C.I: V-30.931.891 (Sección 01)<br>**Paola Peña** — C.I: V-31.152.816 (Sección 01) |

**Ciudad Guayana, diciembre de 2026**  
**Repositorio Oficial:** [https://github.com/Bryd3n/lyc-parsecore](https://github.com/Bryd3n/lyc-parsecore)

> **Estado (11/12/2026):** Informe final integrado. La Actividad I desarrolla los cinco paradigmas y la convergencia multiparadigma; la Actividad II ejecuta el protocolo común de matrices $600 \times 600$ en **R, Python, Rust y Mojo**, con mediciones homogéneas de R, Python y Rust en la máquina de validación y una validación independiente de Mojo; la Actividad III especifica **AERO-PC** y valida los dos escenarios con `validar_gramatica.py`. El repositorio incluye código fuente, resultados crudos, READMEs de reproducción y guiones de defensa actualizados.

---

## Índice de Contenido
1. [Resumen Académico](#1-resumen-académico)
2. [Introducción](#2-introducción)
3. [Desarrollo](#3-desarrollo)
   - [3.1. Actividad I: Matriz Descriptiva y Análisis Paradigmático](#31-actividad-i-matriz-descriptiva-y-análisis-paradigmático)
   - [3.2. Actividad II: Estudio Morfológico, Sintáctico y Benchmarking en Procesamiento Intensivo](#32-actividad-ii-estudio-morfológico-sintáctico-y-benchmarking-en-procesamiento-intensivo)
   - [3.3. Actividad III: Diseño del DSL "AERO-PC" para Sistemas Ciberfísicos de Vuelo y Control de Drones](#33-actividad-iii-diseño-del-dsl-aero-pc-para-sistemas-ciberfísicos-de-vuelo-y-control-de-drones)
4. [Conclusiones](#4-conclusiones)
5. [Referencias Bibliográficas](#referencias)

---

## 1. Resumen Académico

El presente informe analiza los lenguajes de programación como sistemas de ingeniería formalmente diseñados, evaluando cómo sus paradigmas, estructuras morfológicas y reglas sintácticas condicionan la eficiencia computacional y la seguridad operativa. A partir de una revisión crítica de los cinco paradigmas fundamentales —Imperativo/Estructural, Orientado a Objetos, Funcional, Lógico/Declarativo y Concurrente/Actores— se documenta la convergencia multiparadigma en entornos contemporáneos. En el plano empírico se compara el rendimiento de **R**, **Python**, **Rust** y **Mojo** con un algoritmo único: la multiplicación de matrices densas de $600 \times 600$ en punto flotante de 64 bits ($216{,}000{,}000$ operaciones $O(N^3)$), sin bibliotecas externas. En una validación homogénea sobre Intel Core i3-4130 (8 GB RAM, Windows 10), **R 4.6.2** promedió **42.246,667 ms**, **Python 3.14.5** **43.918,816 ms** y **Rust 1.100.1** **116,251 ms**; R y Python quedaron dentro del 4 %, mientras Rust resultó ~363–378 veces más rápido. En la máquina de referencia Intel Core i5-13420H, Rust promedió **39,614 ms** y Python **12.709,750 ms** (~321 veces). **Mojo 1.2.0**, validado en GitHub Actions, promedió **67,186 ms**. Los cuatro entornos reportaron la traza `88209.000000` (Mojo con error de punto flotante), confirmando la equivalencia matemática. Finalmente, se especifica **AERO-PC**, un Lenguaje de Dominio Específico imperativo en español para drones, con alfabeto, tokens, gramática EBNF y dos programas validados: evasión de obstáculos (Escenario A) y entrega con plan alternativo seguro (Escenario B).

---

## 2. Introducción

En las etapas iniciales de la formación en Ingeniería en Informática, los lenguajes de programación suelen percibirse como herramientas instrumentales estáticas cuya utilidad radica únicamente en traducir lógica algorítmica a instrucciones ejecutables. Sin embargo, desde la óptica de la teoría de compiladores y la ingeniería de lenguajes, cada lenguaje constituye un producto arquitectónico deliberado: sus decisiones sobre tipado, gestión de memoria, flujo de control y representación gramatical determinan directamente qué garantías puede verificar el compilador en tiempo estático y qué sobrecarga deberá asumir el entorno de ejecución (*runtime*).

Para comprender dicha arquitectura resulta indispensable delimitar tres niveles estructurales interdependientes:

1. **Nivel Morfológico:** Define las reglas internas para la formación de unidades léxicas válidas (lexemas) a partir del alfabeto fuente $\Sigma$. Determina qué secuencias de caracteres conforman identificadores legales, literales numéricos o de cadena, operadores compuestos y palabras reservadas.
2. **Nivel Léxico:** Opera mediante el analizador léxico (*scanner* o *lexer*), el cual agrupa el flujo de caracteres en una secuencia lineal de *tokens* clasificados (`IDENTIFICADOR`, `PALABRA_CLAVE`, `OPERADOR`, `LITERAL`) y descarta elementos irrelevantes como comentarios y espacios en blanco, o bien los transforma en tokens estructurales significativos (`INDENT`/`DEDENT` en lenguajes sensibles a la indentación como Python y Mojo).
3. **Nivel Sintáctico:** Regido por gramáticas libres de contexto (Tipo 2 en la jerarquía de Chomsky) expresadas comúnmente en notación BNF/EBNF. El analizador sintáctico (*parser*) valida la jerarquía estructural de sentencias, expresiones, bloques y subprogramas, construyendo el Árbol de Sintaxis Abstracta (AST) que alimenta al verificador semántico y al generador de código intermedio.

Analizar la eficiencia estructural del software moderno exige conectar estos niveles teóricos con el comportamiento real del procesador y la memoria. Un lenguaje cuya sintaxis exige declaraciones explícitas de mutabilidad, tipos estáticos y referencias contiguas permite al *backend* del compilador (como LLVM o MLIR) aplicar vectorización SIMD, desenrollado de bucles y liberación determinista de memoria sin recolector de basura. En contraste, lenguajes dinámicos enfocados en la expresividad rápida postergan la resolución de tipos al tiempo de ejecución, introduciendo indirecciones en memoria y bloqueos de concurrencia que penalizan severamente el cómputo intensivo. Asimismo, la creación de Lenguajes de Dominio Específico (DSL) demuestra que restringir el vocabulario y la gramática a un dominio acotado —como el control autónomo de drones— incrementa la seguridad operacional y la legibilidad humana sin sacrificar la verificabilidad formal.

---

## 3. Desarrollo

### 3.1. Actividad I: Matriz Descriptiva y Análisis Paradigmático

#### 3.1.1. Análisis Crítico de los Cinco Paradigmas Fundamentales

1. **Paradigma Imperativo / Estructural:**  
   Se fundamenta en la arquitectura Von Neumann, concibiendo el cómputo como una secuencia ordenada de sentencias que transforman explícitamente el estado global o local almacenado en memoria (Sebesta, 2019). Su núcleo operativo descansa en la **secuenciación de instrucciones**, la selección condicional, la iteración controlada y la **mutabilidad directa de celdas de memoria**. Aunque esta cercanía con el modelo físico del hardware habilita un control milimétrico sobre la localidad de caché y el rendimiento bruto, la proliferación de **efectos secundarios** (*side effects*) dificulta el razonamiento modular y vuelve frágil la ejecución concurrente cuando múltiples rutinas mutan un mismo estado compartido.

2. **Paradigma Orientado a Objetos (POO):**  
   Evoluciona sobre el control imperativo organizando el software en unidades autónomas (objetos) que acoplan estado interno y comportamiento en una misma abstracción. El **encapsulamiento** oculta los detalles de representación tras interfaces públicas, protegiendo las invariantes de los datos, mientras el **polimorfismo** (mediante enlace dinámico por *vtables* o despacho estático por genéricos/rasgos) permite tratar entidades heterogéneas bajo un contrato común. Un debate arquitectónico central en la POO contemporánea es la tensión entre **herencia vs. composición**: las jerarquías profundas de herencia introducen acoplamiento rígido (*problema de la clase base frágil*), por lo que lenguajes modernos como Rust o Go reemplazan la herencia de implementación por la **composición explícita** de estructuras (`struct`) y contratos de comportamiento (`trait` / `interface`).

3. **Paradigma Funcional:**  
   Basado en el cálculo lambda ($\lambda$-cálculo) de Alonzo Church, modela la computación como la evaluación de funciones matemáticas evitando el estado mutable. Sus pilares son la **inmutabilidad de datos**, las **funciones como ciudadanos de primer orden** (capacidad de pasarlas como argumentos, retornarlas y asignarlas a variables), la **transparencia referencial** (toda expresión puede sustituirse por su valor resultante sin alterar el programa) y la **eliminación programática de efectos colaterales**. Complementariamente, técnicas como la **evaluación perezosa (*lazy evaluation*)** difieren el cálculo de expresiones hasta que su resultado es estrictamente requerido, permitiendo trabajar con flujos infinitos de datos y optimizando recursos, aunque a costa de dificultar la predicción exacta del consumo de memoria (*thunks*).

4. **Paradigma Lógico / Declarativo:**  
   Desplaza el foco del *"cómo"* calcular hacia el *"qué"* relaciones deben cumplirse. El programador declara hechos y reglas mediante **cláusulas de Horn** en lógica de predicados de primer orden (como en Prolog), logrando una **abstracción total del flujo de control**. El motor de ejecución resuelve consultas aplicando **unificación** (emparejamiento estructural bidireccional de términos y variables lógicas) y **resolución SLD** con retroceso automático (*backtracking*). Si bien ofrece una concisión extraordinaria en motores de inferencia, verificación de restricciones y resolución simbólica, el espacio de búsqueda exponencial obliga al diseñador a cuidar el orden de las cláusulas y utilizar mecanismos de poda para evitar degradación del rendimiento.

5. **Paradigma Concurrente y Basado en Actores (Emergente):**  
   Surge para superar las limitaciones del paralelismo clásico basado en memoria compartida y cerrojos (*mutex/semaphores*), altamente propenso a condiciones de carrera (*data races*) y bloqueos mutuos (*deadlocks*). En el **Modelo de Actores** (popularizado por Erlang/BEAM y Akka), cada actor es una entidad computacional ligera con **aislamiento estricto de estado** (nada se comparte) que interactúa exclusivamente mediante **paso de mensajes asíncrono** hacia buzones (*mailboxes*) (Armstrong, 2013). De forma complementaria, lenguajes modernos de sistemas como Rust incorporan la **mitigación de condiciones de carrera a nivel de diseño lingüístico**: mediante su sistema de propiedad (*ownership*) y los rasgos de tipos `Send` y `Sync`, el compilador impide en tiempo de compilación que dos hilos accedan concurrentemente a una misma referencia mutable sin sincronización verificada (Klabnik & Nichols, 2023).

#### 3.1.2. Matriz Descriptiva de Paradigmas

**Tabla 1**  
*Matriz descriptiva de los cinco paradigmas fundamentales*

| Paradigma | Unidad Fundamental y Abstracción | Gestión de Estado y Memoria | Mecanismo de Control y Ejecución | Fortalezas de Ingeniería | Riesgos o Compromisos Técnicos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Imperativo / Estructural** | Procedimientos, bloques y estructuras de datos mutables | Mutabilidad explícita; gestión manual o por ámbito sobre stack/heap | Secuencial, condicionales (`if`) y bucles iterativos (`for`, `while`) | Máxima cercanía al hardware y control de caché | Efectos secundarios no acotados; riesgo de corrupción en concurrencia |
| **Orientado a Objetos (POO)** | Clases, objetos, interfaces y métodos acoplados | Estado encapsulado dentro de instancias en heap o stack | Despacho de mensajes / métodos (estático o dinámico vía *vtable*) | Modularidad, reutilización y modelado de dominios complejos | Jerarquías rígidas por herencia; indirección de punteros (*cache misses*) |
| **Funcional** | Funciones puras, composiciones y tipos algebraicos | Inmutabilidad por defecto; recolección de basura o persistencia estructural | Evaluación de expresiones, recursión y *lazy evaluation* | Transparencia referencial, facilidad de prueba y paralelismo seguro | Sobrecarga en copias estructurales; curva de abstracción en I/O (mónadas) |
| **Lógico / Declarativo** | Hechos, predicados y cláusulas de Horn | Variables lógicas de asignación única por unificación | Motor de inferencia (unificación + resolución + *backtracking*) | Expresividad declarativa extrema; cero gestión manual del flujo | Complejidad temporal impredecible si el árbol de búsqueda crece sin poda |
| **Concurrente / Actores** | Actores aislados o tareas con canales tipados | Estado estrictamente privado o propiedad transferida (*ownership*) | Paso de mensajes asíncrono o verificación estática (`Send`/`Sync`) | Escalabilidad multinúcleo/distribuida y tolerancia a fallos | Latencia de serialización/mensajería o complejidad en reglas de préstamo |

*Nota.* Elaboración propia a partir de Sebesta (2019) y Armstrong (2013).

#### 3.1.3. Análisis Crítico de la Convergencia Multiparadigma

La evolución de la industria del software ha demostrado que los paradigmas puros o dogmáticos resultan insuficientes frente a sistemas contemporáneos que exigen simultáneamente productividad de desarrollo, seguridad de memoria y máximo aprovechamiento de arquitecturas multinúcleo. Por ello, los lenguajes modernos adoptan una **convergencia multiparadigma pragmática**:

* **Rust** conserva el rendimiento y la disposición contigua de memoria del paradigma imperativo de sistemas, pero adopta pilares funcionales decisivos (variables inmutables por defecto con `let`, cierres/*closures*, iteradores perezosos de costo cero y coincidencia de patrones `match`), reemplaza la herencia de POO por composición mediante `struct` + `trait` y eleva la seguridad concurrente al sistema estático de tipos (Klabnik & Nichols, 2023).
* **Mojo** combina la ergonomía imperativa y orientada a objetos heredada de la sintaxis de Python con funciones estrictas verificadas estáticamente (`fn` en versiones 24.x / `def` tipado con `imm`/`mut` en Mojo 1.x), tipos por valor (`struct`) y primitivas vectoriales SIMD compiladas sobre MLIR y LLVM (Modular Inc., 2026).
* **Python** permite programar de manera imperativa secuencial, estructurar sistemas complejos con POO dinámica (todo valor es un objeto en heap) e incorporar modismos funcionales (`lambda`, comprensiones, generadores con evaluación perezosa mediante `yield`) (Python Software Foundation, 2024).
* **GNU R** fusiona la escritura imperativa de scripts analíticos con un núcleo profundamente funcional y vectorizado (evaluación perezosa de argumentos mediante promesas, funciones de orden superior tipo `apply`) y tres sistemas de objetos orientados al dominio estadístico (S3, S4 y R6) (R Core Team, 2025).

En síntesis, la convergencia actual confirma una sinergia clara: **la inmutabilidad y el tipado declarativo heredados del paradigma funcional facilitan al compilador analizar dependencias y optimizar código, mientras que el control imperativo sobre el layout de memoria maximiza el desempeño físico en la CPU.**

---

### 3.2. Actividad II: Estudio Morfológico, Sintáctico y Benchmarking en Procesamiento Intensivo

*(Nota metodológica del equipo: En concordancia con la especificación central de las secciones 3.2 y 3.3 del enunciado oficial, los cuatro entornos evaluados corresponden a **R**, **Python**, **Rust** y **Mojo**, resolviendo las erratas editoriales del documento base).*

#### 3.2.1. Caracterización Tecnológica de los Cuatro Entornos

1. **GNU R:** Entorno interpretado orientado a la computación estadística y visualización científica. Opera sobre una máquina virtual de bytecode (a partir de R 3.x con compilación JIT interna), tratando vectores y matrices como estructuras de primera clase. Aunque resulta sumamente expresivo mediante operaciones vectorizadas implementadas en C/Fortran, sufre penalizaciones notables cuando se ejecutan bucles escalares explícitos en código R puro.
2. **Python (CPython):** Lenguaje interpretado de propósito general cuya implementación de referencia compila el código fuente a *bytecode* ejecutado por la CPython VM. Su tipado dinámico obliga a resolver atributos y tipos en tiempo de ejecución mediante punteros a `PyObject`, mientras que el **GIL (Global Interpreter Lock)** impide que múltiples hilos ejecuten *bytecode* Python simultáneamente en un mismo proceso, limitando el paralelismo CPU-bound en Python puro.
3. **Rust (Edición 2021):** Lenguaje compilado de sistemas diseñado para ofrecer seguridad de memoria sin recolector de basura (*Garbage Collector*). Su compilador (`rustc`) verifica estáticamente las reglas de propiedad (*ownership*) y préstamo (*borrowing*) antes de transferir una representación intermedia limpia al *backend* **LLVM**, generando binarios nativos altamente optimizados.
4. **Mojo:** Lenguaje moderno orientado a sistemas e inteligencia artificial que unifica la legibilidad sintáctica de Python con control de memoria sin GC y compilación nativa. A diferencia de CPython, Mojo emplea una cadena **MLIR (Multi-Level Intermediate Representation) + LLVM**, eliminando el intérprete y el GIL para transformar bucles numéricos y estructuras `struct` en código máquina vectorizado (Lattner et al., 2021).

#### 3.2.2. Análisis Morfológico (Léxico) Comparativo

En el análisis léxico, cada uno de los cuatro lenguajes toma decisiones diferenciadas respecto al conjunto de palabras reservadas, la identificación de bloques y el formato de literales (Aho et al., 2006):

**Tabla 2**  
*Análisis morfológico (léxico) comparativo de R, Python, Rust y Mojo*

| Dimensión Léxica | GNU R | Python (CPython) | Rust | Mojo |
| :--- | :--- | :--- | :--- | :--- |
| **Palabras reservadas clave** | `function`, `for`, `in`, `if`, `else`, `while`, `return`, `TRUE`, `FALSE` | `def`, `for`, `in`, `if`, `elif`, `else`, `while`, `return`, `True`, `False` | `fn`, `let`, `mut`, `const`, `for`, `in`, `if`, `else`, `return`, `use` | `fn` *(≤24.x)* / `def`, `var`, `struct`, `imm`/`mut` *(1.2+)*, `for`, `in`, `if`, `return` |
| **Identificadores** | Letras, dígitos, `_` y `.` (ej. `mi.matriz`), no inicia con dígito ni `.` seguido de dígito | `[A-Za-z_][A-Za-z0-9_]*` (sensible a mayúsculas, Unicode permitido) | `[A-Za-z_][A-Za-z0-9_]*`; distingue explícitamente mutabilidad con `mut` | `[A-Za-z_][A-Za-z0-9_]*`; distingue constantes/variables y préstamos |
| **Literales numéricos y booleanos** | `numeric` (double por defecto), `10L` (entero explícito), `TRUE`/`FALSE` | `int` (precisión arbitraria), `float` (64 bits), `True`/`False` | Sufijos tipados explícitos (`0.0_f64`, `600_usize`), `true`/`false` | `Int`, `Float64`, notación numérica con `_` (`1_000_000`), `True`/`False` |
| **Delimitadores de bloque** | Llaves explícitas `{ }` | **Indentación significativa** (tokens léxicos `INDENT` / `DEDENT`) | Llaves explícitas `{ }` y terminador `;` obligatorio en sentencias | **Indentación significativa** (`INDENT` / `DEDENT`, heredada de Python) |
| **Operador de asignación y comentarios** | `<-` (canónico), `=`; comentarios con `#` | `=`; comentarios con `#` | `=`, expresiones sin `;` como retorno; comentarios `//` y `/* */` | `=`; comentarios con `#` |

*Nota.* Elaboración propia a partir de la documentación oficial de cada lenguaje (Python Software Foundation, 2024; R Core Team, 2025; Klabnik & Nichols, 2023; Modular Inc., 2026).

Un aspecto crucial desde la teoría de compiladores es que **la tokenización léxica en lenguajes formales es determinística mediante Autómatas Finitos Deterministas (AFD)** y no equivale a la tokenización estadística por subpalabras (*BPE/WordPiece*) utilizada por los Modelos de Lenguaje Grande (LLMs). En lenguajes como Python y Mojo, el *lexer* debe además mantener una pila auxiliar de niveles de indentación para emitir tokens sintéticos `INDENT` y `DEDENT`, mientras que en Rust y R los espacios en blanco y saltos de línea son ignorados tras separar lexemas, delegando enteramente la delimitación jerárquica a las llaves `{ }` (Aho et al., 2006).

#### 3.2.3. Análisis Sintáctico Formal (Notación EBNF de Estructuras Esenciales)

A continuación se documenta mediante notación EBNF la jerarquía sintáctica de las estructuras de control fundamentales (definición de subprogramas, bucles y condicionales) empleadas en el código de multiplicación de matrices para los cuatro entornos:

**1. GNU R:**
```ebnf
funcion_r    = identificador "<-" "function" "(" [ lista_params ] ")" bloque_r ;
bloque_r     = "{" { sentencia_r } "}" ;
bucle_for_r  = "for" "(" identificador "in" expresion ")" bloque_r ;
condicional_r = "if" "(" expresion ")" bloque_r [ "else" bloque_r ] ;
```

**2. Python (CPython):**
```ebnf
funcion_py     = "def" identificador "(" [ lista_params ] ")" [ "->" tipo ] ":" NEWLINE bloque_py ;
bloque_py      = INDENT { sentencia_py NEWLINE } DEDENT ;
bucle_for_py   = "for" identificador "in" expresion ":" NEWLINE bloque_py ;
condicional_py = "if" expresion ":" NEWLINE bloque_py { "elif" expresion ":" NEWLINE bloque_py } [ "else" ":" NEWLINE bloque_py ] ;
```

**3. Rust:**
```ebnf
funcion_rs     = "fn" identificador "(" [ params_tipados ] ")" [ "->" tipo ] bloque_rs ;
params_tipados = param { "," param } ;
param          = [ "mut" ] identificador ":" tipo ;
bloque_rs      = "{" { sentencia_rs ";" } [ expresion_retorno ] "}" ;
bucle_for_rs   = "for" identificador "in" rango_o_iterador bloque_rs ;
condicional_rs = "if" expresion bloque_rs [ "else" ( condicional_rs | bloque_rs ) ] ;
```

**4. Mojo (sintaxis estricta `fn` / `def` tipado):**
```ebnf
funcion_mojo     = ( "fn" | "def" ) identificador "(" [ params_mojo ] ")" [ "->" tipo ] ":" NEWLINE bloque_mojo ;
params_mojo      = param_mojo { "," param_mojo } ;
param_mojo       = [ "imm" | "mut" | "read" | "inout" ] identificador ":" tipo ;
bloque_mojo      = INDENT { sentencia_mojo NEWLINE } DEDENT ;
bucle_for_mojo   = "for" identificador "in" expresion ":" NEWLINE bloque_mojo ;
condicional_mojo = "if" expresion ":" NEWLINE bloque_mojo [ "else" ":" NEWLINE bloque_mojo ] ;
```

#### 3.2.4. Diseño Experimental del Benchmarking y Código Analizado

Para garantizar una comparación empírica rigurosa sin sesgos de bibliotecas externas precompiladas en C/Fortran (como NumPy, BLAS o el operador `%*%` de R), el equipo ParseCore acordó implementar exactamente el mismo algoritmo en los cuatro lenguajes usando **únicamente estructuras nativas y bucles del lenguaje**:

* **Problema:** Multiplicación de matrices densas cuadradas $C = A \times B$ de dimensión $N \times N$ con $N = 600$ en precisión doble de 64 bits (`f64` / `Float64`), equivalente a $600^3 = 216{,}000{,}000$ operaciones *multiply-add* ($O(N^3)$) por ejecución.
* **Inicialización determinista:** $A[i, j] = ((i \times 1 + j) \bmod 100) \times 0.01$ y $B[i, j] = ((i \times 2 + j) \bmod 100) \times 0.01$ (en base 0).
* **Optimización algorítmica común:** Orden de bucles **`i-k-j`** sobre almacenamiento contiguo *row-major* para maximizar aciertos en memoria caché L1/L2.
* **Control contra *Dead Code Elimination* (DCE):** Cálculo de la traza $\sum_{i=0}^{N-1} C[i, i]$ impresa en pantalla como *checksum* matemático de validación (`88209.000000`), obligando al compilador nativo a ejecutar íntegramente el producto matricial.
* **Máquina de referencia original (i5):** Procesador **13th Gen Intel(R) Core(TM) i5-13420H**, **16 GB RAM (15.71 GB utilizables)**, sistema operativo **Microsoft Windows 11 Home**; Rust con LLVM `--release` y CPython 3.12.2. Conserva las mediciones originales del equipo (Tabla 4).
* **Máquina de validación homogénea (i3):** Procesador **Intel(R) Core(TM) i3-4130** (2 núcleos, 4 hilos, 3.40 GHz), **8 GB RAM**, sistema operativo **Microsoft Windows 10 Enterprise LTSC**; **GNU R 4.6.2**, **CPython 3.14.5** y **rustc 1.100.1**. R, Python y Rust se ejecutaron con el mismo protocolo, el mismo $N=600$ y tres repeticiones (Tabla 3).
* **Validación de Mojo:** runtime oficial **Mojo 1.2.0** en un *runner* `ubuntu-latest` de GitHub Actions. Se reporta por separado porque no comparte hardware con las dos máquinas anteriores (Tabla 5).

##### Código Fuente Analizado — Rust (`TEMA2/02_Benchmarking/Rust/src/main.rs`)

```rust
fn multiplicar_matrices(a: &[f64], b: &[f64], n: usize) -> Vec<f64> {
    let mut c = vec![0.0_f64; n * n];

    for i in 0..n {
        let fila_a = i * n;
        let fila_c = i * n;
        for k in 0..n {
            let aik = a[fila_a + k];
            let fila_b = k * n;
            for j in 0..n {
                c[fila_c + j] += aik * b[fila_b + j];
            }
        }
    }
    c
}
```

El diseño en Rust emplea un vector unidimensional plano `Vec<f64>` en lugar de `Vec<Vec<f64>>`, evitando la fragmentación en *heap* y asegurando accesos contiguos predecibles. Las matrices `a` y `b` se pasan como *slices* inmutables (`&[f64]`) sin copiar megabytes de datos, mientras que `let mut c` habilita la escritura controlada exclusivamente sobre la matriz resultante.

##### Código Fuente Analizado — Python (`TEMA2/02_Benchmarking/Python/benchmark_matrices.py`, aporte de Paola Peña)

```python
def multiplicar_matrices(a: list[float], b: list[float], n: int) -> list[float]:
    c = [0.0] * (n * n)
    for i in range(n):
        fila_i = i * n
        for k in range(n):
            aik = a[fila_i + k]
            fila_k = k * n
            for j in range(n):
                c[fila_i + j] += aik * b[fila_k + j]
    return c
```

La implementación de Python respeta el protocolo común: listas planas *row-major*, orden `i-k-j`, inicialización determinista y traza como *checksum*. Cada elemento de la lista es una referencia a un objeto `PyFloatObject`, de modo que el costo de memoria y el despacho de *bytecode* son mucho mayores que en Rust. El GIL no se ejerce con un solo hilo, pero impide paralelizar el bucle con `threading`.

##### Código Fuente Analizado — GNU R (`TEMA2/02_Benchmarking/R/benchmark_matrices.R`, aporte de Eliseo Meneses)

```r
multiplicar_escalar <- function(a, b, n) {
  c <- numeric(n * n)
  for (i in 0:(n - 1L)) {
    fi <- i * n
    for (k in 0:(n - 1L)) {
      aik <- a[fi + k + 1L]          # R indexa desde 1
      fk  <- k * n
      for (j in 0:(n - 1L)) {
        idx <- fi + j + 1L
        c[idx] <- c[idx] + aik * b[fk + j + 1L]
      }
    }
  }
  c
}
multiplicar_escalar <- compiler::cmpfun(multiplicar_escalar)
invisible(compiler::enableJIT(3))
```

La implementación de R reproduce el mismo triple bucle `i-k-j`, pero debe traducir los índices base 0 del protocolo a la indexación base 1 del lenguaje (`+ 1L`). El vector `numeric(n * n)` es contiguo y tipado como `double`, por lo que el costo de memoria es bajo; sin embargo, cada iteración pasa por el intérprete de R. Para reducir esa sobrecarga se usa `compiler::cmpfun()` y `compiler::enableJIT(3)`, que compilan las funciones a bytecode y activan la compilación JIT de los bucles. Esa decisión es legítima —forma parte del entorno R— y explica por qué R queda cerca de CPython en la medición homogénea.

##### Código Fuente Analizado — Mojo (Aporte de Luis Rojas, ajustado a N=600)

El código aportado por Luis Rojas en `TEMA2/02_Benchmarking/Mojo/` implementa el mismo triple bucle `i-k-j` en dos variantes compatibles: una variante histórica con `fn` para **Mojo 24.3.0** (`benchmark_matriz_legacy_fn.mojo`) y una variante actualizada con `def` + tipado estático + `imm`/`mut` para **Mojo 1.2.0+** (`benchmark_matriz.mojo`), ya que en Mojo 1.x la palabra clave `fn` fue unificada dentro de `def`. La versión 1.2 utiliza `unsafe_ptr()` y `@always_inline` en el bucle interno para eliminar chequeos de límites repetitivos sobre `List[Float64]`. Para el protocolo común se añadió `benchmark_n600.mojo`, que fija $N=600$, aplica la inicialización acordada y calcula la traza $\sum C[i,i]$. Los resultados de la validación con el runtime oficial 1.2.0 se detallan en la sección 3.2.6.

#### 3.2.5. Tabla Comparativa de Benchmarking y Discusión Técnica

La Tabla 3 presenta la comparación homogénea ejecutada en la máquina de validación (i3-4130), donde R, Python y Rust compartieron hardware, sistema operativo y protocolo. La Tabla 4 conserva la medición de referencia original (i5-13420H) y la Tabla 5 resume la validación independiente de Mojo.

**Tabla 3**  
*Benchmarking homogéneo del protocolo común $N=600$ en la máquina de validación (Intel Core i3-4130)*

| Lenguaje | Paradigma dominante | Mecanismo de ejecución | Tiempo promedio (ms) | Memoria reportada (MB) | Checksum |
| :--- | :--- | :--- | ---: | ---: | ---: |
| **GNU R 4.6.2** | Imperativo, funcional vectorizado, OO | Intérprete + bytecode/JIT (`compiler::cmpfun`) | **42.246,667** (42.280 / 42.920 / 41.540) | **58,800** (heap máximo de R) | `88209.000000` |
| **Python 3.14.5** | Multiparadigma (OO, imperativo, funcional) | CPython VM + GIL | **43.918,816** (43.794,533 / 44.465,115 / 43.496,800) | **73,820** (PeakWorkingSet) | `88209.000000` |
| **Rust 1.100.1** | Multiparadigma (imperativo, funcional, sistemas) | LLVM `--release` (`opt-level = 3`, LTO) | **116,251** (119,797 / 106,579 / 122,376) | **8,240** (3 buffers `f64`) | `88209.000000` |

*Nota.* Elaboración propia. Máquina: Intel Core i3-4130 (2 núcleos/4 hilos, 3.40 GHz), 8 GB RAM, Windows 10 Enterprise LTSC; R 4.6.2, CPython 3.14.5, rustc 1.100.1. Promedio de tres corridas. La memoria no es homogénea: R informa el máximo del heap de `gc()`, Python el pico del proceso y Rust la suma teórica de los tres buffers.

**Tabla 4**  
*Medición de referencia original del equipo (Intel Core i5-13420H)*

| Lenguaje | Tiempo promedio (ms) | Memoria (MB) | Checksum |
| :--- | ---: | ---: | ---: |
| **Python 3.12.2** | **12.709,750** (13.073,520 / 12.342,648 / 12.713,083) | **75,145** (pico del proceso; 8,240 base) | `88209.000000` |
| **Rust (LLVM `--release`)** | **39,614** (40,169 / 38,796 / 39,876) | **8,240** (3 buffers contiguos `f64`) | `88209.000000` |

*Nota.* Medición original del equipo en Intel Core i5-13420H, 16 GB RAM (15.71 GB utilizables), Windows 11 Home. R no se ejecutó en esta máquina; por eso la comparación R–Python–Rust se realiza en la Tabla 3.

**Tabla 5**  
*Validación de Mojo 1.2.0 con el protocolo $N=600$ (runner GitHub Actions `ubuntu-latest`)*

| Métrica | Valor |
| :--- | ---: |
| Ejecuciones | 70,222 / 66,153 / 65,182 ms |
| **Promedio** | **67,186 ms** |
| Memoria base (3 buffers `Float64`) | 8,240 MB |
| Pico (Max RSS) | 19,04 MB |
| Checksum | `88209.00000000003` |

*Nota.* El *runner* `ubuntu-latest` de GitHub Actions no expone el modelo de CPU; por eso Mojo no se compara directamente con las filas i3/i5. Su valor es la validación del protocolo y del checksum en el runtime oficial 1.2.0.

**Discusión Técnica de los Resultados:**

En la máquina i3, **R (42.246,667 ms)** y **Python (43.918,816 ms)** quedaron prácticamente empatados: Python fue ~1,04 veces el tiempo de R (≈4 % más lento). Esto matiza la intuición de que R es siempre mucho más lento que Python en bucles escalares: con `compiler::cmpfun()` y JIT, R compila el bucle a bytecode y reduce parte del despacho, mientras Python sigue pagando el costo de `PyFloatObject`, la resolución dinámica de tipos y el bytecode. La diferencia entre ambos es pequeña frente a la brecha con Rust.

**Rust (116,251 ms)** fue **363,4 veces más rápido que R** y **377,8 veces más rápido que Python** en la misma i3. En la máquina de referencia i5, **Rust (39,614 ms)** fue **320,8 veces más rápido que Python (12.709,750 ms)**. La variación de los ratios entre máquinas se explica por la frecuencia, la caché y el número de núcleos; lo relevante es la consistencia cualitativa: la compilación nativa con LLVM domina el cómputo intensivo, mientras los entornos interpretados pagan una sobrecarga de dos órdenes de magnitud.

1. **Eliminación de sobrecarga dinámica:** Al conocer los tipos `f64` y `usize` en tiempo de compilación, el *frontend* de Rust entrega a LLVM una representación libre de *boxing*, resolución dinámica de métodos o conteo de referencias (Klabnik & Nichols, 2023).
2. **Vectorización y localidad de caché (`i-k-j`):** El recorrido lineal sobre `c[fila_c + j] += aik * b[fila_b + j]` permite que LLVM aplique vectorización SIMD/AVX y aproveche la prebúsqueda por hardware (*hardware prefetching*) (Aho et al., 2006).
3. **Ausencia de pausas de recolección de basura (GC):** El *borrow checker* determina en compilación el punto exacto de liberación de `a`, `b` y `c`, manteniendo el uso de estructuras base en **8,240 MB** ($3 \times 600 \times 600 \times 8\text{ bytes}$) sin fragmentación.
4. **Costo del intérprete en Python:** Cada operación `+=` implica despacho de *bytecode*, comprobaciones de tipo y actualización de objetos; además, cada celda es un `PyFloatObject`. Esa es la causa inmediata de la brecha de dos órdenes de magnitud (Python Software Foundation, 2024).
5. **Costo del intérprete en R:** R también interpreta, pero `compiler::cmpfun()` y `enableJIT(3)` compilan las funciones y los bucles a bytecode; el vector `numeric()` es contiguo y `double`, lo que reduce el costo de memoria. Aun así, el despacho por iteración y la semántica dinámica impiden acercarse a Rust (R Core Team, 2025).
6. **Mojo en un entorno distinto:** Mojo promedió 67,186 ms con traza equivalente, lo que confirma que el protocolo $N=600$ funciona en su implementación nativa; su comparación directa con las filas i3/i5 queda pendiente de ejecutarlo en el mismo hardware (Modular Inc., 2026).

**Limitación metodológica:** las cifras de memoria no son estrictamente homogéneas. Rust reporta la suma teórica de los tres *buffers* `f64`, Python el *peak working set* del proceso, R el máximo del heap de `gc()` y Mojo el Max RSS. Además, Mojo se ejecutó en un *runner* CI distinto. Para una comparación ideal, los cuatro lenguajes deberían medirse con RSS en el mismo sistema operativo, con la misma frecuencia de CPU y las mismas condiciones de caché. Los tiempos de la Tabla 3 sí corresponden al mismo algoritmo, $N=600$, tres corridas y la misma máquina para R, Python y Rust; la Tabla 4 conserva la medición original de la i5 y la Tabla 5 la validación de Mojo.

**Trazabilidad de cifras.** El repositorio conserva resultados históricos que no deben confundirse con la fila oficial del protocolo $N=600$: (a) la medición de Mojo de **43,7 ms** corresponde a la variante con `fn`, $N=512$, runtime 24.3.0 y 5 repeticiones, por lo que no es comparable con $N=600$; (b) la medición de Python de **18.252,247 ms** corresponde a Docker/WSL2 con CPython 3.12.16 y `--cpus=1`, y se conserva como verificación cruzada; (c) la relación ~475× usaba esos valores históricos y la referencia previa de Rust (38,401 ms), mientras que las filas oficiales usan 12.709,750 ms y 39,614 ms (~321×). Las cifras canónicas de este informe son las de las Tablas 3, 4 y 5.

#### 3.2.6. Validación de Mojo con el Runtime 1.2.0

Para el protocolo común se añadió `benchmark_n600.mojo`, que fija $N=600$, aplica la inicialización acordada y calcula la traza $\sum C[i,i]$. Con el runtime oficial Mojo 1.2.0 se obtuvieron **70,222 / 66,153 / 65,182 ms** (promedio **67,186 ms**), una memoria base de **8,240 MB** (tres buffers `Float64`) y un pico de **19,04 MB** (Max RSS). La traza final fue `88209.00000000003`, equivalente a la de Rust y Python dentro del error de punto flotante, lo que confirma que la implementación ejecuta el mismo producto matricial. La corrida se ejecutó mediante el *workflow* `.github/workflows/mojo-benchmark.yml` sobre un *runner* `ubuntu-latest` de GitHub Actions, con Mojo 1.2.0 provisto por `pixi`; ese *runner* no expone el modelo de CPU ni la RAM en el resultado, por lo que se documenta como entorno CI y no como la máquina de referencia. La medición histórica de **43,7 ms** con `fn` corresponde a $N=512$, Mojo 24.3.0 y cinco repeticiones, y no forma parte de la Tabla 5. El código y los resultados crudos están en `TEMA2/02_Benchmarking/Mojo/`.

---

### 3.3. Actividad III: Diseño del DSL "AERO-PC" para Sistemas Ciberfísicos de Vuelo y Control de Drones

#### 3.3.1. Identidad del Lenguaje y Subsistemas Físicos Modelados

Se propone formalmente el lenguaje de dominio específico denominado **AERO-PC** (*ParseCore Aerial Operations DSL*), un lenguaje imperativo de alto nivel con sintaxis estructurada en español diseñado para la supervisión autónoma y la Interfaz Hombre-Máquina (HMI) de vehículos aéreos no tripulados (UAV). La decisión de restringir el vocabulario y la gramática a un dominio acotado sigue el principio de los Lenguajes de Dominio Específico: sacrificar generalidad para ganar legibilidad, validación y seguridad operativa (Fowler, 2010).

**AERO-PC** abstrae de manera segura la interacción con cinco subsistemas físicos integrados en el *flight controller*, en línea con la separación entre cómputo y proceso físico que caracteriza a los sistemas ciberfísicos (Lee, 2008):
1. **Propulsión y Actuación de Vuelo:** Motores *brushless* (BLDC) y superficies de control para armado, despegue, desplazamiento vectorial y aterrizaje.
2. **Unidad de Medición Inercial y Posicionamiento (IMU / GNSS / LiDAR):** Lectura en tiempo real de altitud barométrica/láser (m) y coordenadas espaciales `(x, y, z)`.
3. **Sistema de Telemetría Energética (Batería LiPo):** Supervisión continua del porcentaje de carga para prevenir apagados súbitos en vuelo.
4. **Sensores de Proximidad y Detección de Obstáculos:** Sensores ultrasónicos/ópticos/profundidad que reportan la distancia mínima al obstáculo más cercano.
5. **Carga Útil y Actuadores de Misión:** Control de liberación del compartimento de carga y registro de bitácora telemétrica.

#### 3.3.2. Especificación del Alfabeto y Reglas Léxicas

* **Alfabeto válido ($\Sigma$):**
  * Letras ASCII (`A-Z`, `a-z`) y guion bajo (`_`) para formación de identificadores y palabras clave.
  * Dígitos decimales (`0-9`) y punto decimal (`.`) para literales numéricos.
  * Delimitadores y puntuación: `(`, `)`, `,`, `"`.
  * Operadores: relacionales (`<`, `>`, `<=`, `>=`, `==`, `!=`), aritméticos (`+`, `-`, `*`, `/`, `%`) y asignación (`=`).
  * Separadores: espacio, tabulación y salto de línea (elementos descartados tras separar tokens).
  * Comentarios de línea: iniciados por `#` hasta el fin de línea (descartados por el *lexer*).

* **Diferenciación entre Lexemas Reservados e Identificadores de Usuario:**  
  El analizador léxico verifica cada lexema coincidente con `[A-Za-z_][A-Za-z0-9_]*` frente a la tabla de palabras clave reservadas antes de clasificarlo como `IDENTIFICADOR`. De este modo, nombres de variables de misión (`destino_x`, `altitud_objetivo`, `bateria_critica`, `umbral_obstaculo`) nunca colisionan con primitivas ni constructos de control.

* **Tabla Exhaustiva de Tokens de AERO-PC:**

| Categoría de Token | Lexemas / Patrón Léxico | Función Semántica en AERO-PC |
| :--- | :--- | :--- |
| `KW_ESTRUCTURA` | `mision`, `fin_mision`, `si`, `entonces`, `sino_si`, `sino`, `fin_si`, `mientras`, `hacer`, `fin_mientras` | Delimitación formal de misión, bifurcaciones y ciclos |
| `KW_LOGICA` | `y`, `o`, `no` | Conectores lógicos con evaluación en cortocircuito |
| `KW_PRIMITIVA_ACCION` | `armar_motores`, `despegar`, `aterrizar_seguro`, `mover_a`, `activar_retorno_base`, `liberar_carga`, `esperar`, `registrar` | Comandos de actuación sobre el *flight controller* y bitácora |
| `KW_PRIMITIVA_SENSOR` | `leer_altitud`, `leer_bateria`, `distancia_obstaculo` | Lectura determinista de telemetría y proximidad |
| `LIT_ENTERO` | `[0-9]+` (ej. `10`, `1000`) | Magnitudes enteras y tiempos en milisegundos |
| `LIT_REAL` | `[0-9]+\.[0-9]+` (ej. `3.5`, `18.0`, `120.0`) | Altitudes, coordenadas, distancias y umbrales |
| `LIT_CADENA` | `"[^"\n]*"` (ej. `"Mision_Patrulla"`) | Identificadores de misión y mensajes de registro HMI |
| `LIT_BOOLEANO` | `verdadero`, `falso` | Banderas de estado operacional |
| `OP_ASIGNACION` | `=` | Asignación de estado a variables de misión |
| `OP_RELACIONAL` | `<`, `>`, `<=`, `>=`, `==`, `!=` | Evaluación de umbrales físicos y condiciones |
| `OP_ARITMETICO` | `+`, `-`, `*`, `/`, `%` | Cálculo de trayectorias y márgenes de compensación |
| `DELIMITADOR` | `(`, `)`, `,` | Agrupación de argumentos y precedencia |
| `IDENTIFICADOR` | `[A-Za-z_][A-Za-z0-9_]*` *(no reservado)* | Variables de misión, *waypoints* y umbrales definidos por el operador |

#### 3.3.3. Gramática Formal en Notación EBNF

```ebnf
programa        = "mision" cadena bloque "fin_mision" ;
bloque          = { sentencia } ;
sentencia       = asignacion | comando | condicional | bucle ;

asignacion      = identificador "=" expresion ;
comando         = accion "(" [ argumentos ] ")" ;
accion          = "armar_motores" | "despegar" | "aterrizar_seguro"
                | "mover_a" | "activar_retorno_base" | "liberar_carga"
                | "esperar" | "registrar" ;
argumentos      = expresion { "," expresion } ;

condicional     = "si" condicion "entonces" bloque
                  { "sino_si" condicion "entonces" bloque }
                  [ "sino" bloque ]
                  "fin_si" ;

bucle           = "mientras" condicion "hacer" bloque "fin_mientras" ;

condicion       = disyuncion ;
disyuncion      = conjuncion { "o" conjuncion } ;
conjuncion      = negacion { "y" negacion } ;
negacion        = [ "no" ] comparacion ;
comparacion     = expresion comparador expresion
                | booleano ;
comparador      = "<" | ">" | "<=" | ">=" | "==" | "!=" ;

expresion       = termino { ("+" | "-") termino } ;
termino         = factor { ("*" | "/" | "%") factor } ;
factor          = [ "-" ] primario ;
primario        = numero | identificador | sensor | cadena | booleano
                | "(" expresion ")" ;
sensor          = ("leer_altitud" | "leer_bateria" | "distancia_obstaculo") "(" ")" ;

booleano        = "verdadero" | "falso" ;
numero          = entero | real ;
identificador   = letra { letra | digito | "_" } ;
```

*Nota.* Esta es la misma gramática publicada en `TEMA2/03_DSL_Drones/especificacion_dsl.md`; `cadena`, `entero`, `real`, `letra` y `digito` son terminales léxicos definidos por el autómata tokenizador. La regla `factor = [ "-" ] primario` incorpora el menos unario necesario para coordenadas negativas, y `comparacion = ... | booleano` permite expresiones como `condiciones_ok = falso` y `retorno_activado == falso`. El validador `validar_gramatica.py` implementa exactamente esta gramática.

#### 3.3.4. Escenarios Operativos Obligatorios en AERO-PC

##### Programa 1 — Escenario Operativo A (Evasión Dinámica de Obstáculos y Gestión Crítica de Batería en Ruta)

```text
# ============================================================
# Escenario Operativo A - Patrulla con Evasión y RTL Crítico
# DSL: AERO-PC | Equipo ParseCore | UNEG 2026-II
# ============================================================

mision "Patrulla_Evasion_Escenario_A"

    altitud_patrulla = 15.0
    umbral_obstaculo = 3.5
    bateria_critica = 18.0
    paso_ascenso = 4.0
    pos_x = 0.0
    pos_y = 0.0
    avance_x = 25.0
    max_ciclos = 10
    ciclo = 0
    mision_activa = verdadero
    retorno_activado = falso

    registrar("Iniciando Escenario A: patrulla autónoma con evasión")
    armar_motores()
    despegar(altitud_patrulla)

    mientras mision_activa == verdadero y ciclo < max_ciclos hacer
        dist_obs = distancia_obstaculo()
        bat_actual = leer_bateria()
        alt_actual = leer_altitud()

        si bat_actual < bateria_critica entonces
            registrar("CRITICO: batería por debajo del 18%. Abortando ruta ordinaria.")
            activar_retorno_base()
            retorno_activado = verdadero
            mision_activa = falso
        sino_si dist_obs < umbral_obstaculo entonces
            registrar("ALERTA: obstáculo detectado (< 3.5 m). Suspendiendo avance directo.")
            nueva_altitud = alt_actual + paso_ascenso
            mover_a(pos_x, pos_y, nueva_altitud)
            esperar(500)

            si distancia_obstaculo() >= umbral_obstaculo entonces
                registrar("Entorno despejado tras ascenso compensatorio.")
                pos_x = pos_x + avance_x
                mover_a(pos_x, pos_y, nueva_altitud)
            sino
                registrar("Obstáculo persistente. Desviando trayectoria lateral.")
                pos_y = pos_y + 10.0
                mover_a(pos_x, pos_y, nueva_altitud)
            fin_si
        sino
            pos_x = pos_x + avance_x
            mover_a(pos_x, pos_y, altitud_patrulla)
            registrar("Punto de patrulla recorrido sin incidentes.")
        fin_si

        ciclo = ciclo + 1
    fin_mientras

    si retorno_activado == falso entonces
        registrar("Patrulla completada. Iniciando retorno a base nominal.")
        activar_retorno_base()
    fin_si

    aterrizar_seguro()
    registrar("Escenario A finalizado: dron aterrizado y motores desarmados.")

fin_mision
```

##### Programa 2 — Escenario Operativo B (Misión de Entrega / Respuesta en Entorno Variable — Aporte Integrado de Luis Rojas)

```text
# ============================================================
# Escenario Operativo B - Misión de Entrega con Plan Alternativo
# DSL: AERO-PC | Equipo ParseCore | Aporte: Luis Rojas
# ============================================================

mision "Entrega_Paquete_Escenario_B"

    destino_x = 120.0
    destino_y = 85.0
    altitud_objetivo = 30.0
    altitud_crucero = 20.0
    bateria_minima_despegue = 40.0
    bateria_critica = 18.0
    distancia_segura_suelo = 1.0

    bateria_inicial = leer_bateria()
    altitud_inicial = leer_altitud()
    obstaculo_inicial = distancia_obstaculo()

    registrar("Inicio Escenario B: verificación de condiciones iniciales")
    condiciones_ok = falso

    si bateria_inicial >= bateria_minima_despegue entonces
        si altitud_inicial <= distancia_segura_suelo entonces
            si obstaculo_inicial > 2.0 entonces
                condiciones_ok = verdadero
                registrar("Pre-vuelo OK: batería, altitud y entorno seguros")
            sino
                registrar("Pre-vuelo FALLIDO: obstáculo cercano detectado")
            fin_si
        sino
            registrar("Pre-vuelo FALLIDO: el dron no está en tierra firme")
        fin_si
    sino
        registrar("Pre-vuelo FALLIDO: batería insuficiente para la misión")
    fin_si

    si condiciones_ok == verdadero entonces
        armar_motores()
        despegar(altitud_crucero)
        registrar("Despegue completado, rumbo al punto de entrega")

        entrega_completada = falso
        mision_abortada = falso

        mientras leer_bateria() >= bateria_critica y entrega_completada == falso hacer
            mover_a(destino_x, destino_y, altitud_objetivo)

            si leer_altitud() >= altitud_objetivo - 1.0 entonces
                registrar("Punto de entrega alcanzado")
                liberar_carga()
                registrar("Carga liberada correctamente")
                esperar(1000)
                entrega_completada = verdadero
            fin_si
        fin_mientras

        si entrega_completada == verdadero entonces
            activar_retorno_base()
            registrar("Retorno a base activado tras entrega exitosa")
        sino
            mision_abortada = verdadero
            registrar("ALERTA: batería crítica durante la misión. Abortando entrega.")
            activar_retorno_base()
            registrar("Retorno a base de emergencia activado")
        fin_si

        aterrizar_seguro()
        registrar("Aterrizaje seguro completado. Motores desarmados.")

        si mision_abortada == verdadero entonces
            registrar("Misión finalizada en modo CONTINGENCIA (sin entrega).")
        sino
            registrar("Misión finalizada en modo NOMINAL (entrega exitosa).")
        fin_si
    sino
        registrar("PLAN ALTERNATIVO: misión abortada antes del despegue")
        registrar("No se arman motores. Se notifica al operador para recarga/inspección.")

        si leer_altitud() > distancia_segura_suelo entonces
            aterrizar_seguro()
            registrar("Aterrizaje defensivo ejecutado")
        sino
            registrar("Dron en tierra. Motores permanecen desarmados.")
        fin_si
    fin_si

    registrar("Fin Escenario B: sistema en estado seguro")

fin_mision
```

**Validación formal:** los dos programas de este informe (`Patrulla_Evasion_Escenario_A` y `Entrega_Paquete_Escenario_B`) y los escenarios de referencia del repositorio (`Evasion_Obstaculos_Escenario_A` y `Entrega_Paquete_Escenario_B`) fueron procesados con `validar_gramatica.py`, un lexer y parser recursivo descendente aportado por Paola Peña que verifica tokens, bloques, expresiones y uso de identificadores. Los cuatro archivos reportaron `OK`, convirtiendo la especificación EBNF en una prueba ejecutable de consistencia léxico-sintáctica.

```text
$ python validar_gramatica.py escenario_a_evasion.dsl escenario_b_entrega.dsl \
    informe_programa_1.dsl informe_programa_2.dsl
Validando escenario_a_evasion.dsl ...
  OK  escenario_a_evasion.dsl: misión "Evasion_Obstaculos_Escenario_A" válida
Validando escenario_b_entrega.dsl ...
  OK  escenario_b_entrega.dsl: misión "Entrega_Paquete_Escenario_B" válida
Validando informe_programa_1.dsl ...
  OK  informe_programa_1.dsl: misión "Patrulla_Evasion_Escenario_A" válida
Validando informe_programa_2.dsl ...
  OK  informe_programa_2.dsl: misión "Entrega_Paquete_Escenario_B" válida
Todos los escenarios son sintácticamente válidos.
```

*Nota.* El borrador `escenario_A.aero`, escrito en un dialecto alterno con llaves, `const`, `var` y comentarios `//`, se retiró de la entrega para evitar ambigüedad; el Escenario A canónico es `escenario_a_evasion.dsl`, que usa la gramática AERO-PC y pasa el validador.

---

## 4. Conclusiones

1. **La arquitectura multiparadigma responde a restricciones físicas del compilador:** Ningún lenguaje moderno de propósito general permanece aislado en un paradigma único; la adopción de inmutabilidad y funciones de primera orden dentro de entornos imperativos y orientados a objetos permite a los compiladores extraer mayor paralelismo y garantizar seguridad sin sacrificar expresividad (Aho et al., 2006; Sebesta, 2019).
2. **Morfología y sintaxis determinan el techo de optimización:** El contraste entre delimitadores explícitos con tipado estático (Rust y Mojo tipado) frente a lenguajes dinámicos basados en máquina virtual (CPython y GNU R) demuestra que cada información explícita en la gramática —tipos `f64`, referencias prestadas `&[f64]` o `imm`/`mut`— se traduce en menor indirección y mejor vectorización SIMD en tiempo de compilación. En la máquina de validación i3, **R (42.246,667 ms)** y **Python (43.918,816 ms)** quedaron dentro del 4 %, mientras **Rust (116,251 ms)** fue ~363–378 veces más rápido; en la i5, **Rust (39,614 ms)** fue ~321 veces más rápido que **Python (12.709,750 ms)**. La diferencia entre R y Python es mucho menor que la brecha con Rust, lo que confirma que el factor decisivo es la compilación nativa, no el lenguaje interpretado concreto.
3. **La seguridad concurrente pertenece al análisis estático:** El paso de mensajes en el modelo de actores y la verificación en compilación mediante *ownership* (`Send`/`Sync`) demuestran que prevenir condiciones de carrera desde la semántica del lenguaje es superior a depender exclusivamente de la disciplina manual con cerrojos (Armstrong, 2013; Klabnik & Nichols, 2023).
4. **Los DSL acotan el riesgo en sistemas ciberfísicos:** El diseño formal de **AERO-PC** evidencia que restringir el alfabeto, las primitivas y los bloques de control (`si ... fin_si`, `mientras ... fin_mientras`) obliga estructuralmente a contemplar rutas de contingencia y garantiza que la operación de drones concluya siempre en un estado seguro con motores desarmados (Fowler, 2010; Lee, 2008); los dos programas del informe y los dos escenarios canónicos fueron validados con un lexer/parser recursivo descendente.
5. **Los cuatro entornos quedaron integrados:** R, Python, Rust y Mojo ejecutan el mismo protocolo $N=600$ y reportan la traza `88209.000000` (Mojo con error de punto flotante). Mojo 1.2.0 promedió **67,186 ms** en un *runner* CI; su comparación directa con R/Python/Rust queda pendiente de ejecutarlo en el mismo hardware, pero la equivalencia matemática y la reproducibilidad del protocolo quedan demostradas.

---

## 5. Referencias Bibliográficas {#referencias}

* Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers: Principles, techniques, and tools* (2nd ed.). Addison-Wesley. https://dl.acm.org/doi/book/10.5555/1177220
* Armstrong, J. (2013). *Programming Erlang: Software for a concurrent world* (2nd ed.). Pragmatic Bookshelf. https://pragprog.com/titles/jaerlang2/programming-erlang-2nd-edition/
* Fowler, M. (2010). *Domain-specific languages*. Addison-Wesley Professional. https://martinfowler.com/books/dsl.html
* Klabnik, S., & Nichols, C. (2023). *The Rust programming language* (2nd ed.). No Starch Press. https://doc.rust-lang.org/book/
* Lee, E. A. (2008). Cyber physical systems: Design challenges. *2008 11th IEEE International Symposium on Object and Component-Oriented Real-Time Distributed Computing (ISORC)*, 363–369. https://doi.org/10.1109/ISORC.2008.25
* Lattner, C., Amini, M., Bondhugula, U., Cohen, A., Davis, A., Pienaar, J., Riddle, R., Shpeisman, T., Vasilache, N., & Zinenko, O. (2021). MLIR: Scaling compiler infrastructure for domain specific computation. *2021 IEEE/ACM International Symposium on Code Generation and Optimization (CGO)*, 2–14. https://doi.org/10.1109/CGO51591.2021.9370308
* Modular Inc. (2026). *Mojo programming manual and language reference*. https://docs.modular.com/mojo/manual/
* Python Software Foundation. (2024). *The Python language reference (Version 3.12)*. https://docs.python.org/3/reference/
* R Core Team. (2025). *R language definition*. R Foundation for Statistical Computing. https://cran.r-project.org/doc/manuals/r-release/R-lang.html
* Sebesta, R. W. (2019). *Concepts of programming languages* (12th ed.). Pearson. https://www.pearson.com/en-us/subject-catalog/p/concepts-of-programming-languages/P200000003344
