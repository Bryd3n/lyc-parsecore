# GUION OFICIAL Y REPARTO DE EXPOSICIÓN (VIDEO DE DEFENSA)
**Cátedra:** Lenguajes y Compiladores (Lapso 2026-II) — UNEG  
**Docente:** Ing. Félix Márquez, Msc.  
**Equipo de Investigación:** ParseCore  
**Eslogan:** *"Estructurando la sintaxis, optimizando la ejecución."*  
**Planteamiento Evaluado:** Planteamiento 1 — *"Comparativa de AFD vs. AFN en el análisis léxico de lenguajes modernos"*  
**Ponderación:** 10 Puntos  

---

## 📌 Reglas de Oro para la Grabación
1. **Un solo video integrado:** Graben individualmente o en llamada grupal (Meet / Zoom / OBS) y unan los 4 bloques en un único archivo de video (`.mp4`).
2. **Cámara encendida y diapositivas en pantalla completa:** El expositor debe verse en una esquina o ventana visible mientras se proyectan las diapositivas de [Presentacion_Tema1_ParseCore.pptx](file:///C:/Users/bc151/Documents/UNIVERSIDAD/Semestre%20VII/Lenguajes%20y%20Compiladores/02_Temas_y_Proyectos/Tema%201/Presentacion_Tema1_ParseCore.pptx).
3. **El Reto Evaluado NO se expone:** Por directriz estricta del profesor (pág. 16 del PDF), el Reto Evaluado solo va en el informe escrito y en el código del repositorio.
4. **Tiempo total:** Entre 10 y 13 minutos (aprox. 2.5 a 3 minutos por integrante).

---

## 🎙️ GUION PALABRA POR PALABRA POR EXPOSITOR

---

### 👤 INTEGRANTE 1: Brayan Carreño (Líder del Equipo)
* **C.I.:** V-32.015.527 — Sección 01
* **Diapositivas a Proyectar:** Diapositiva 1 (Portada), Diapositiva 2 (Agenda), Diapositiva 3 (Lexer y Chomsky) y Diapositiva 4 (La 5-Tupla Matemática).
* **Tiempo estimado:** 3 minutos.

#### 🗣️ Texto Exacto para Exponer:
> *"Un cordial saludo para nuestro profesor, el Ingeniero Félix Márquez, y para todos los presentes. Mi nombre es **Brayan Carreño**, líder del equipo **ParseCore**, conformado por mis compañeros Eliseo Meneses, Luis Rojas, Paola Peña y mi persona, bajo nuestro eslogan de trabajo: 'Estructurando la sintaxis, optimizando la ejecución'.*
>
> *(Pasar a Diapositiva 2 - Agenda)*  
> *En esta oportunidad, formalizamos la defensa del **Planteamiento 1**, correspondiente a la 'Comparativa de Autómatas Finitos Determinísticos versus No Determinísticos en el análisis léxico de los lenguajes modernos'. Hemos dividido nuestra disertación en cuatro ejes fundamentales de ingeniería: fundamentos formales, divergencia operacional y algoritmos de equivalencia, complejidad multidimensional e impacto en ciberseguridad industrial.*
>
> *(Pasar a Diapositiva 3 - Mecánica del Lexer y Chomsky)*  
> *Para comprender este debate, debemos situarnos en la primera barrera defensiva de cualquier compilador: la fase de análisis léxico o scanning. El compilador no recibe árboles ni lógica; recibe una corriente bidimensional, plana y desestructurada de caracteres individuales. La misión matemática del analizador léxico es procesar esa corriente lineal y transformarla en una secuencia ordenada de unidades atómicas con significado formal, denominadas tokens, cuya tupla define su categoría léxica, su lexema concreto y sus coordenadas de ubicación en el código.*
>
> *En la célebre Jerarquía de Lenguajes Formales de Noam Chomsky, esta etapa pertenece estrictamente a los **Lenguajes de Tipo 3 o Lenguajes Regulares**. ¿Por qué? Porque a diferencia de la sintaxis que requiere autómatas con pila para anidar paréntesis o bloques de código, los patrones léxicos —como palabras reservadas, números o identificadores— no requieren memoria infinita. Basta un conjunto finito de estados que memorice el historial inmediato de caracteres leídos.*
>
> *(Pasar a Diapositiva 4 - La 5-Tupla Matemática)*  
> *Matemáticamente, todo reconocedor léxico se define como un autómata finito formalizado por una 5-tupla: $M = (Q, \Sigma, \delta, q_0, F)$, donde $Q$ es el conjunto finito de estados, $\Sigma$ es el alfabeto de entrada, $q_0$ es el estado de inicio y $F$ es el conjunto de estados de aceptación.*
>
> *Y es aquí donde nace el núcleo de nuestra investigación: el cuarto elemento de esta tupla, la **función de transición $\delta$**. La forma en que definamos algebraicamente esta función marcará la frontera entre el no determinismo exploratorio del AFN y la velocidad matemática lineal del AFD. Para profundizar en esta divergencia, le cedo la palabra a mi compañero Eliseo Meneses."*

---

### 👤 INTEGRANTE 2: Eliseo Meneses
* **C.I.:** V-31.809.899 — Sección 03
* **Diapositivas a Proyectar:** Diapositiva 5 (Anatomía de la Función $\delta$) y Diapositiva 6 (Pipeline de Rabin y Scott).
* **Tiempo estimado:** 3 minutos.

#### 🗣️ Texto Exacto para Exponer:
> *"Muchas gracias, Brayan. Saludos al profesor y a la audiencia. Mi nombre es **Eliseo Meneses**, y continuando con el hilo formal de nuestra investigación, nos adentraremos en la anatomía de los dos grandes modelos de autómatas.*
>
> *(Mantener Diapositiva 5 - Anatomía de la Función $\delta$)*  
> *Como bien introdujo Brayan, la diferencia entre un AFN y un AFD no es de capacidad teórica de reconocimiento, sino de **determinismo operacional en su función $\delta$**.*
>
> *En un **Autómata Finito No Determinístico (AFN)**, la función mapea hacia el conjunto potencia de estados: $\delta: Q \times (\Sigma \cup \{\epsilon\}) \to \mathcal{P}(Q)$. Esto le otorga dos superpoderes conceptuales: primero, la bifurcación simultánea, donde ante un mismo carácter de entrada el autómata puede transitar a múltiples estados destinos a la vez; y segundo, las transiciones espontáneas o transiciones épsilon ($\epsilon$), que le permiten saltar de estado sin consumir ningún carácter de la cinta. Esto lo hace sumamente expresivo para modelar directamente expresiones regulares, pero muy costoso de ejecutar en computadoras secuenciales.*
>
> *Por el contrario, el **Autómata Finito Determinístico (AFD)** impone una regla implacable: $\delta: Q \times \Sigma \to Q$. No existen transiciones vacías y ante un par estado-símbolo solo existe a lo sumo un único camino posible. Esto convierte al AFD en una máquina predecible que procesa el código en tiempo de reloj determinista.*
>
> *(Pasar a Diapositiva 6 - Pipeline de Rabin y Scott)*  
> *Ahora bien, ¿cómo conectamos la expresividad humana con la máquina determinista? Gracias al Teorema de Rabin y Scott, sabemos que ambos autómatas son formalmente equivalentes. En la práctica, todo compilador moderno sigue una cadena algorítmica de tres fases:*
>
> 1. *Primero, la **Construcción de Thompson**: Convierte la expresión regular declarada por el programador en un AFN con transiciones $\epsilon$ en tiempo lineal $O(m)$ respecto al tamaño del patrón.*
> 2. *Segundo, el **Algoritmo de Construcción de Subconjuntos (Subset Construction)**: Elimina el no determinismo agrupando los estados alcanzables mediante clausuras épsilon ($\epsilon\text{-closure}$). Cada estado resultante en el AFD representa un conjunto activo de estados del AFN.*
> 3. *Y tercero, la **Minimización de Hopcroft**: Un AFD generado puede tener estados redundantes. Hopcroft particiona iterativamente los estados con complejidad $O(|\Sigma| \cdot |Q| \log |Q|)$, logrando el autómata mínimo absoluto garantizado.*
>
> *Para analizar cómo impacta esta transformación en la memoria RAM y el tiempo de CPU, los dejo con mi compañero Luis Rojas."*

---

### 👤 INTEGRANTE 3: Luis Rojas
* **C.I.:** V-30.931.891 — Sección 01
* **Diapositivas a Proyectar:** Diapositiva 7 (Matriz Comparativa de Rendimiento) y Diapositiva 8 (Implementación en Hardware y Caché).
* **Tiempo estimado:** 3 minutos.

#### 🗣️ Texto Exacto para Exponer:
> *"Buenas tardes a todos, mi nombre es **Luis Rojas**. A continuación, analizaremos la confrontación cuantitativa entre ambos modelos: el compromiso clásico de la ingeniería entre tiempo de procesamiento y consumo de memoria.*
>
> *(Mantener Diapositiva 7 - Matriz Comparativa)*  
> *En la matriz que observan en pantalla se resume la esencia de nuestra comparativa:*
>
> *Desde la perspectiva de la **complejidad temporal**, el AFD es imbatible: su reconocimiento se ejecuta en tiempo estrictamente lineal $O(n)$, donde $n$ es la cantidad de caracteres del archivo. No importa cuán complejo sea el lenguaje, el AFD no duda ni retrocede. En contraste, un AFN simulado requiere tiempo $O(m \cdot n)$ manteniendo conjuntos activos de estados, o lo que es peor, si se implementa mediante retroceso recursivo o backtracking, su tiempo puede degenerar en órdenes exponenciales.*
>
> *Sin embargo, el precio del AFD se paga en la **complejidad espacial**. Mientras el AFN ocupa un espacio lineal y predecible $O(m)$ proporcional a la expresión regular, el proceso de construcción de subconjuntos del AFD tiene un límite superior teórico en el peor caso de $O(2^m)$ estados. Afortunadamente, en los lenguajes de programación reales, las palabras clave e identificadores son disjuntos, por lo que la explosión de estados casi nunca se manifiesta en la práctica.*
>
> *(Pasar a Diapositiva 8 - Implementación Física en Memoria y Caché)*  
> *¿Cómo se traduce esto físicamente en la memoria de un procesador moderno? Existen dos arquitecturas fundamentales:*
>
> *La primera es mediante **Tablas de Transición Bidimensionales**: matrices indexadas donde el estado actual y el carácter determinan en una sola lectura $O(1)$ el nuevo estado. Aunque son matrices dispersas, herramientas como Flex aplican compresión de vectores para que quepan íntegramente en la memoria caché L1 del procesador, evitando cuellos de botella con la memoria RAM.*
>
> *La segunda es el **Autómata Compilado Directo**: donde el generador emite sentencias `switch` y etiquetas de salto directo en código nativo o C. Esto permite que el Predictor de Ramas por Hardware de los procesadores modernos anticipe las transiciones, logrando analizar cientos de miles de líneas de código en cuestión de milisegundos.*
>
> *A continuación, mi compañera Paola Peña explicará cómo estas decisiones teóricas impactan directamente en la ciberseguridad y en las herramientas de compilación modernas."*

---

### 👤 INTEGRANTE 4: Paola Peña
* **C.I.:** V-31.152.816 — Sección 01
* **Diapositivas a Proyectar:** Diapositiva 9 (Herramientas y RE2), Diapositiva 10 (Ciberseguridad y ReDoS), Diapositiva 11 (Tendencias 2026: Zero-Copy) y Diapositiva 12 (Conclusiones).
* **Tiempo estimado:** 3.5 minutos.

#### 🗣️ Texto Exacto para Exponer:
> *"Muchas gracias, Luis. Un saludo al profesor Félix Márquez y a mis compañeros. Mi nombre es **Paola Peña**, y para concluir nuestra defensa abordaremos las aplicaciones contemporáneas de los autómatas y su impacto en la ciberseguridad.*
>
> *(Mantener Diapositiva 9 - Herramientas Industriales y RE2)*  
> *Históricamente, herramientas como Lex y Flex dominaron la industria generando código en C basado en AFD. Con la llegada de frameworks modernos como ANTLR 4, se introdujeron autómatas adaptativos. Pero la verdadera revolución contemporánea ocurrió cuando Russ Cox en Google diseñó el motor **RE2**.*
>
> *(Pasar a Diapositiva 10 - Ciberseguridad y Ataques ReDoS)*  
> *¿Por qué Google tuvo que reinventar los motores de expresiones regulares? Por un grave problema de seguridad llamado **ReDoS (Regular Expression Denial of Service)**.*
>
> *Muchos lenguajes populares como Python, JavaScript o Java utilizan motores con retroceso o backtracking para simular AFNs. Cuando se evalúa un patrón con cuantificadores anidados —como `(a+)+$`— frente a una cadena maliciosa de apenas 30 letras 'a' que termine en un carácter inesperado, el motor de backtracking entra en una catástrofe combinatoria de $2^{30}$ iteraciones. Esto congela el núcleo del procesador al 100% durante horas, derribando servidores en la nube y firewalls web.*
>
> *La respuesta de la ingeniería de compiladores es tajante: **el uso estricto de AFDs deterministas**. Al procesar el patrón con un AFD determinista minimizado, la misma cadena que requería más de mil millones de pasos se resuelve en exactamente 30 transiciones de microsegundos, haciendo al sistema completamente inmune a ataques ReDoS por diseño.*
>
> *(Pasar a Diapositiva 11 - Tendencias 2026: Lexers Zero-Copy)*  
> *En los ecosistemas de compilación de 2026 (como Rust con la librería `logos` o Go con `text/scanner`), los lexers deterministas se combinan con la técnica de **Tokenización Zero-Copy**. Los tokens ya no crean cadenas de texto duplicadas en la memoria dinámica (heap); en su lugar, generan estructuras de punteros y rodajas de memoria (`slices`) directamente sobre el archivo en disco, logrando velocidades de escaneo superiores a los 3 gigabytes por segundo.*
>
> *Esta misma rigurosidad teórica la trasladamos a nuestro Reto Evaluado con **EduLang**, un compilador didáctico en español con analizador léxico estructurado, demostrando cómo estas bases matemáticas permiten democratizar la educación algorítmica sin barreras idiomáticas.*
>
> *(Pasar a Diapositiva 12 - Conclusiones)*  
> *Para concluir como equipo ParseCore:*
>
> 1. *Los AFN y los AFD no son tecnologías rivales; forman una sinergia perfecta donde el AFN es el vehículo de diseño conceptual del humano, y el AFD es el ejecutor determinista e implacable del hardware.*
> 2. *El pipeline clásico de Thompson, Subconjuntos y Hopcroft sigue siendo la base insustituible de la traducción formal de lenguajes.*
> 3. *Y la determinización léxica ya no es solo una búsqueda de optimización milimétrica, sino una garantía innegociable de estabilidad y ciberseguridad.*
>
> *Agradecemos la atención del profesor Félix Márquez y quedamos a su entera disposición. ¡Muchas gracias!"*

---

## 📋 Checklist Final para el Envío
- [x] Informe escrito formal en Word: `Informe_Tema1_ParseCore.docx` (Normas APA y portada UNEG).
- [x] Diapositivas Apple Minimal en PowerPoint: `Presentacion_Tema1_ParseCore.pptx`.
- [x] Código fuente del Reto Evaluado en la carpeta `reto_evaluado/` (`edulang_transpiler.py`).
- [ ] Grabar el video entre los 4 siguiendo este guion.
- [ ] Subir el video unificado a Google Drive con permiso de visualización pública.
- [ ] Colocar el enlace en `enlace_video.txt` y hacer `git push` en `lyc-parsecore`.
- [ ] Enviar el correo final de entrega antes del miércoles 24/11/2026.
