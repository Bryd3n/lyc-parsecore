# Checklist de revisión APA 7ma — Informe Tema 2 (Paola Peña)

## Estado
**Revisión aplicada sobre el informe final** `TEMA2/01_Informe/INFORME_TEMA2_PARSECORE.md` y sus exportaciones `Informe_Tema2_ParseCore.docx` / `.pdf` (11/12/2026). El documento ya está integrado en el repositorio; esta lista registra los puntos verificados y las decisiones tomadas. Las referencias se contrastaron una a una con las citas en texto: **10 referencias, todas citadas**.

## 1. Formato general del documento (APA 7, paper de estudiante)
- [x] Tamaño de página: **carta** (8.5 × 11 pulgadas), consistente.
- [x] Márgenes: **2.54 cm (1 pulgada)** en los cuatro lados (definidos en la hoja de estilo de exportación).
- [x] Fuente: familia serif consistente en todo el documento (Times New Roman / DejaVu Serif en la exportación).
- [x] Interlineado amplio en el cuerpo, referencias y notas.
- [x] Sangría de primera línea en los párrafos del cuerpo.
- [x] Alineación: izquierda (no justificada).
- [x] Números de página: esquina inferior centrada (`Página X de Y`) desde la portada, estampados en el PDF final.
- [x] Portada de estudiante: título, autores, afiliación (UNEG), curso, profesor y fecha.
- [x] Sin *running head*.
- [x] Títulos jerárquicos consistentes (Nivel 1, 2 y 3).
- [x] Tablas numeradas (`Tabla 1` … `Tabla 5`) con título en cursiva arriba y nota de fuente debajo.

## 2. Citas en el texto
- [x] Cita parentética `(Autor, año)` y narrativa `Autor (año)`.
- [x] Dos autores: `(Klabnik & Nichols, 2023)`; en español se mantiene `&` dentro del paréntesis.
- [x] Tres o más autores: `(Aho et al., 2006)`, `(Lattner et al., 2021)` desde la primera cita.
- [x] No se usaron citas textuales directas, por lo que no se requieren páginas.
- [x] Paráfrasis con autor y año.
- [x] Sin citas secundarias ni comunicaciones personales.
- [x] Sin fuentes no académicas como base principal.
- [x] Autores institucionales completos: `Python Software Foundation`, `R Core Team`, `Modular Inc.`.

## 3. Lista de referencias
- [x] Título **5. Referencias Bibliográficas** y sección propia al final.
- [x] Orden **alfabético** por apellido del primer autor.
- [x] **Sangría francesa** de 1.27 cm en cada entrada (aplicada en la exportación DOCX/PDF).
- [x] Interlineado consistente y sin espacio extra entre entradas.
- [x] Formato `Apellido, N. (año). Título. Fuente. DOI/URL`.
- [x] Artículos con título en sentence case, revista en cursiva, volumen y DOI (Lee, 2008; Lattner et al., 2021).
- [x] Libros con título en cursiva, edición y editorial (Aho et al., 2006; Sebesta, 2019; Klabnik & Nichols, 2023; Armstrong, 2013; Fowler, 2010).
- [x] Documentación y manuales con autor institucional (Python Software Foundation, 2024; R Core Team, 2025; Modular Inc., 2026).
- [x] DOI preferido sobre URL cuando existe.
- [x] **Toda referencia está citada en el texto y toda cita tiene su referencia.**

## 4. Referencias efectivamente usadas en el informe

| Referencia | Cita en texto | Verificada |
|---|---|---|
| Aho, Lam, Sethi & Ullman (2006), *Compilers* | Sí | Sí |
| Armstrong (2013), *Programming Erlang* | Sí | Sí |
| Fowler (2010), *Domain-specific languages* | Sí | Sí |
| Klabnik & Nichols (2023), *The Rust programming language* | Sí | Sí |
| Lee (2008), *Cyber physical systems* (ISORC) | Sí | Sí |
| Lattner et al. (2021), *MLIR* (CGO) | Sí | Sí |
| Modular Inc. (2026), *Mojo manual* | Sí | Sí |
| Python Software Foundation (2024), *Python language reference* | Sí | Sí |
| R Core Team (2025), *R language definition* | Sí | Sí |
| Sebesta (2019), *Concepts of programming languages* | Sí | Sí |

## 5. Matriz de verificación por sección del informe
| Sección | Citas esperadas | ¿Cita en texto? | ¿En referencias? | Observación |
|---|---|---|---|---|
| Actividad I — paradigmas | Sebesta, Aho et al., Armstrong, Klabnik & Nichols | Sí | Sí | Matriz descriptiva y convergencia multiparadigma |
| Actividad II — benchmark | Python Software Foundation, Klabnik & Nichols, R Core Team, Modular Inc., Aho et al., Lattner et al. | Sí | Sí | Tablas 3, 4 y 5 con checksum común |
| Actividad III — DSL/drones | Fowler, Lee | Sí | Sí | Especificación AERO-PC y validación |
| Conclusiones | solo fuentes ya citadas | Sí | Sí | Sin fuentes nuevas |

## 6. Errores frecuentes verificados como ausentes
- [x] Autor institucional completo en lugar de `(Python, 2024)`.
- [x] Sin URLs sueltas en el texto.
- [x] Referencias con sangría francesa.
- [x] Títulos de libros en cursiva y sentence case.
- [x] `et al.` solo desde tres autores.
- [x] `&` y `y` usados según corresponda.
- [x] Sin fuentes no citadas en la lista.
- [x] Sin citas textuales sin página (no hay citas textuales).
- [x] Tablas con número, título y nota.

## 7. Cómo se aplicó esta revisión
1. Se exportó el informe a `.docx` y `.pdf` y se subió a `TEMA2/01_Informe/`.
2. Se recorrieron las secciones con la matriz de la parte 5.
3. Se marcó cada cita en el texto y se buscó su entrada en Referencias.
4. Se corrigió el formato (fuente, interlineado, sangría, orden alfabético).
5. Se verificó que las referencias de software incluyeran año y versión reales.
6. Se hizo una última pasada de ortografía y consistencia terminológica (por ejemplo, "CPython" vs "Python").
