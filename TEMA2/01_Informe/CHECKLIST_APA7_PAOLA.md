# Checklist de revisión APA 7ma — Informe Tema 2 (Paola Peña)

## Estado
Al momento de esta revisión, `TEMA2/01_Informe/` solo contiene `.gitkeep`: **el borrador del informe aún no está en el repositorio**. Este documento deja la lista de verificación y las plantillas para aplicarlas en cuanto Brayan integre el borrador (`.docx` o `.pdf`).

## 1. Formato general del documento (APA 7, paper de estudiante)
- [ ] Tamaño de página: **carta** (8.5 × 11 pulgadas) o A4, consistente en todo el documento.
- [ ] Márgenes: **2.54 cm (1 pulgada)** en los cuatro lados.
- [ ] Fuente: **Times New Roman 12 pt**, **Arial 11 pt** o **Calibri 11 pt**; una sola fuente en todo el texto.
- [ ] Interlineado: **doble** en el cuerpo, referencias y notas.
- [ ] Sangría de primera línea: **1.27 cm (0.5 pulgada)** en cada párrafo.
- [ ] Alineación: **izquierda** (no justificar).
- [ ] Números de página: esquina superior derecha, desde la portada.
- [ ] Portada de estudiante: título, autores, afiliación (UNEG), curso, profesor, fecha.
- [ ] Sin *running head* (APA 7 lo reserva para papers profesionales).
- [ ] Títulos jerárquicos: Nivel 1 centrado y en negrita; Nivel 2 alineado a la izquierda y en negrita; Nivel 3 alineado a la izquierda, negrita y cursiva.
- [ ] Tablas y figuras: numeradas (`Tabla 1`, `Figura 1`), título en cursiva arriba, notas debajo; si se toman de otra fuente, citar y agregar nota de derechos.

## 2. Citas en el texto
- [ ] Cita parentética: `(Autor, año)`; narrativa: `Autor (año)`.
- [ ] Dos autores: `(Autor1 y Autor2, año)`; en inglés, `&` dentro del paréntesis.
- [ ] Tres o más autores: `(Autor1 et al., año)` desde la primera cita (APA 7).
- [ ] Cita textual directa: incluir **página** (`p. 12`) o párrafo (`párr. 4`).
- [ ] Cita de paráfrasis: autor y año; no requiere página, pero se recomienda si es una sección específica.
- [ ] Citas secundarias: `(como se citó en Autor, año)` y referenciar solo la fuente consultada.
- [ ] Comunicaciones personales: citar en texto, **no** incluir en referencias.
- [ ] Herramientas de IA: si se usaron, citar según la guía APA 7 (autor de la herramienta, año, nombre y versión, URL) y describir el uso en el texto.
- [ ] Evitar citas tipo Wikipedia o blogs no académicos como fuente principal.

## 3. Lista de referencias
- [ ] Título **Referencias** centrado y en negrita; comienza en página nueva.
- [ ] Orden **alfabético** por apellido del primer autor.
- [ ] **Sangría francesa** de 1.27 cm en cada entrada.
- [ ] Interlineado doble y sin espacio extra entre entradas.
- [ ] Formato: `Apellido, N. (año). Título en cursiva. Editorial/Fuente. DOI o URL`.
- [ ] Artículo: título del artículo en minúscula (sentence case), nombre de la revista en cursiva y Title Case, volumen en cursiva, número entre paréntesis, páginas, DOI.
- [ ] Libro: título en cursiva y sentence case; edición entre paréntesis; editorial.
- [ ] Página web: autor, fecha, título en cursiva, nombre del sitio, URL.
- [ ] Software: `Autor. (año). Nombre del software (Versión X) [Computer software]. URL`.
- [ ] DOI preferido sobre URL cuando exista.
- [ ] Toda referencia debe estar citada en el texto y viceversa.

## 4. Plantillas de referencias para este informe

> Ajustar año/versión a la que realmente se usó. No copiar sin verificar.

**Python**
> Python Software Foundation. (2024). *Python* (Versión 3.12) [Computer software]. https://www.python.org/

**Rust**
> Rust Project Developers. (2024). *Rust* (Versión 1.x) [Computer software]. https://www.rust-lang.org/

**Mojo**
> Modular. (2024). *Mojo* (Versión 24.3) [Computer software]. https://www.modular.com/mojo

**R**
> R Core Team. (2024). *R: A language and environment for statistical computing* [Computer software]. https://www.R-project.org/

**Libro de compiladores**
> Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2007). *Compilers: Principles, techniques, and tools* (2nd ed.). Pearson.

**Libro de paradigmas**
> Sebesta, R. W. (2019). *Concepts of programming languages* (12th ed.). Pearson.

**DSL**
> Fowler, M. (2010). *Domain-specific languages*. Addison-Wesley.

**Sistemas ciberfísicos (ejemplo de paper)**
> Lee, E. A. (2008). Cyber physical systems: Design challenges. *2008 11th IEEE International Symposium on Object and Component-Oriented Real-Time Distributed Computing (ISORC)*, 363–369. https://doi.org/10.1109/ISORC.2008.25

**GIL / CPython**
> Python Software Foundation. (2024). *Global interpreter lock*. Python documentation. https://docs.python.org/3/glossary.html#term-global-interpreter-lock

## 5. Matriz de verificación por sección del informe
| Sección | Citas esperadas | ¿Cita en texto? | ¿En referencias? | Observación |
|---|---|---|---|---|
| Actividad I — paradigmas | Sebesta, Aho et al., Fowler |  |  |  |
| Actividad II — benchmark | Python, Rust, Mojo, R |  |  |  |
| Actividad III — DSL/drones | Fowler, Lee, documentación del DSL |  |  |  |
| Conclusiones | solo fuentes ya citadas |  |  |  |

## 6. Errores frecuentes que se deben corregir
- [ ] Citar `(Python, 2024)` sin autor institucional completo.
- [ ] Poner la URL en el texto en lugar de la referencia.
- [ ] Referencias sin sangría francesa.
- [ ] Títulos de libros en minúscula (deben ir en cursiva y sentence case; nombres propios sí en mayúscula).
- [ ] Usar `et al.` con dos autores (solo desde tres).
- [ ] Mezclar `&` y `y` incorrectamente según el idioma de la cita.
- [ ] Incluir en referencias fuentes que no se citaron.
- [ ] No incluir página en citas textuales.
- [ ] Tablas sin número, título o nota de fuente.

## 7. Cómo aplicar esta revisión
1. Exportar el informe a `.docx` o `.pdf` y subirlo a `TEMA2/01_Informe/`.
2. Recorrer las secciones con la matriz de la parte 5.
3. Marcar cada cita en el texto y buscar su entrada en Referencias.
4. Corregir formato (fuente, interlineado, sangría, orden alfabético).
5. Verificar que las referencias de software incluyan versión y año reales.
6. Hacer una última pasada de ortografía y consistencia terminológica (por ejemplo, "CPython" vs "Python").
