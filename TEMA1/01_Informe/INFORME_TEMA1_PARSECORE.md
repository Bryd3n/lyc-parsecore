# UNIVERSIDAD NACIONAL EXPERIMENTAL DE GUAYANA
**Vicerrectorado Académico**  
**Proyecto de carrera:** Ingeniería en Informática  
**Asignatura:** Lenguajes y Compiladores  
**Semestre VII (Lapso 2026-II)**  

---

<div align="center">

# TEMA 1: INTRODUCCIÓN A LOS LENGUAJES Y COMPILADORES
### *Comparativa de Autómatas Finitos Determinísticos (AFD) vs. No Determinísticos (AFN) en el Análisis Léxico de Lenguajes Modernos*
**(Planteamiento 1)**

</div>

---

| **Profesor:** | **Alumnos (Equipo ParseCore):** |
| :--- | :--- |
| **Ing. Félix Márquez, Msc.** | **Brayan Carreño** — C.I: V-32.015.527 (Líder - Sección 01)<br>**Eliseo Meneses** — C.I: V-31.809.899 (Sección 03)<br>**Luis Rojas** — C.I: V-30.931.891 (Sección 01)<br>**Paola Peña** — C.I: V-31.152.816 (Sección 01) |

**Ciudad Guayana, 24 de Noviembre de 2026**

---

## Índice de Contenido
1. [Introducción](#1-introducción)
2. [Marco Teórico y Fundamentos Formales](#2-marco-teórico-y-fundamentos-formales)
   - 2.1. Lenguajes Regulares y la Jerarquía de Chomsky
   - 2.2. Definición Matemática Formal de un Autómata Finito
3. [Autómatas Finitos: Arquitectura y Mecánica Operativa (Planteamiento 1)](#3-autómatas-finitos-arquitectura-y-mecánica-operativa-planteamiento-1)
   - 3.1. Autómatas Finitos No Determinísticos (AFN): Expresividad y Transiciones Épsilon
   - 3.2. Autómatas Finitos Determinísticos (AFD): Unicidad y Reconocimiento Directo
   - 3.3. Algoritmos de Conversión y Equivalencia Formal
     - 3.3.1. Construcción de Thompson: de Regex a AFN
     - 3.3.2. Algoritmo de Construcción de Subconjuntos: de AFN a AFD
     - 3.3.3. Minimización de Estados de Hopcroft
4. [Comparativa Multidimensional: Tiempo, Espacio y Complejidad](#4-comparativa-multidimensional-tiempo-espacio-y-complejidad)
   - 4.1. Análisis Asintótico: O(n) vs. Riesgo de Explosión Exponencial O(2^m)
   - 4.2. Matriz Comparativa Estructural y Operacional
5. [Aplicación en el Análisis Léxico de Lenguajes Modernos](#5-aplicación-en-el-análisis-léxico-de-lenguajes-modernos)
   - 5.1. Herramientas Industriales Clásicas y Modernas (Flex, Lex, ANTLR, RE2)
   - 5.2. El problema del Backtracking Destructivo y Vulnerabilidades ReDoS
   - 5.3. Lexers Zero-Copy y Tokenización por Streaming en Motores de 2026
6. [Reto Evaluado: Desarrollo de una Solución con Impacto Altruista](#6-reto-evaluado-desarrollo-de-una-solución-con-impacto-altruista)
   - 6.1. Definición y Justificación Altruista: El Proyecto "EduLang"
   - 6.2. Implementación de un Tokenizador basado en Expresiones Regulares en Español
   - 6.3. Validación Empírica y Casos de Uso
7. [Conclusiones](#7-conclusiones)
8. [Referencias Bibliográficas](#8-referencias-bibliográficas)

---

## 1. Introducción

En la arquitectura de cualquier compilador o intérprete moderno, el análisis léxico constituye la primera línea de contacto formal entre el código fuente concebido por el desarrollador y el sistema de traducción. Su propósito cardinal radica en transformar una secuencia arbitraria y continua de caracteres individuales en una corriente estructurada de unidades atómicas con significado semántico denominadas tokens. Detrás de esta tarea subyace una de las construcciones matemáticas más elegantes de la informática teórica: la teoría de autómatas finitos.

El presente informe de investigación, desarrollado por el equipo **ParseCore** en el marco del Tema 1 de la asignatura Lenguajes y Compiladores de la Universidad Nacional Experimental de Guayana (UNEG), aborda en profundidad el **PLANTEAMIENTO 1: "Comparativa de AFD vs AFN en el análisis léxico de lenguajes modernos"**. A lo largo del documento se examina la dicotomía formal entre Autómatas Finitos Determinísticos (AFD) y Autómatas Finitos No Determinísticos (AFN), explorando sus definiciones algebraicas, algoritmos de equivalencia, ventajas computacionales en tiempo y memoria, y su impacto directo en compiladores y motores de expresiones regulares.

Asimismo, se analiza cómo los errores de diseño léxico pueden conducir a vulnerabilidades críticas de denegación de servicio por expresiones regulares (ReDoS) y cómo herramientas de última generación (como el motor RE2 de Google o los tokenizadores zero-copy) resuelven este dilema. Finalmente, se complementa la fundamentación teórica con la resolución práctica de un **RETO EVALUADO** de impacto altruista: el diseño e implementación del tokenizador pedagógico en español **"EduLang"**.

---

## 2. Marco Teórico y Fundamentos Formales

### 2.1. Lenguajes Regulares y la Jerarquía de Chomsky
Los lenguajes regulares (Tipo 3 en la jerarquía de Chomsky) son aquellos generados por gramáticas regulares y reconocidos por autómatas finitos. En un compilador, los identificadores, palabras clave reservadas, operadores, literales numéricos y cadenas de texto son subconjuntos estrictamente regulares del flujo de caracteres de entrada. Su propiedad esencial es que no requieren una memoria ilimitada ni estructuras de pila para ser reconocidos, bastando un conjunto finito de estados que capturen el historial reciente del escaneo.

### 2.2. Definición Matemática Formal de un Autómata Finito
Formalmente, un autómata finito es una 5-tupla definida como:
$$M = (Q, \Sigma, \delta, q_0, F)$$
Donde:
* $Q$ es un conjunto finito y no vacío de estados.
* $\Sigma$ es el alfabeto de entrada (conjunto finito de caracteres válidos).
* $\delta$ es la función de transición de estados.
* $q_0 \in Q$ es el estado inicial único del autómata.
* $F \subseteq Q$ es el conjunto de estados finales o de aceptación.

La distinción fundamental entre determinismo y no determinismo radica de manera exclusiva en la firma matemática de la función de transición $\delta$.

---

## 3. Autómatas Finitos: Arquitectura y Mecánica Operativa (Planteamiento 1)

### 3.1. Autómatas Finitos No Determinísticos (AFN): Expresividad y Transiciones Épsilon
En un AFN, la función de transición asigna a cada par formado por un estado y un símbolo de entrada (o la cadena vacía $\epsilon$) un subconjunto de estados:
$$\delta: Q \times (\Sigma \cup \{\epsilon\}) \to \mathcal{P}(Q)$$

Esto introduce dos propiedades esenciales:
1. **Transiciones Múltiples:** Ante un mismo símbolo del alfabeto, el autómata puede bifurcarse y transitar simultáneamente a múltiples estados destinos válidos.
2. **Transiciones Espontáneas ($\epsilon$-transiciones):** El autómata puede cambiar de estado sin consumir ningún carácter de la cinta de entrada.

El AFN modela directamente la estructura inductiva de las expresiones regulares, pero su simulación secuencial exige rastrear conjuntos de estados activos o explorar rutas mediante *backtracking*.

### 3.2. Autómatas Finitos Determinísticos (AFD): Unicidad y Reconocimiento Directo
En contraposición, un AFD impone una restricción de unicidad estricta: para cada estado y cada símbolo de entrada, existe a lo sumo un único estado sucesor:
$$\delta: Q \times \Sigma \to Q$$
Sin permitir transiciones vacías $\epsilon$.

En un AFD, una cadena de longitud $n$ se procesa en un tiempo determinístico exacto de $n$ transiciones, lo que garantiza una **complejidad temporal estrictamente lineal $O(n)$** respecto al tamaño del código fuente. Por esta razón, el AFD es el modelo predilecto de ejecución en la fase léxica de cualquier compilador de producción.

### 3.3. Algoritmos de Conversión y Equivalencia Formal
El Teorema de Rabin y Scott demostró que los AFD y los AFN son equivalentes en poder de reconocimiento. La transformación se ejecuta en tres etapas canónicas:
1. **Construcción de Thompson (Regex $\to$ AFN):** Genera inductivamente un AFN con transiciones $\epsilon$ en tiempo y espacio $O(m)$ proporcional a la longitud de la expresión regular.
2. **Construcción de Subconjuntos (AFN $\to$ AFD):** Agrupa estados del AFN alcanzables simultáneamente mediante el cálculo de la clausura épsilon ($\epsilon\text{-closure}$), eliminando la ambigüedad.
3. **Minimización de Hopcroft (AFD $\to$ AFD Mínimo):** Particiona iterativamente los estados equivalentes con complejidad $O(|\Sigma| \cdot |Q| \log |Q|)$, garantizando el menor uso posible de memoria en la tabla de transiciones.

---

## 4. Comparativa Multidimensional: Tiempo, Espacio y Complejidad

| Dimensión / Criterio | Autómata Finito No Determinístico (AFN) | Autómata Finito Determinístico (AFD) |
| :--- | :--- | :--- |
| **Complejidad Temporal** | $O(m \cdot n)$ simulado / Exponencial con backtracking | Estrictamente lineal $O(n)$ |
| **Complejidad Espacial** | Lineal respecto al patrón $O(m)$ | Puede llegar a $O(2^m)$ en el peor caso teórico |
| **Construcción desde Regex** | Inmediata (Algoritmo de Thompson) | Requiere Construcción de Subconjuntos y Minimización |
| **Transiciones Vacías ($\epsilon$)** | Permitidas (cambios de estado espontáneos) | Estrictamente prohibidas |
| **Manejo en Runtime** | Simulación de conjuntos activos o retroceso | Indexación directa en tabla de transición o switch-case |
| **Vulnerabilidad ReDoS** | Alta si el motor usa backtracking recursivo | Inmune por diseño (tiempo acotado lineal) |

---

## 5. Aplicación en el Análisis Léxico de Lenguajes Modernos

### 5.1. Herramientas Industriales Clásicas y Modernas (Flex, Lex, ANTLR, RE2)
Herramientas como `Flex` compilan especificaciones léxicas directamente a tablas de transición de AFD en lenguaje C de alta velocidad. Generadores como `ANTLR 4` emplean autómatas finitos adaptativos combinados con parsers predictivos ALL(*). Por su parte, el motor **RE2** (Google) eliminó los motores con backtracking tipo PCRE en favor de autómatas deterministas garantizados, garantizando escaneo $O(n)$ seguro.

### 5.2. El problema del Backtracking Destructivo y Vulnerabilidades ReDoS
Muchos motores de expresiones regulares en lenguajes como Python (`re`) o JavaScript (`RegExp`) implementan AFNs mediante retroceso recursivo (*backtracking*). Expresiones ambiguas con cuantificadores anidados como `(a+)+$` ante entradas patológicas pueden tardar millones de años en fallar, provocando ataques de **ReDoS (Regular Expression Denial of Service)** que colapsan servidores web. Los compiladores modernos previenen esto utilizando exclusivamente AFDs deterministas.

### 5.3. Lexers Zero-Copy y Tokenización por Streaming
En compiladores modernos como Rust (`logos`) o Go (`text/scanner`), los analizadores léxicos operan sin crear cadenas nuevas en memoria dinámica (heap) para cada token; el AFD genera vistas directas (*slices*) sobre el búfer del archivo, alcanzando velocidades de varios gigabytes por segundo.

---

## 6. Reto Evaluado: Desarrollo de una Solución con Impacto Altruista

### 6.1. Definición y Justificación Altruista: El Proyecto "EduLang"
EduLang fue concebido por el equipo ParseCore como un transpilador y entorno pedagógico autónomo en Python, orientado a romper la barrera del inglés en la educación algorítmica de niños y jóvenes de comunidades de escasos recursos.

### 6.2. Implementación de un Tokenizador basado en Expresiones Regulares en Español
El lexer de EduLang unifica expresiones regulares para palabras clave en español (`definir`, `como`, `entero`, `texto`, `si`, `mientras`, `mostrar`):

```python
// Código Fuente EduLang
definir contador como entero
definir total como entero

contador = 1
total = 1

mientras contador <= 5 hacer
    total = total * contador
    contador = contador + 1
fin_mientras

mostrar("El factorial calculado de 5 es:")
mostrar(total)
```

El analizador léxico procesa la entrada determinísticamente generando los tokens estructurados correspondientes:

```text
Token(DEFINIR, 'definir', L2:C1)
Token(IDENTIFICADOR, 'contador', L2:C9)
Token(COMO, 'como', L2:C18)
Token(ENTERO, 'entero', L2:C23)
Token(IDENTIFICADOR, 'contador', L5:C1)
Token(ASIGNAR, '=', L5:C10)
Token(NUMERO, '1', L5:C12)
Token(MIENTRAS, 'mientras', L8:C1)
Token(IDENTIFICADOR, 'contador', L8:C10)
Token(MENORIGUAL, '<=', L8:C19)
Token(NUMERO, '5', L8:C22)
Token(HACER, 'hacer', L8:C24)
```

---

## 7. Conclusiones

1. La dualidad entre AFD y AFN representa una sinergia teórica fundamental: los AFN proveen compacidad para el modelado declarativo humano, mientras los AFD garantizan la predictibilidad temporal y el determinismo físico en hardware.
2. El pipeline Thompson $\to$ Construcción de Subconjuntos $\to$ Minimización de Hopcroft sigue siendo el pilar insustituible para generar escáneres léxicos eficientes.
3. La adopción de AFDs deterministas es crucial para inmunizar los sistemas contra vulnerabilidades ReDoS.
4. EduLang demuestra que los fundamentos de compiladores tienen una aplicación social directa y noble para cerrar la brecha digital y democratizar el aprendizaje de la programación en el idioma natal.

---

## 8. Referencias Bibliográficas

* Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers: Principles, Techniques, and Tools* (2nd ed.). Addison-Wesley.
* Chomsky, N. (1956). Three models for the description of language. *IRE Transactions on Information Theory*, 2(3), 113-124. https://doi.org/10.1109/TIT.1956.1056813
* Cooper, K. D., & Torczon, L. (2011). *Engineering a Compiler* (2nd ed.). Morgan Kaufmann.
* Cox, R. (2007). *Regular expression matching can be simple and fast (but is slow in Java, Perl, PHP, Python, ...)*. https://swtch.com/~rsc/regexp/regexp1.html
* Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2008). *Introducción a la Teoría de Autómatas, Lenguajes y Computación* (3ra ed.). Pearson Educación.
* Parr, T. (2013). *The Definitive ANTLR 4 Reference*. Pragmatic Bookshelf.
* Rabin, M. O., & Scott, D. (1959). Finite automata and their decision problems. *IBM Journal of Research and Development*, 3(2), 114-125. https://doi.org/10.1147/rd.32.0114
* Thompson, K. (1968). Regular expression search algorithm. *Communications of the ACM*, 11(6), 419-422. https://doi.org/10.1145/363347.363387
