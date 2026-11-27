# -*- coding: utf-8 -*-
"""
Generador del Guion Oficial de Defensa en Word (.docx) y PDF para el equipo ParseCore
Materia: Lenguajes y Compiladores (UNEG - Lapso 2026-II)
Docente: Ing. Félix Márquez, Msc.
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

def create_guion_docx():
    doc = docx.Document()

    # Márgenes 1 pulgada
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)

    # Estilo Normal
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(11.5)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.25
    normal_style.paragraph_format.space_after = Pt(4)

    # Encabezado institucional
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.line_spacing = 1.15
    p_header.paragraph_format.space_after = Pt(0)
    runs_header = [
        "Universidad Nacional Experimental de Guayana\n",
        "Vicerrectorado Académico • Coordinación de Ingeniería en Informática\n",
        "Lenguajes y Compiladores • Semestre VII (Lapso 2026-II)\n",
        "Profesor: Ing. Félix Márquez, Msc."
    ]
    for text in runs_header:
        r = p_header.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(100, 116, 139)

    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(14)
    p_title.paragraph_format.space_after = Pt(4)
    r_t1 = p_title.add_run("GUION OFICIAL DE EXPOSICIÓN (VIDEO DE DEFENSA)\n")
    r_t1.bold = True
    r_t1.font.size = Pt(15)
    r_t1.font.color.rgb = RGBColor(0, 51, 102)

    r_t2 = p_title.add_run("Tema 1: Comparativa de AFD vs. AFN en el Análisis Léxico de Lenguajes Modernos\n(Planteamiento 1 • Ponderación: 10 Puntos)")
    r_t2.bold = True
    r_t2.font.size = Pt(12)
    r_t2.font.color.rgb = RGBColor(51, 65, 85)

    p_team = doc.add_paragraph()
    p_team.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_team.paragraph_format.space_after = Pt(12)
    r_team = p_team.add_run("Equipo ParseCore: \"Estructurando la sintaxis, optimizando la ejecución\"")
    r_team.italic = True
    r_team.font.size = Pt(11)
    r_team.font.color.rgb = RGBColor(71, 85, 105)

    # Tabla resumen de participación
    table_meta = doc.add_table(rows=5, cols=4)
    table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_meta.autofit = False

    encabezados = ["Expositor", "C.I. / Sección", "Parte Asignada", "Diapositivas"]
    anchos = [Inches(1.8), Inches(1.4), Inches(2.2), Inches(1.1)]

    for idx, name in enumerate(encabezados):
        cell = table_meta.rows[0].cells[idx]
        cell.width = anchos[idx]
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(name)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(255, 255, 255)
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="003366"/>')
        tcPr.append(shd)

    filas = [
        ("Brayan Carreño (Líder)", "32.015.527 (Sec. 01)", "Parte 1: Fundamentos Formales y Chomsky", "Diapos 1 a 4"),
        ("Eliseo Meneses", "31.809.899 (Sec. 03)", "Parte 2: AFN vs. AFD y Pipeline Rabin-Scott", "Diapos 5 y 6"),
        ("Luis Rojas", "30.931.891 (Sec. 01)", "Parte 3: Matriz de Complejidad y Caché", "Diapos 7 y 8"),
        ("Paola Peña", "31.152.816 (Sec. 01)", "Parte 4: Herramientas, ReDoS y Conclusiones", "Diapos 9 a 12")
    ]

    for f_idx, fila in enumerate(filas):
        row_cells = table_meta.rows[f_idx + 1].cells
        bg_color = "F8FAFC" if f_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(fila):
            row_cells[c_idx].width = anchos[c_idx]
            set_cell_margins(row_cells[c_idx], top=60, bottom=60, left=100, right=100)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx != 3 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(9.5)
            if c_idx == 0:
                r.bold = True
            tcPr = row_cells[c_idx]._tc.get_or_add_tcPr()
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_color}"/>')
            tcPr.append(shd)

    for row in table_meta.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(r'''
                <w:tcBorders {} >
                    <w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
                    <w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
                    <w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
                    <w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
                </w:tcBorders>
            '''.format(nsdecls('w')))
            tcPr.append(tcBorders)

    p_sep = doc.add_paragraph()
    p_sep.paragraph_format.space_after = Pt(8)

    # Helper para cajas de orador
    def agregar_bloque_orador(num, nombre, ci, diapos, tiempo, texto_discurso, consejos):
        # Cabecera de orador
        table_hdr = doc.add_table(rows=1, cols=1)
        table_hdr.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell_h = table_hdr.rows[0].cells[0]
        cell_h.width = Inches(6.5)
        set_cell_margins(cell_h, top=80, bottom=80, left=140, right=140)
        tcPr = cell_h._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="0F172A"/>')
        tcPr.append(shd)
        p = cell_h.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(f"BLOQUE {num}: {nombre.upper()} ({ci})\n")
        r.bold = True
        r.font.size = Pt(11)
        r.font.color.rgb = RGBColor(0, 210, 255) # Cyan
        r2 = p.add_run(f"Diapositivas: {diapos}   |   Tiempo sugerido: {tiempo}")
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = RGBColor(226, 232, 240)

        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_after = Pt(4)

        # Caja de discurso
        table_d = doc.add_table(rows=1, cols=1)
        table_d.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell_d = table_d.rows[0].cells[0]
        cell_d.width = Inches(6.5)
        set_cell_margins(cell_d, top=100, bottom=100, left=140, right=140)
        tcPr_d = cell_d._tc.get_or_add_tcPr()
        shd_d = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>')
        tcPr_d.append(shd_d)
        borders_d = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
                <w:left w:val="single" w:sz="18" w:space="0" w:color="003366"/>
                <w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
                <w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
            </w:tcBorders>
        ''')
        tcPr_d.append(borders_d)

        p_d = cell_d.paragraphs[0]
        p_d.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_d.paragraph_format.line_spacing = 1.25
        p_d.paragraph_format.space_after = Pt(0)

        for line in texto_discurso:
            if line.startswith("["):
                # Indicación de diapositiva / acción
                p_act = cell_d.add_paragraph()
                p_act.paragraph_format.space_before = Pt(6)
                p_act.paragraph_format.space_after = Pt(2)
                r_act = p_act.add_run(line)
                r_act.bold = True
                r_act.font.size = Pt(10)
                r_act.font.color.rgb = RGBColor(2, 132, 199) # Azul vibrante
            else:
                p_txt = cell_d.add_paragraph()
                p_txt.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p_txt.paragraph_format.space_after = Pt(4)
                r_txt = p_txt.add_run(line)
                r_txt.font.size = Pt(11)
                r_txt.font.color.rgb = RGBColor(15, 23, 42)

        # Consejos
        p_tip = doc.add_paragraph()
        p_tip.paragraph_format.space_before = Pt(4)
        p_tip.paragraph_format.space_after = Pt(12)
        r_t = p_tip.add_run("💡 Consejos de Exposición: ")
        r_t.bold = True
        r_t.font.size = Pt(9.5)
        r_t.font.color.rgb = RGBColor(217, 119, 6) # Ámbar
        r_t2 = p_tip.add_run(consejos)
        r_t2.font.size = Pt(9.5)
        r_t2.font.color.rgb = RGBColor(71, 85, 105)

    # 1. BRAYAN
    discurso_brayan = [
        "[Proyectar Diapositiva 1 - Portada]",
        "\"Un cordial saludo para nuestro profesor, el Ingeniero Félix Márquez, y para todos los presentes. Mi nombre es Brayan Carreño, líder del equipo ParseCore, integrado por mis compañeros Eliseo Meneses, Luis Rojas, Paola Peña y mi persona, bajo nuestro eslogan de trabajo: 'Estructurando la sintaxis, optimizando la ejecución'.\"",
        "[Cambiar a Diapositiva 2 - Agenda de 4 Bloques]",
        "\"En esta oportunidad, formalizamos la defensa del Planteamiento 1, correspondiente a la 'Comparativa de Autómatas Finitos Determinísticos versus No Determinísticos en el análisis léxico de los lenguajes modernos'. Hemos estructurado nuestra presentación en cuatro bloques técnicos: fundamentos formales y jerarquía de Chomsky, divergencia matemática y algoritmos de equivalencia, análisis multidimensional de complejidad y rendimiento en caché, e impacto directo en compiladores industriales y ciberseguridad.\"",
        "[Cambiar a Diapositiva 3 - Mecánica del Lexer y Chomsky]",
        "\"Para comprender este debate, debemos ubicarnos en la primera barrera defensiva de cualquier compilador: la fase de análisis léxico o scanning. El compilador no recibe árboles ni estructuras lógicas de inmediato; recibe una corriente bidimensional, plana y desestructurada de caracteres individuales. La misión matemática del analizador léxico es procesar esa corriente lineal y transformarla en una secuencia ordenada de unidades atómicas con significado formal, denominadas tokens, cuya tupla define su categoría léxica, su lexema concreto y sus coordenadas de fila y columna.\"",
        "\"En la célebre Jerarquía de Lenguajes Formales de Noam Chomsky, esta etapa pertenece estrictamente a los Lenguajes de Tipo 3 o Lenguajes Regulares. A diferencia del análisis sintáctico que requiere autómatas con pila para gestionar el anidamiento de expresiones y bloques de código, los patrones léxicos —tales como palabras clave reservadas, identificadores o constantes numéricas— no requieren memoria ilimitada. Basta un conjunto finito de estados que memorice el historial inmediato de caracteres leídos.\"",
        "[Cambiar a Diapositiva 4 - La 5-Tupla Matemática]",
        "\"Matemáticamente, todo reconocedor léxico se define como un autómata finito formalizado por una 5-tupla canónica: M = (Q, Sigma, delta, q_0, F), donde Q representa el conjunto finito de estados, Sigma es el alfabeto de entrada, q_0 es el estado inicial único y F es el subconjunto de estados de aceptación.\"",
        "\"Y es precisamente aquí donde nace el núcleo de nuestra investigación: el cuarto elemento de esta tupla, la función de transición delta. La forma en que definamos algebraicamente esta función marcará la frontera entre el no determinismo exploratorio del AFN y la velocidad matemática lineal del AFD. Para profundizar en esta divergencia, le cedo la palabra a mi compañero Eliseo Meneses.\""
    ]
    agregar_bloque_orador(
        1, "Brayan Carreño", "C.I. 32.015.527", "Diapositivas 1 a 4", "3.0 Minutos",
        discurso_brayan,
        "Mantén contacto visual con la cámara al saludar. Pronuncia con claridad el eslogan del equipo. En la diapositiva 4, señala cada elemento de la 5-tupla con seguridad."
    )

    # 2. ELISEO
    discurso_eliseo = [
        "[Mantener Diapositiva 5 - Anatomía de la Función Delta]",
        "\"Muchas gracias, Brayan. Saludos al profesor y a la audiencia. Mi nombre es Eliseo Meneses, y continuando con el hilo formal de nuestra investigación, nos adentraremos en la anatomía de los dos grandes modelos de autómatas.\"",
        "\"Como bien introdujo Brayan, la diferencia entre un AFN y un AFD no es de capacidad teórica de reconocimiento, sino de determinismo operacional en su función delta.\"",
        "\"En un Autómata Finito No Determinístico (AFN), la función mapea hacia el conjunto potencia de estados: delta: Q x (Sigma union {epsilon}) -> P(Q). Esto le otorga dos propiedades operacionales singulares: primero, la bifurcación simultánea, donde ante un mismo carácter de entrada el autómata puede transitar a múltiples estados destinos a la vez; y segundo, las transiciones espontáneas o transiciones épsilon (epsilon), que le permiten saltar de estado sin consumir ningún carácter de la cinta de entrada. Esto lo hace sumamente expresivo para modelar directamente expresiones regulares, pero muy costoso de ejecutar en computadoras secuenciales.\"",
        "\"Por el contrario, el Autómata Finito Determinístico (AFD) impone una regla implacable: delta: Q x Sigma -> Q. No existen transiciones vacías y ante un par estado-símbolo solo existe a lo sumo un único camino posible. Esto convierte al AFD en una máquina predecible que procesa el código en tiempo de reloj determinista.\"",
        "[Cambiar a Diapositiva 6 - Pipeline de Rabin y Scott]",
        "\"Ahora bien, ¿cómo conectamos la expresividad humana con la máquina determinista? Gracias al Teorema de Rabin y Scott, sabemos que ambos autómatas son formalmente equivalentes. En la práctica, todo compilador moderno sigue una cadena algorítmica de tres fases:\"",
        "\"1. Primero, la Construcción de Thompson: Convierte la expresión regular declarada por el programador en un AFN con transiciones épsilon en tiempo lineal O(m) proporcional al tamaño del patrón regular.\"",
        "\"2. Segundo, el Algoritmo de Construcción de Subconjuntos (Subset Construction): Elimina el no determinismo agrupando los estados alcanzables mediante clausuras épsilon. Cada estado resultante en el AFD representa un conjunto activo de estados del AFN.\"",
        "\"3. Y tercero, la Minimización de Hopcroft: Un AFD generado puede tener estados redundantes. Hopcroft particiona iterativamente los estados con complejidad O(|Sigma| * |Q| log |Q|), logrando el autómata mínimo absoluto garantizado.\"",
        "\"Para analizar cómo impacta esta transformación en la memoria RAM y el tiempo de CPU, los dejo con mi compañero Luis Rojas.\""
    ]
    agregar_bloque_orador(
        2, "Eliseo Meneses", "C.I. 31.809.899", "Diapositivas 5 y 6", "3.0 Minutos",
        discurso_eliseo,
        "Enfatiza la diferencia entre 'bifurcación' y 'unicidad'. En la diapositiva 6, menciona con claridad los 3 pasos: Thompson, Subconjuntos y Hopcroft."
    )

    # 3. LUIS
    discurso_luis = [
        "[Mantener Diapositiva 7 - Matriz Comparativa de Rendimiento]",
        "\"Buenas tardes a todos, mi nombre es Luis Rojas. A continuación, analizaremos la confrontación cuantitativa entre ambos modelos: el compromiso clásico de la ingeniería entre tiempo de procesamiento y consumo de memoria.\"",
        "\"En la matriz que observan en pantalla se resume la esencia de nuestra comparativa:\"",
        "\"Desde la perspectiva de la complejidad temporal, el AFD es imbatible: su reconocimiento se ejecuta en tiempo estrictamente lineal O(n), donde n es la cantidad de caracteres del archivo. No importa cuán complejo sea el lenguaje, el AFD no duda ni retrocede. En contraste, un AFN simulado requiere tiempo O(m * n) manteniendo conjuntos activos de estados, o lo que es peor, si se implementa mediante retroceso recursivo o backtracking, su tiempo puede degenerar en órdenes exponenciales.\"",
        "\"Sin embargo, el precio del AFD se paga en la complejidad espacial. Mientras el AFN ocupa un espacio lineal y predecible O(m) proporcional a la expresión regular, el proceso de construcción de subconjuntos del AFD tiene un límite superior teórico en el peor caso de O(2^m) estados. Afortunadamente, en los lenguajes de programación reales, las palabras clave e identificadores son disjuntos, por lo que la explosión de estados casi nunca se manifiesta en la práctica.\"",
        "[Cambiar a Diapositiva 8 - Implementación Física en Memoria y Caché]",
        "\"¿Cómo se traduce esto físicamente en la memoria de un procesador moderno? Existen dos arquitecturas fundamentales:\"",
        "\"La primera es mediante Tablas de Transición Bidimensionales: matrices indexadas donde el estado actual y el carácter determinan en una sola lectura O(1) el nuevo estado. Aunque son matrices dispersas, herramientas como Flex aplican compresión de vectores para que quepan íntegramente en la memoria caché L1 del procesador, evitando cuellos de botella con la memoria RAM.\"",
        "\"La segunda es el Autómata Compilado Directo: donde el generador emite sentencias switch y etiquetas de salto directo en código nativo o C. Esto permite que el Predictor de Ramas por Hardware de los procesadores modernos anticipe las transiciones, logrando analizar cientos de miles de líneas de código en cuestión de milisegundos.\"",
        "\"A continuación, mi compañera Paola Peña explicará cómo estas decisiones teóricas impactan directamente en la ciberseguridad y en las herramientas de compilación modernas.\""
    ]
    agregar_bloque_orador(
        3, "Luis Rojas", "C.I. 30.931.891", "Diapositivas 7 y 8", "3.0 Minutos",
        discurso_luis,
        "Explica con tono pausado los contrastes de la tabla. Al hablar de la memoria caché L1, resalta cómo la compresión de tablas evita retardos en el procesador."
    )

    # 4. PAOLA
    discurso_paola = [
        "[Mantener Diapositiva 9 - Herramientas Industriales y RE2]",
        "\"Muchas gracias, Luis. Un saludo al profesor Félix Márquez y a mis compañeros. Mi nombre es Paola Peña, y para concluir nuestra defensa abordaremos las aplicaciones contemporáneas de los autómatas y su impacto en la ciberseguridad.\"",
        "\"Históricamente, herramientas como Lex y Flex dominaron la industria generando código en C basado en AFD. Con la llegada de frameworks modernos como ANTLR 4, se introdujeron autómatas adaptativos. Pero la verdadera revolución contemporánea ocurrió cuando Russ Cox en Google diseñó el motor RE2.\"",
        "[Cambiar a Diapositiva 10 - Ciberseguridad y Ataques ReDoS]",
        "\"¿Por qué Google tuvo que reinventar los motores de expresiones regulares? Por un grave problema de seguridad llamado ReDoS (Regular Expression Denial of Service).\"",
        "\"Muchos lenguajes populares como Python, JavaScript o Java utilizan motores con retroceso o backtracking para simular AFNs. Cuando se evalúa un patrón con cuantificadores anidados —como (a+)+$— frente a una cadena maliciosa de apenas 30 letras 'a' que termine en un carácter inesperado, el motor de backtracking entra en una catástrofe combinatoria de 2^30 iteraciones. Esto congela el núcleo del procesador al 100% durante horas, derribando servidores en la nube y firewalls web.\"",
        "\"La respuesta de la ingeniería de compiladores es tajante: el uso estricto de AFDs deterministas. Al procesar el patrón con un AFD determinista minimizado, la misma cadena que requería más de mil millones de pasos se resuelve en exactamente 30 transiciones de microsegundos, haciendo al sistema completamente inmune a ataques ReDoS por diseño.\"",
        "[Cambiar a Diapositiva 11 - Tendencias 2026: Lexers Zero-Copy]",
        "\"En los ecosistemas de compilación de 2026 (como Rust con la librería logos o Go con text/scanner), los lexers deterministas se combinan con la técnica de Tokenización Zero-Copy. Los tokens ya no crean cadenas de texto duplicadas en la memoria dinámica (heap); en su lugar, generan estructuras de punteros y rodajas de memoria (slices) directamente sobre el archivo en disco, logrando velocidades de escaneo superiores a los 3 gigabytes por segundo.\"",
        "\"Esta misma rigurosidad teórica la trasladamos a nuestro Reto Evaluado con EduLang, un compilador didáctico en español con analizador léxico estructurado, demostrando cómo estas bases matemáticas permiten democratizar la educación algorítmica sin barreras idiomáticas.\"",
        "[Cambiar a Diapositiva 12 - Conclusiones]",
        "\"Para concluir como equipo ParseCore:\"",
        "\"1. Los AFN y los AFD no son tecnologías rivales; forman una sinergia perfecta donde el AFN es el vehículo de diseño conceptual del humano, y el AFD es el ejecutor determinista e implacable del hardware.\"",
        "\"2. El pipeline clásico de Thompson, Subconjuntos y Hopcroft sigue siendo la base insustituible de la traducción formal de lenguajes.\"",
        "\"3. Y la determinización léxica ya no es solo una búsqueda de optimización milimétrica, sino una garantía innegociable de estabilidad y ciberseguridad.\"",
        "\"Agradecemos la atención del profesor Félix Márquez y quedamos a su entera disposición. ¡Muchas gracias!\""
    ]
    agregar_bloque_orador(
        4, "Paola Peña", "C.I. 31.152.816", "Diapositivas 9 a 12", "3.5 Minutos",
        discurso_paola,
        "Transmite fuerza y convicción al explicar la vulnerabilidad ReDoS. Al cerrar con las conclusiones, adopta un tono solemne de despedida en nombre de todo el equipo."
    )

    output_path = r"C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\Guion_Defensa_Tema1_ParseCore.docx"
    doc.save(output_path)
    print(f"Guion Word generado exitosamente en: {output_path}")

if __name__ == '__main__':
    create_guion_docx()
