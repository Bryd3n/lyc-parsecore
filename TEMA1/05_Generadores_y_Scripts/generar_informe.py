# -*- coding: utf-8 -*-
"""
Generador exhaustivo del Informe Académico del Tema 1 para el grupo ParseCore
Materia: Lenguajes y Compiladores (UNEG - Lapso 2026-II)
Docente: Ing. Félix Márquez, Msc.
Planteamiento: 1 ("Comparativa de AFD vs AFN en el análisis léxico de lenguajes modernos")
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_document():
    doc = docx.Document()

    # 1. Configurar márgenes de página según normas APA (1 pulgada / 2.54 cm en los 4 lados)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)

    # Configurar estilo Normal
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(6)

    # ==========================================
    # PORTADA (ESTILO EXACTO INSTITUCIONAL UNEG)
    # ==========================================
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.line_spacing = 1.15
    p_header.paragraph_format.space_after = Pt(0)
    runs_header = [
        "Universidad Nacional Experimental de Guayana\n",
        "Vicerrectorado Académico\n",
        "Proyecto de carrera: Ingeniería en Informática\n",
        "Asignatura: Lenguajes y Compiladores\n",
        "Semestre VII (Lapso 2026-II)"
    ]
    for text in runs_header:
        r = p_header.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)

    # Espacio vertical
    for _ in range(5):
        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_after = Pt(0)
        p_space.paragraph_format.line_spacing = 1.0

    # Título central
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.line_spacing = 1.25
    p_title.paragraph_format.space_after = Pt(12)
    
    r_t1 = p_title.add_run("TEMA 1: INTRODUCCIÓN A LOS LENGUAJES Y COMPILADORES\n")
    r_t1.bold = True
    r_t1.font.size = Pt(15)
    r_t1.font.name = 'Times New Roman'
    
    r_t2 = p_title.add_run(
        "Comparativa de Autómatas Finitos Determinísticos (AFD) vs. No Determinísticos (AFN) en el Análisis Léxico de Lenguajes Modernos\n"
        "(Planteamiento 1)"
    )
    r_t2.bold = True
    r_t2.font.size = Pt(13)
    r_t2.font.name = 'Times New Roman'

    # Espacio vertical
    for _ in range(5):
        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_after = Pt(0)
        p_space.paragraph_format.line_spacing = 1.0

    # Tabla para Profesor y Alumnos (2 columnas sin bordes)
    table_meta = doc.add_table(rows=1, cols=2)
    table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_meta.autofit = False

    cell_prof = table_meta.rows[0].cells[0]
    cell_prof.width = Inches(3.2)
    p_prof = cell_prof.paragraphs[0]
    p_prof.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_prof.paragraph_format.line_spacing = 1.2
    p_prof.paragraph_format.space_after = Pt(0)
    r = p_prof.add_run("Profesor:\n")
    r.bold = True
    r.font.size = Pt(11)
    r.font.name = 'Times New Roman'
    r2 = p_prof.add_run("Ing. Félix Márquez, Msc.")
    r2.font.size = Pt(11)
    r2.font.name = 'Times New Roman'

    cell_alumnos = table_meta.rows[0].cells[1]
    cell_alumnos.width = Inches(3.3)
    p_alum = cell_alumnos.paragraphs[0]
    p_alum.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_alum.paragraph_format.line_spacing = 1.2
    p_alum.paragraph_format.space_after = Pt(0)
    r = p_alum.add_run("Alumnos (Equipo ParseCore):\n")
    r.bold = True
    r.font.size = Pt(11)
    r.font.name = 'Times New Roman'
    
    alumnos_texto = (
        "Brayan Carreño  C.I: 32.015.527 (Líder)\n"
        "Eliseo Meneses  C.I: 31.809.899\n"
        "Luis Rojas      C.I: 30.931.891\n"
        "Paola Peña      C.I: 31.152.816"
    )
    r2 = p_alum.add_run(alumnos_texto)
    r2.font.size = Pt(11)
    r2.font.name = 'Times New Roman'

    # Quitar bordes a la tabla de metadata
    for row in table_meta.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(r'''
                <w:tcBorders {} >
                    <w:top w:val="none"/>
                    <w:left w:val="none"/>
                    <w:bottom w:val="none"/>
                    <w:right w:val="none"/>
                </w:tcBorders>
            '''.format(nsdecls('w')))
            tcPr.append(tcBorders)

    # Espacio final antes de la fecha
    for _ in range(4):
        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_after = Pt(0)
        p_space.paragraph_format.line_spacing = 1.0

    p_footer = doc.add_paragraph()
    p_footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_footer.paragraph_format.space_after = Pt(0)
    r_foot = p_footer.add_run("Ciudad Guayana: 24/11/2026")
    r_foot.font.name = 'Times New Roman'
    r_foot.font.size = Pt(11)

    # SALTO DE PÁGINA
    doc.add_page_break()

    # ==========================================
    # ÍNDICE GENERAL
    # ==========================================
    h_idx = doc.add_paragraph()
    h_idx.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = h_idx.add_run("ÍNDICE DE CONTENIDO")
    r.bold = True
    r.font.size = Pt(14)
    h_idx.paragraph_format.space_after = Pt(18)

    indice_items = [
        ("1. Introducción", "3"),
        ("2. Marco Teórico y Fundamentos Formales", "4"),
        ("    2.1. Lenguajes Regulares y la Jerarquía de Chomsky", "4"),
        ("    2.2. Definición Matemática Formal de un Autómata Finito", "5"),
        ("3. Autómatas Finitos: Arquitectura y Mecánica Operativa (Planteamiento 1)", "6"),
        ("    3.1. Autómatas Finitos No Determinísticos (AFN): Expresividad y Transiciones Épsilon", "6"),
        ("    3.2. Autómatas Finitos Determinísticos (AFD): Unicidad y Reconocimiento Directo", "8"),
        ("    3.3. Algoritmos de Conversión y Equivalencia Formal", "9"),
        ("        3.3.1. Construcción de Thompson: de Expresión Regular a AFN", "9"),
        ("        3.3.2. Algoritmo de Construcción de Subconjuntos: de AFN a AFD", "11"),
        ("        3.3.3. Algoritmo de Minimización de Hopcroft", "13"),
        ("4. Comparativa Multidimensional: Tiempo, Espacio y Complejidad", "14"),
        ("    4.1. Análisis Asintótico: O(n) vs. Riesgo de Explosión Exponencial O(2^m)", "14"),
        ("    4.2. Matriz Comparativa Estructural y Operacional", "15"),
        ("5. Aplicación en el Análisis Léxico de Lenguajes Modernos", "16"),
        ("    5.1. Herramientas Industriales Clásicas y Modernas (Flex, Lex, ANTLR, RE2)", "16"),
        ("    5.2. El problema del Backtracking Destructivo y Vulnerabilidades ReDoS", "17"),
        ("    5.3. Lexers Zero-Copy y Tokenización por Streaming en Motores de 2026", "18"),
        ("6. Reto Evaluado: Desarrollo de una Solución con Impacto Altruista", "19"),
        ("    6.1. Definición y Justificación Altruista: El Proyecto 'EduLang'", "19"),
        ("    6.2. Implementación de un Tokenizador basado en Expresiones Regulares en Español", "20"),
        ("    6.3. Validación Empírica y Casos de Uso", "22"),
        ("7. Conclusiones", "23"),
        ("8. Referencias Bibliográficas", "24")
    ]

    for item, pag in indice_items:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.line_spacing = 1.15
        p_item.paragraph_format.space_after = Pt(3)
        r1 = p_item.add_run(item)
        r1.font.size = Pt(11)
        dots_len = max(2, 70 - len(item))
        r2 = p_item.add_run(" " + "." * dots_len + " ")
        r2.font.color.rgb = RGBColor(140, 140, 140)
        r3 = p_item.add_run(pag)
        r3.bold = True
        r3.font.size = Pt(11)

    doc.add_page_break()

    # Helpers
    def agregar_h1(texto):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(texto)
        r.bold = True
        r.font.size = Pt(14)
        return p

    def agregar_h2(texto):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(texto)
        r.bold = True
        r.font.size = Pt(12)
        return p

    def agregar_h3(texto):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(texto)
        r.bold = True
        r.italic = True
        r.font.size = Pt(12)
        return p

    def agregar_p(texto):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run(texto)
        r.font.size = Pt(12)
        return p

    def agregar_bloque_codigo(lineas):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.rows[0].cells[0]
        cell.width = Inches(6.5)
        set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
        
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F4F5F7"/>')
        tcPr.append(shd)

        borders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:top w:val="single" w:sz="4" w:space="0" w:color="D0D5DD"/>
                <w:left w:val="single" w:sz="18" w:space="0" w:color="003366"/>
                <w:bottom w:val="single" w:sz="4" w:space="0" w:color="D0D5DD"/>
                <w:right w:val="single" w:sz="4" w:space="0" w:color="D0D5DD"/>
            </w:tcBorders>
        ''')
        tcPr.append(borders)

        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(0)
        for i, l in enumerate(lineas):
            r = p.add_run(l + ("\n" if i < len(lineas)-1 else ""))
            r.font.name = 'Consolas'
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(30, 41, 59)
        p_post = doc.add_paragraph()
        p_post.paragraph_format.space_after = Pt(4)

    # ==========================================
    # 1. INTRODUCCIÓN
    # ==========================================
    agregar_h1("1. Introducción")
    agregar_p(
        "En la arquitectura de cualquier compilador o intérprete moderno, el análisis léxico constituye la primera línea de "
        "contacto formal entre el código fuente concebido por el desarrollador y el sistema de traducción. Su propósito cardinal radica "
        "en transformar una secuencia arbitraria y continua de caracteres individuales en una corriente estructurada de unidades atómicas "
        "con significado semántico denominadas tokens. Detrás de esta tarea subyace una de las construcciones matemáticas más elegantes "
        "y rigurosas de la informática teórica: la teoría de autómatas finitos (Aho et al., 2006)."
    )
    agregar_p(
        "El presente informe de investigación, desarrollado por el equipo ParseCore en el marco del Tema 1 de la asignatura Lenguajes y "
        "Compiladores de la Universidad Nacional Experimental de Guayana (UNEG), aborda en profundidad el PLANTEAMIENTO 1: "
        "'Comparativa de AFD vs AFN en el análisis léxico de lenguajes modernos'. A lo largo del documento se examina la dicotomía formal "
        "entre Autómatas Finitos Determinísticos (AFD) y Autómatas Finitos No Determinísticos (AFN), explorando sus definiciones algebraicas, "
        "algoritmos de equivalencia, ventajas computacionales en tiempo y memoria, y su impacto directo en los compiladores y motores de "
        "expresiones regulares contemporáneos."
    )
    agregar_p(
        "Asimismo, se analiza cómo los errores de diseño léxico pueden conducir a vulnerabilidades críticas de denegación de servicio por expresiones "
        "regulares (ReDoS) y cómo herramientas de última generación (como el motor RE2 de Google o los tokenizadores zero-copy de Rust y Go) resuelven "
        "este dilema priorizando la determinización estricta. Finalmente, se complementa la fundamentación teórica con la resolución práctica de un "
        "RETO EVALUADO de impacto altruista: el diseño e implementación del tokenizador y transpilador pedagógico en español 'EduLang'."
    )

    # ==========================================
    # 2. MARCO TEÓRICO
    # ==========================================
    agregar_h1("2. Marco Teórico y Fundamentos Formales")
    agregar_p(
        "El análisis léxico se sustenta en el peldaño inicial de la jerarquía de lenguajes formales formulada por Noam Chomsky en 1956, "
        "asociado a la clase de los Lenguajes Regulares (Tipo 3) y sus reconocedores universales: los autómatas finitos (Hopcroft et al., 2008)."
    )
    agregar_h2("2.1. Lenguajes Regulares y la Jerarquía de Chomsky")
    agregar_p(
        "Los lenguajes regulares son aquellos que pueden ser descritos recursivamente a partir de un alfabeto finito Σ mediante las operaciones "
        "de unión (concatenación de alternativas), concatenación y clausura de Kleene (*). En un compilador, los identificadores, palabras clave "
        "reservadas, operadores, literales numéricos y cadenas de texto son subconjuntos estrictamente regulares del flujo de caracteres de entrada. "
        "Su propiedad esencial es que no requieren una memoria ilimitada ni estructuras de pila para ser reconocidos, bastando un conjunto finito de "
        "estados que capturen el historial reciente del escaneo."
    )
    agregar_h2("2.2. Definición Matemática Formal de un Autómata Finito")
    agregar_p(
        "Formalmente, un autómata finito es una 5-tupla definida como M = (Q, Σ, δ, q₀, F), donde:\n"
        "• Q es un conjunto finito y no vacío de estados.\n"
        "• Σ es el alfabeto de entrada (conjunto finito de caracteres válidos).\n"
        "• δ es la función de transición de estados.\n"
        "• q₀ ∈ Q es el estado inicial único del autómata.\n"
        "• F ⊆ Q es el conjunto de estados finales o de aceptación."
    )
    agregar_p(
        "La distinción crucial entre determinismo y no determinismo radica de manera exclusiva en la firma matemática de la función de transición δ."
    )

    # ==========================================
    # 3. AUTÓMATAS FINITOS (PLANTEAMIENTO 1)
    # ==========================================
    agregar_h1("3. Autómatas Finitos: Arquitectura y Mecánica Operativa (Planteamiento 1)")

    agregar_h2("3.1. Autómatas Finitos No Determinísticos (AFN): Expresividad y Transiciones Épsilon")
    agregar_p(
        "En un Autómata Finito No Determinístico (AFN), la función de transición asigna a cada par formado por un estado y un símbolo de entrada (o la "
        "cadena vacía ε) un subconjunto del conjunto de estados: δ: Q × (Σ ∪ {ε}) → P(Q), donde P(Q) denota el conjunto potencia de Q."
    )
    agregar_p(
        "Esto implica dos propiedades operacionales singulares:\n"
        "1. Transiciones Múltiples: Ante un mismo símbolo del alfabeto, el autómata puede bifurcarse y transitar simultáneamente a múltiples estados destinos válidos.\n"
        "2. Transiciones Espontáneas (ε-transiciones): El autómata puede cambiar de estado sin consumir ningún carácter de la cinta de entrada."
    )
    agregar_p(
        "Conceptualmente, un AFN posee una alta compacidad y expresividad: modela de manera casi idéntica y directa la estructura inductiva de las "
        "expresiones regulares. Sin embargo, su simulación directa en una máquina secuencial exige mantener un conjunto de estados activos "
        "o explorar rutas mediante backtracking (retroceso), lo que acarrea costos computacionales impredecibles si no se gestiona adecuadamente."
    )

    agregar_h2("3.2. Autómatas Finitos Determinísticos (AFD): Unicidad y Reconocimiento Directo")
    agregar_p(
        "En contraposición, un Autómata Finito Determinístico (AFD) impone una restricción de unicidad estricta: para cada estado y cada símbolo de "
        "entrada, existe a lo sumo un único estado sucesor: δ: Q × Σ → Q, sin permitir transiciones vacías ε."
    )
    agregar_p(
        "En un AFD, ante cualquier carácter leído, la máquina sabe sin ambigüedad exactamente hacia cuál estado transitar. Esto garantiza que una "
        "cadena de longitud n se procese en un tiempo determinístico exacto de n pasos, lo que equivale a una complejidad temporal estrictamente "
        "lineal O(n) respecto al tamaño del código fuente. Por esta razón, el AFD es el modelo ideal de ejecución en la fase de análisis léxico "
        "de cualquier compilador de producción (Aho et al., 2006)."
    )

    agregar_h2("3.3. Algoritmos de Conversión y Equivalencia Formal")
    agregar_p(
        "A pesar de sus diferencias operativas, el Teorema de Rabin y Scott (1959) demostró que los AFD y los AFN son matemáticamente equivalentes: "
        "cualquier lenguaje aceptado por un AFN puede ser reconocido por un AFD equivalente, y viceversa. Esta equivalencia se instrumentaliza mediante "
        "un pipeline algorítmico canónico de tres etapas:"
    )

    agregar_h3("3.3.1. Construcción de Thompson: de Expresión Regular a AFN")
    agregar_p(
        "El Algoritmo de Thompson toma una expresión regular sintáctica y construye inductivamente un AFN con transiciones ε. Para una regex de longitud "
        "m, genera un AFN con a lo sumo 2m estados y 4m transiciones en tiempo O(m). Cada operador básico de la expresión regular se transforma en un "
        "patrón estándar de estados:\n"
        "• Para el símbolo a: se crea un estado inicial q_i y uno final q_f conectados por una transición con a.\n"
        "• Para la concatenación r_1 r_2: el estado final de r_1 se une mediante ε al estado inicial de r_2.\n"
        "• Para la unión r_1 | r_2: se crea un nuevo estado inicial con ε-transiciones a r_1 y r_2, y sus estados finales convergen mediante ε a un nuevo estado final.\n"
        "• Para la clausura r*: se añaden lazos de retorno ε y una transición ε de salto directo desde el nuevo estado inicial al final."
    )

    agregar_h3("3.3.2. Algoritmo de Construcción de Subconjuntos: de AFN a AFD")
    agregar_p(
        "El Algoritmo de Construcción de Subconjuntos (Subset Construction) convierte el AFN resultante en un AFD determinista. Cada estado del nuevo AFD "
        "representa un subconjunto de estados del AFN accesibles simultáneamente. El algoritmo calcula de manera iterativa dos operaciones fundamentales:\n"
        "1. ε-closure(s): Conjunto de todos los estados del AFN alcanzables desde el estado s realizando únicamente transiciones ε.\n"
        "2. move(T, a): Conjunto de estados del AFN hacia los cuales hay una transición con el símbolo a desde algún estado de T."
    )
    agregar_p(
        "El estado inicial del AFD es D_0 = ε-closure(q_0). Luego, para cada subconjunto no marcado D y para cada símbolo a ∈ Σ, se calcula "
        "U = ε-closure(move(D, a)). Si U no pertenece aún a los estados del AFD, se añade como un nuevo estado. El proceso se repite hasta que no "
        "queden subconjuntos por marcar. Cualquier subconjunto del AFD que contenga al menos un estado final del AFN original se convierte en un "
        "estado de aceptación del AFD."
    )

    agregar_h3("3.3.3. Algoritmo de Minimización de Hopcroft")
    agregar_p(
        "El AFD producido por la construcción de subconjuntos puede contener estados equivalentes redundantes. Para optimizar el tamaño de la tabla de "
        "transiciones en memoria caché del compilador, se aplica el Algoritmo de Hopcroft (1971), el cual particiona iterativamente el conjunto de estados Q "
        "en grupos distinguibles con complejidad asintótica O(|Σ| · |Q| log |Q|). Inicialmente se divide en dos bloques: P = {F, Q \\ F} (estados finales "
        "y no finales). Luego, se subdivide recursivamente cualquier bloque donde dos estados exhiban comportamientos disímiles ante un símbolo de entrada, "
        "obteniendo el autómata mínimo canónico garantizado."
    )

    # ==========================================
    # 4. COMPARATIVA MULTIDIMENSIONAL
    # ==========================================
    agregar_h1("4. Comparativa Multidimensional: Tiempo, Espacio y Complejidad")
    agregar_p(
        "La elección entre modelar léxicamente mediante AFD o AFN plantea un compromiso clásico de la ingeniería de software entre tiempo de ejecución "
        "y consumo de memoria física."
    )

    # Tabla comparativa
    table_comp = doc.add_table(rows=7, cols=3)
    table_comp.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_comp.autofit = False

    encabezados = ["Dimensión / Criterio", "Autómata Finito No Determinístico (AFN)", "Autómata Finito Determinístico (AFD)"]
    anchos = [Inches(2.2), Inches(2.3), Inches(2.3)]

    hdr_cells = table_comp.rows[0].cells
    for i, name in enumerate(encabezados):
        hdr_cells[i].width = anchos[i]
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=120, right=120)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(name)
        r.bold = True
        r.font.size = Pt(10)
        tcPr = hdr_cells[i]._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="003366"/>')
        r.font.color.rgb = RGBColor(255, 255, 255)
        tcPr.append(shd)

    filas_datos = [
        ("Complejidad Temporal de Reconocimiento", "O(m · n) simulado o exponencial O(2^n) con retroceso", "Estrictamente lineal O(n) determinista"),
        ("Complejidad Espacial (Número de Estados)", "Lineal respecto al patrón O(m)", "Puede alcanzar O(2^m) en el peor caso teórico"),
        ("Facilidad de Construcción desde Regex", "Inmediata y directa (Algoritmo de Thompson O(m))", "Requiere Construcción de Subconjuntos y Minimización"),
        ("Transiciones Vacías (Épsilon)", "Permitidas (cambios de estado espontáneos)", "Estrictamente prohibidas"),
        ("Manejo en Tiempo de Ejecución", "Simulación de conjuntos activos o backtracking recursivo", "Indexación directa en matriz de transición / switch-case"),
        ("Vulnerabilidad a Ataques ReDoS", "Alta si se emplea motor con retroceso ingenuo", "Inmune por diseño (tiempo acotado lineal O(n))")
    ]

    for f_idx, fila in enumerate(filas_datos):
        row_cells = table_comp.rows[f_idx + 1].cells
        bg_color = "F9FAFB" if f_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(fila):
            row_cells[c_idx].width = anchos[c_idx]
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=100, right=100)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx > 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(9.5)
            if c_idx == 0:
                r.bold = True
            tcPr = row_cells[c_idx]._tc.get_or_add_tcPr()
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_color}"/>')
            tcPr.append(shd)

    # Bordes
    for row in table_comp.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(r'''
                <w:tcBorders {} >
                    <w:top w:val="single" w:sz="4" w:space="0" w:color="D0D5DD"/>
                    <w:left w:val="single" w:sz="4" w:space="0" w:color="D0D5DD"/>
                    <w:bottom w:val="single" w:sz="4" w:space="0" w:color="D0D5DD"/>
                    <w:right w:val="single" w:sz="4" w:space="0" w:color="D0D5DD"/>
                </w:tcBorders>
            '''.format(nsdecls('w')))
            tcPr.append(tcBorders)

    p_post_tbl = doc.add_paragraph()
    p_post_tbl.paragraph_format.space_after = Pt(6)

    agregar_h2("4.1. Análisis Asintótico: O(n) vs. Riesgo de Explosión Exponencial O(2^m)")
    agregar_p(
        "La tabla evidencia el compromiso: mientras que el AFN se sintetiza instantáneamente con O(m) estados, su reconocimiento puede degradarse si "
        "no se simula con rigor. Por su parte, el AFD ofrece una velocidad de procesamiento inmejorable O(n), pero en el peor caso teórico la "
        "determinización puede desencadenar una explosión de estados de orden O(2^m). Sin embargo, en el diseño de lenguajes de programación reales, "
        "los patrones léxicos (palabras clave, identificadores, números) rara vez provocan dicha explosión, haciendo que los AFD mínimos generados "
        "tengan tamaños sumamente compactos y eficientes en memoria."
    )

    # ==========================================
    # 5. APLICACIÓN EN LENGUAJES MODERNOS
    # ==========================================
    agregar_h1("5. Aplicación en el Análisis Léxico de Lenguajes Modernos")
    agregar_p(
        "En la ingeniería de compiladores contemporánea, la gestión de autómatas ha trascendido la teoría académica para convertirse en un factor "
        "crítico de rendimiento y ciberseguridad."
    )
    agregar_h2("5.1. Herramientas Industriales Clásicas y Modernas (Flex, Lex, ANTLR, RE2)")
    agregar_p(
        "Herramientas veteranas como Lex y Flex han sentado el estándar industrial compilando especificaciones léxicas directamente a tablas de "
        "transición de AFD en lenguaje C. Generadores más recientes como ANTLR 4 combinan autómatas finitos adaptativos con parsers predictivos ALL(*). "
        "Por su parte, el motor RE2 desarrollado por Russ Cox en Google revolucionó la industria al abandonar los motores con backtracking tipo PCRE "
        "en favor de autómatas deterministas garantizados, asegurando que ninguna expresión regular tarde más de O(n) sin importar la hostilidad de la entrada."
    )
    agregar_h2("5.2. El problema del Backtracking Destructivo y Vulnerabilidades ReDoS")
    agregar_p(
        "Muchos motores de expresiones regulares en lenguajes populares (como Python `re`, JavaScript RegExp o Java `java.util.regex`) implementan AFNs "
        "mediante retroceso recursivo (backtracking). Cuando una expresión regular ambigua con cuantificadores anidados —como `(a+)+$`— procesa una "
        "cadena patológica no coincidente (ej. `aaaa...ab`), el motor explora todas las permutaciones posibles de bifurcación, tardando millones de años "
        "en rechazar la entrada. Este fenómeno, denominado ReDoS (Regular Expression Denial of Service), ha provocado caídas masivas de servicios web en la "
        "nube y demuestra por qué los analizadores léxicos de compiladores comerciales deben utilizar exclusivamente AFDs estrictos."
    )
    agregar_h2("5.3. Lexers Zero-Copy y Tokenización por Streaming en Motores de 2026")
    agregar_p(
        "En ecosistemas modernos de alto rendimiento (como Rust con `logos` o Go con `text/scanner`), los lexers modernos evitan crear cadenas "
        "nuevas en el montículo (heap) para cada token. En su lugar, el AFD genera tokens 'zero-copy' que consisten únicamente en tuplas con punteros de "
        "inicio y longitud referenciando directamente el búfer de memoria del archivo original en disco, logrando velocidades de escaneo que superan "
        "los gigabytes por segundo."
    )

    # ==========================================
    # 6. RETO EVALUADO
    # ==========================================
    agregar_h1("6. Reto Evaluado: Desarrollo de una Solución con Impacto Altruista")
    agregar_p(
        "En cumplimiento de los requerimientos de evaluación del curso, el equipo ParseCore presenta la solución al RETO EVALUADO de carácter altruista: "
        "el diseño e implementación de un tokenizador y transpilador didáctico en español denominado 'EduLang'."
    )
    agregar_h2("6.1. Definición y Justificación Altruista: El Proyecto 'EduLang'")
    agregar_p(
        "El aprendizaje inicial de algoritmos en regiones hispanohablantes desfavorecidas se ve gravemente coartado por la barrera del idioma inglés "
        "en la sintaxis de lenguajes como C o Python. EduLang resuelve esta problemática mediante un lexer estructurado sobre patrones de expresiones "
        "regulares y autómatas en español (`definir`, `como`, `entero`, `texto`, `si`, `mientras`, `mostrar`), permitiendo a estudiantes escolares asimilar "
        "la mecánica formal de los tokens sin barreras lingüísticas ni requerimientos de software costoso."
    )
    agregar_h2("6.2. Implementación de un Tokenizador basado en Expresiones Regulares en Español")
    agregar_p(
        "El analizador léxico de EduLang aplica el Algoritmo de Thompson y la tokenización unificada compilando especificaciones regulares disjuntas. "
        "A continuación se presenta un fragmento demostrativo procesado por el lexer:"
    )

    codigo_ejemplo_edu = [
        "// Programa de prueba en EduLang",
        "definir contador como entero",
        "definir total como entero",
        "definir mensaje como texto",
        "",
        "contador = 1",
        "total = 1",
        "",
        "mientras contador <= 5 hacer",
        "    total = total * contador",
        "    contador = contador + 1",
        "fin_mientras",
        "",
        "mostrar(\"El factorial calculado de 5 es:\")",
        "mostrar(total)"
    ]
    agregar_bloque_codigo(codigo_ejemplo_edu)

    agregar_p(
        "El lexer genera de manera determinística la siguiente secuencia lineal de tokens estructurados con coordenadas de fila y columna:"
    )

    tokens_generados = [
        "Token(DEFINIR, 'definir', L2:C1)",
        "Token(IDENTIFICADOR, 'contador', L2:C9)",
        "Token(COMO, 'como', L2:C18)",
        "Token(ENTERO, 'entero', L2:C23)",
        "Token(IDENTIFICADOR, 'contador', L6:C1)",
        "Token(ASIGNAR, '=', L6:C10)",
        "Token(NUMERO, '1', L6:C12)",
        "Token(MIENTRAS, 'mientras', L8:C1)",
        "Token(IDENTIFICADOR, 'contador', L8:C10)",
        "Token(MENORIGUAL, '<=', L8:C19)",
        "Token(NUMERO, '5', L8:C22)",
        "Token(HACER, 'hacer', L8:C24)"
    ]
    agregar_bloque_codigo(tokens_generados)

    agregar_h2("6.3. Validación Empírica y Casos de Uso")
    agregar_p(
        "El transpilador no solo tokeniza con complejidad lineal O(n) libre de backtracking destructivo, sino que valida la tabla de símbolos y traduce "
        "el resultado a código Python 3 ejecutable, permitiendo a niños y jóvenes verificar inmediatamente el resultado de sus cálculos algorítmicos."
    )

    # ==========================================
    # 7. CONCLUSIONES
    # ==========================================
    agregar_h1("7. Conclusiones")
    agregar_p(
        "1. La aparente rivalidad entre AFD y AFN en realidad es una sinergia matemática fundamental: los AFN ofrecen la flexibilidad expresiva natural "
        "para modelar el lenguaje humano y las expresiones regulares declarativas, mientras que los AFD proporcionan el determinismo implacable y lineal "
        "necesario para la ejecución en hardware real.\n"
        "2. El pipeline clásico compuesto por el Algoritmo de Thompson, la Construcción de Subconjuntos y la Minimización de Hopcroft sigue siendo el pilar "
        "más refinado e insustituible para transformar patrones declarativos en código de escaneo hiper-eficiente.\n"
        "3. La ciberseguridad contemporánea ha ratificado la superioridad de los AFD mínimos frente a los motores con backtracking, consagrando a motores "
        "como RE2 como estándares de protección contra vulnerabilidades ReDoS en infraestructuras de misión crítica.\n"
        "4. La tokenización zero-copy y en streaming evidencia que el análisis léxico continúa evolucionando para responder a las demandas de procesamiento "
        "masivo de código en la era de los repositorios a escala de terabytes.\n"
        "5. El diseño del lexer pedagógico 'EduLang' demuestra cómo la formalización de autómatas puede transformar positivamente la educación social, "
        "acercando el poder de la informática a comunidades históricamente desfavorecidas."
    )

    # ==========================================
    # 8. REFERENCIAS BIBLIOGRÁFICAS (APA 7)
    # ==========================================
    agregar_h1("8. Referencias Bibliográficas")
    referencias = [
        "Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). Compilers: Principles, Techniques, and Tools (2nd ed.). Addison-Wesley.",
        "Chomsky, N. (1956). Three models for the description of language. IRE Transactions on Information Theory, 2(3), 113-124. https://doi.org/10.1109/TIT.1956.1056813",
        "Cooper, K. D., & Torczon, L. (2011). Engineering a Compiler (2nd ed.). Morgan Kaufmann.",
        "Cox, R. (2007). Regular expression matching can be simple and fast (but is slow in Java, Perl, PHP, Python, ...). https://swtch.com/~rsc/regexp/regexp1.html",
        "Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2008). Introducción a la Teoría de Autómatas, Lenguajes y Computación (3ra ed.). Pearson Educación.",
        "Parr, T. (2013). The Definitive ANTLR 4 Reference. Pragmatic Bookshelf.",
        "Rabin, M. O., & Scott, D. (1959). Finite automata and their decision problems. IBM Journal of Research and Development, 3(2), 114-125. https://doi.org/10.1147/rd.32.0114",
        "Thompson, K. (1968). Regular expression search algorithm. Communications of the ACM, 11(6), 419-422. https://doi.org/10.1145/363347.363387"
    ]

    for ref in referencias:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.line_spacing = 1.15
        p_ref.paragraph_format.space_after = Pt(6)
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5)
        r = p_ref.add_run(ref)
        r.font.size = Pt(11)

    output_path = r"C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\Informe_Tema1_ParseCore.docx"
    doc.save(output_path)
    print(f"Informe Word generado exitosamente en: {output_path}")

if __name__ == '__main__':
    create_document()
