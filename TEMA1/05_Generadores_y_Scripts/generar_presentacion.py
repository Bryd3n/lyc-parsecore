# -*- coding: utf-8 -*-
"""
Generador de Presentación PowerPoint (.pptx) con estilo Apple / Minimalista de Vanguardia
Tema: Comparativa de AFD vs AFN en el análisis léxico de lenguajes modernos (Planteamiento 1)
Equipo: ParseCore (Brayan Carreño, Eliseo Meneses, Luis Rojas, Paola Peña)
Materia: Lenguajes y Compiladores (UNEG - Lapso 2026-II)
Docente: Ing. Félix Márquez, Msc.
"""

import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # Formato panorámico 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Paleta de color estilo Apple Dark / Modern Minimal Tech
    C_BG = RGBColor(11, 15, 25)          # #0B0F19 Negro medianoche profundo
    C_CARD = RGBColor(22, 27, 44)        # #161B2C Tarjeta flotante oscura
    C_ACCENT = RGBColor(0, 210, 255)     # #00D2FF Cyan eléctrico Apple
    C_BLUE = RGBColor(59, 130, 246)      # #3B82F6 Azul moderno
    C_WHITE = RGBColor(255, 255, 255)    # #FFFFFF Blanco puro
    C_GRAY = RGBColor(148, 163, 184)     # #94A3B8 Gris plata suave
    C_BORDER = RGBColor(39, 46, 72)      # Borde sutil tarjeta

    def add_r(paragraph, text=""):
        run = paragraph.add_run()
        run.text = text
        return run

    def add_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = C_BG
        bg.line.fill.background()
        return bg

    def add_card(slide, left, top, width, height, fill_color=C_CARD, border_color=C_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = fill_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)
        return card

    def add_badge(slide, text, left, top, width=Inches(2.8), height=Inches(0.42)):
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        badge.fill.solid()
        badge.fill.fore_color.rgb = RGBColor(18, 30, 56)
        badge.line.color.rgb = C_ACCENT
        badge.line.width = Pt(1)
        tf = badge.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = add_r(p, text.upper())
        r.font.name = "Segoe UI"
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = C_ACCENT
        return badge

    def add_slide_header(slide, badge_text, title_text, subtitle_text=""):
        add_badge(slide, badge_text, Inches(1.0), Inches(0.6))
        
        tx_title = slide.shapes.add_textbox(Inches(1.0), Inches(1.1), Inches(11.333), Inches(1.2))
        tf = tx_title.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.space_after = Pt(4)
        r = add_r(p, title_text)
        r.font.name = "Segoe UI"
        r.font.size = Pt(26)
        r.font.bold = True
        r.font.color.rgb = C_WHITE

        if subtitle_text:
            p2 = tf.add_paragraph()
            r2 = add_r(p2, subtitle_text)
            r2.font.name = "Segoe UI"
            r2.font.size = Pt(14)
            r2.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 1: PORTADA ESTILO APPLE MINIMAL
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1)

    add_badge(s1, "UNEG • Lenguajes y Compiladores • 2026-II", Inches(4.3), Inches(1.0), Inches(4.7), Inches(0.45))

    tx1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.333), Inches(2.5))
    tf1 = tx1.text_frame
    tf1.word_wrap = True
    
    p = tf1.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = add_r(p, "Comparativa de AFD vs. AFN")
    r.font.name = "Segoe UI"
    r.font.size = Pt(40)
    r.font.bold = True
    r.font.color.rgb = C_WHITE

    p2 = tf1.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    r2 = add_r(p2, "en el Análisis Léxico de Lenguajes Modernos")
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(28)
    r2.font.bold = True
    r2.font.color.rgb = C_ACCENT

    p3 = tf1.add_paragraph()
    p3.alignment = PP_ALIGN.CENTER
    p3.space_before = Pt(8)
    r3 = add_r(p3, "Planteamiento 1 • Equipo ParseCore • \"Estructurando la sintaxis, optimizando la ejecución\"")
    r3.font.name = "Segoe UI"
    r3.font.size = Pt(13)
    r3.font.color.rgb = C_GRAY

    # Tarjeta inferior con Docente e Integrantes
    add_card(s1, Inches(1.5), Inches(4.4), Inches(10.333), Inches(2.3))
    tx_meta = s1.shapes.add_textbox(Inches(1.8), Inches(4.5), Inches(9.733), Inches(2.1))
    tf_meta = tx_meta.text_frame
    tf_meta.word_wrap = True

    p = tf_meta.paragraphs[0]
    r = add_r(p, "PROFESOR: ")
    r.font.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = C_ACCENT
    r2 = add_r(p, "Ing. Félix Márquez, Msc.          |          ")
    r2.font.size = Pt(12)
    r2.font.color.rgb = C_WHITE
    r3 = add_r(p, "EQUIPO PARSECORE:")
    r3.font.bold = True
    r3.font.size = Pt(12)
    r3.font.color.rgb = C_ACCENT

    integrantes = [
        ("• Brayan Carreño", "C.I. 32.015.527 (Líder)", "• Eliseo Meneses", "C.I. 31.809.899"),
        ("• Luis Rojas", "C.I. 30.931.891", "• Paola Peña", "C.I. 31.152.816")
    ]
    for n1, c1, n2, c2 in integrantes:
        p_row = tf_meta.add_paragraph()
        p_row.space_before = Pt(6)
        r = add_r(p_row, f"  {n1} ({c1})")
        r.font.size = Pt(12)
        r.font.color.rgb = C_WHITE
        r.font.bold = True
        add_r(p_row, " " * 16)
        r2 = add_r(p_row, f"{n2} ({c2})")
        r2.font.size = Pt(12)
        r2.font.color.rgb = C_WHITE
        r2.font.bold = True

    # ==========================================
    # SLIDE 2: AGENDA Y DIVISIÓN EN 4 PILARES
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2)
    add_slide_header(s2, "Estructura de la Exposición", "División del Tema en Cuatro Bloques de Ingeniería", "Diseñado para una cobertura equilibrada y de alto impacto técnico.")

    bloques = [
        ("PARTE 1", "Brayan Carreño", "Fundamentos Formales", "• Rol del Scanner Léxico\n• Jerarquía de Chomsky (Tipo 3)\n• 5-Tupla Formal M=(Q, Σ, δ, q₀, F)\n• El origen del Determinismo"),
        ("PARTE 2", "Eliseo Meneses", "AFN vs. AFD y Pipeline", "• Anatomía de la Función δ\n• Transiciones ε y bifurcaciones\n• Algoritmo de Thompson\n• Subconjuntos y Hopcroft"),
        ("PARTE 3", "Luis Rojas", "Complejidad y Memoria", "• Tiempo lineal O(n) vs. O(m·n)\n• Espacio y explosión O(2ᵐ)\n• Tablas de transición en RAM\n• Optimización de caché de CPU"),
        ("PARTE 4", "Paola Peña", "Compiladores y Ciberseguridad", "• Flex, ANTLR 4 y motor RE2\n• Vulnerabilidades ReDoS críticas\n• Catástrofe de Backtracking\n• Lexers Zero-Copy (Rust/Go)")
    ]

    card_w = Inches(2.65)
    card_h = Inches(4.5)
    card_gap = Inches(0.24)
    start_x = Inches(1.0)
    card_y = Inches(2.2)

    for i, (part, speaker, title, details) in enumerate(bloques):
        cx = start_x + i * (card_w + card_gap)
        add_card(s2, cx, card_y, card_w, card_h)

        tx = s2.shapes.add_textbox(cx + Inches(0.15), card_y + Inches(0.15), card_w - Inches(0.3), card_h - Inches(0.3))
        tf = tx.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        r = add_r(p, part)
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = C_ACCENT

        p2 = tf.add_paragraph()
        r2 = add_r(p2, speaker)
        r2.font.size = Pt(13)
        r2.font.bold = True
        r2.font.color.rgb = C_WHITE

        p3 = tf.add_paragraph()
        p3.space_before = Pt(4)
        p3.space_after = Pt(10)
        r3 = add_r(p3, title)
        r3.font.size = Pt(11)
        r3.font.color.rgb = C_BLUE
        r3.font.bold = True

        for line in details.split("\n"):
            p_line = tf.add_paragraph()
            p_line.space_after = Pt(4)
            r_l = add_r(p_line, line)
            r_l.font.size = Pt(10)
            r_l.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 3: [PARTE 1 - BRAYAN] EL ROL DEL LEXER Y CHOMSKY
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3)
    add_slide_header(s3, "Parte 1 • Brayan Carreño", "El Análisis Léxico en la Jerarquía de Chomsky", "La primera línea de defensa formal entre el programador y la máquina.")

    add_card(s3, Inches(1.0), Inches(2.2), Inches(5.4), Inches(4.6))
    tx = s3.shapes.add_textbox(Inches(1.3), Inches(2.4), Inches(4.8), Inches(4.2))
    tf = tx.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = add_r(p, "Mecánica del Scanner Léxico")
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(10)
    r2 = add_r(p2, "• Entrada: Flujo bidimensional de caracteres individuales (código fuente desestructurado).\n\n"
                   "• Operación: Agrupamiento sistemático de caracteres en lexemas coincidentes con patrones declarativos.\n\n"
                   "• Salida: Corriente unidimensional de tokens atómicos con firma:")
    r2.font.size = Pt(12)
    r2.font.color.rgb = C_GRAY

    p_tok = tf.add_paragraph()
    p_tok.space_before = Pt(8)
    r_tok = add_r(p_tok, "〈 Tipo, Lexema, Coordenada L:C 〉")
    r_tok.font.size = Pt(13)
    r_tok.font.bold = True
    r_tok.font.color.rgb = C_ACCENT

    add_card(s3, Inches(6.9), Inches(2.2), Inches(5.4), Inches(4.6))
    tx2 = s3.shapes.add_textbox(Inches(7.2), Inches(2.4), Inches(4.8), Inches(4.2))
    tf2 = tx2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    r = add_r(p, "Lenguajes Regulares (Tipo 3)")
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = C_ACCENT

    p2 = tf2.add_paragraph()
    p2.space_before = Pt(10)
    r2 = add_r(p2, "• No requieren memoria ilimitada ni pila para ser evaluados; solo un conjunto finito de estados.\n\n"
                   "• Identificadores, palabras reservadas y constantes numéricas pertenecen estrictamente al Tipo 3.\n\n"
                   "• Reconocedores universales: Autómatas Finitos. Operan sobre tres reglas canónicas de composición:\n"
                   "   1. Concatenación (r₁ r₂)\n"
                   "   2. Unión / Alternativa (r₁ | r₂)\n"
                   "   3. Clausura de Kleene (r*)")
    r2.font.size = Pt(12)
    r2.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 4: [PARTE 1 - BRAYAN] LA 5-TUPLA MATEMÁTICA
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4)
    add_slide_header(s4, "Parte 1 • Brayan Carreño", "Definición Matemática Formal del Autómata", "El andamiaje algebraico que rige el reconocimiento computacional.")

    add_card(s4, Inches(1.0), Inches(2.2), Inches(11.333), Inches(1.3))
    tx_form = s4.shapes.add_textbox(Inches(1.2), Inches(2.4), Inches(10.9), Inches(0.9))
    tf_f = tx_form.text_frame
    p = tf_f.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = add_r(p, "M = ( Q,  Σ,  δ,  q₀,  F )")
    r.font.size = Pt(32)
    r.font.bold = True
    r.font.color.rgb = C_ACCENT

    tupla_items = [
        ("Q", "Conjunto finito de estados", "Vértices del grafo de estados que memorizan el progreso del escaneo."),
        ("Σ", "Alfabeto de entrada", "Conjunto finito de símbolos válidos (caracteres ASCII / UTF-8 de entrada)."),
        ("δ", "Función de Transición", "Regla que determina el cambio de estado ante un símbolo leído (El centro del debate)."),
        ("q₀", "Estado Inicial Único", "Estado de partida (q₀ ∈ Q) donde inicia el reconocimiento léxico."),
        ("F", "Estados Finales (Aceptación)", "Subconjunto (F ⊆ Q) donde el lexema actual se valida como token legal.")
    ]

    for idx, (sym, name, desc) in enumerate(tupla_items):
        cx = Inches(1.0) + idx * Inches(2.33)
        add_card(s4, cx, Inches(3.8), Inches(2.15), Inches(3.0))
        tx = s4.shapes.add_textbox(cx + Inches(0.1), Inches(3.9), Inches(1.95), Inches(2.8))
        tf = tx.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = add_r(p, sym)
        r.font.size = Pt(28)
        r.font.bold = True
        r.font.color.rgb = C_ACCENT

        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(4)
        r2 = add_r(p2, name)
        r2.font.size = Pt(11)
        r2.font.bold = True
        r2.font.color.rgb = C_WHITE

        p3 = tf.add_paragraph()
        p3.space_before = Pt(6)
        r3 = add_r(p3, desc)
        r3.font.size = Pt(9.5)
        r3.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 5: [PARTE 2 - ELISEO] ANATOMÍA DE LA FUNCIÓN DELTA
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5)
    add_slide_header(s5, "Parte 2 • Eliseo Meneses", "AFN vs. AFD: La Naturaleza de la Función δ", "Dónde nace la divergencia entre el indeterminismo y la predictibilidad absoluta.")

    add_card(s5, Inches(1.0), Inches(2.2), Inches(5.4), Inches(4.6))
    tx = s5.shapes.add_textbox(Inches(1.3), Inches(2.4), Inches(4.8), Inches(4.2))
    tf = tx.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = add_r(p, "AFN (No Determinístico)")
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = RGBColor(248, 113, 113)

    p_eq = tf.add_paragraph()
    p_eq.space_before = Pt(8)
    r_eq = add_r(p_eq, "δ: Q × (Σ ∪ {ε}) → 𝒫(Q)")
    r_eq.font.size = Pt(15)
    r_eq.font.bold = True
    r_eq.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(12)
    r2 = add_r(p2, "• Bifurcación Simultánea: Ante un mismo carácter, puede ramificarse en múltiples estados válidos al mismo tiempo.\n\n"
                   "• Transiciones Épsilon (ε): Salta espontáneamente de estado sin consumir ningún carácter de la entrada.\n\n"
                   "• Virtud: Expresividad y compacidad directa desde expresiones regulares.\n\n"
                   "• Defecto: Requiere rastrear conjuntos activos o retroceder (backtracking).")
    r2.font.size = Pt(11)
    r2.font.color.rgb = C_GRAY

    add_card(s5, Inches(6.9), Inches(2.2), Inches(5.4), Inches(4.6))
    tx2 = s5.shapes.add_textbox(Inches(7.2), Inches(2.4), Inches(4.8), Inches(4.2))
    tf2 = tx2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    r = add_r(p, "AFD (Determinístico)")
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = RGBColor(74, 222, 128)

    p_eq2 = tf2.add_paragraph()
    p_eq2.space_before = Pt(8)
    r_eq2 = add_r(p_eq2, "δ: Q × Σ → Q")
    r_eq2.font.size = Pt(15)
    r_eq2.font.bold = True
    r_eq2.font.color.rgb = C_WHITE

    p2 = tf2.add_paragraph()
    p2.space_before = Pt(12)
    r2 = add_r(p2, "• Unicidad Estricta: Cada par (estado, símbolo) conduce a un único estado sucesor predecible.\n\n"
                   "• Sin Transiciones ε: No existen saltos espontáneos; cada paso consume un carácter de forma obligatoria.\n\n"
                   "• Virtud: Tiempo de escaneo lineal O(n). Ideal para producción industrial.\n\n"
                   "• Defecto: Su construcción inicial exige algoritmos de conversión más costosos.")
    r2.font.size = Pt(11)
    r2.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 6: [PARTE 2 - ELISEO] PIPELINE ALGORÍTMICO
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    add_bg(s6)
    add_slide_header(s6, "Parte 2 • Eliseo Meneses", "Pipeline Clásico de Transformación Formal", "El Teorema de Rabin y Scott: Demostración práctica de equivalencia absoluta.")

    pasos = [
        ("PASO 1", "Construcción de Thompson", "Regex  →  AFN (con ε)",
         "• Transforma inductivamente los operadores regulares (unión, concatenación, Kleene).\n"
         "• Complejidad temporal O(m) proporcional al tamaño de la regex.\n"
         "• Genera a lo sumo 2m estados y 4m transiciones simples."),

        ("PASO 2", "Construcción de Subconjuntos", "AFN  →  AFD Determinista",
         "• Elimina el no determinismo agrupando estados alcanzables simultáneamente.\n"
         "• Calcula de forma recursiva ε-closure(s) y move(T, a).\n"
         "• Cada estado resultante en el AFD representa un conjunto activo de estados del AFN."),

        ("PASO 3", "Minimización de Hopcroft", "AFD  →  AFD Mínimo Único",
         "• Elimina estados redundantes o indistinguibles.\n"
         "• Particiona iterativamente: P = {F, Q \\ F} con complejidad O(|Σ|·|Q| log |Q|).\n"
         "• Garantiza la tabla de transición más pequeña posible para la caché del procesador.")
    ]

    for idx, (step_num, title, sub, desc) in enumerate(pasos):
        cx = Inches(1.0) + idx * Inches(3.9)
        add_card(s6, cx, Inches(2.2), Inches(3.6), Inches(4.6))
        tx = s6.shapes.add_textbox(cx + Inches(0.15), Inches(2.4), Inches(3.3), Inches(4.2))
        tf = tx.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        r = add_r(p, step_num)
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = C_ACCENT

        p2 = tf.add_paragraph()
        r2 = add_r(p2, title)
        r2.font.size = Pt(16)
        r2.font.bold = True
        r2.font.color.rgb = C_WHITE

        p3 = tf.add_paragraph()
        p3.space_before = Pt(4)
        p3.space_after = Pt(12)
        r3 = add_r(p3, sub)
        r3.font.size = Pt(11.5)
        r3.font.bold = True
        r3.font.color.rgb = C_BLUE

        for line in desc.split("\n"):
            p_line = tf.add_paragraph()
            p_line.space_after = Pt(6)
            r_l = add_r(p_line, line)
            r_l.font.size = Pt(10.5)
            r_l.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 7: [PARTE 3 - LUIS] MATRIZ COMPARATIVA MULTIDIMENSIONAL
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    add_bg(s7)
    add_slide_header(s7, "Parte 3 • Luis Rojas", "Matriz Comparativa de Rendimiento y Complejidad", "El compromiso inevitable de la ingeniería: Velocidad de Ejecución vs. Consumo Espacial.")

    add_card(s7, Inches(1.0), Inches(2.2), Inches(11.333), Inches(4.6))

    tx_table = s7.shapes.add_textbox(Inches(1.3), Inches(2.4), Inches(10.7), Inches(4.2))
    tf_t = tx_table.text_frame
    tf_t.word_wrap = True

    criterios = [
        ("Dimensión / Métrica", "AFN (No Determinístico)", "AFD (Determinístico)"),
        ("Complejidad Temporal", "O(m · n) simulado / Exponencial O(2ⁿ) con backtracking", "Estrictamente Lineal O(n) determinista"),
        ("Complejidad Espacial", "Lineal respecto al patrón O(m)", "Peor caso teórico O(2ᵐ) (Muy compacto en la práctica)"),
        ("Transiciones Vacías (ε)", "Permitidas (saltos espontáneos)", "Estrictamente prohibidas"),
        ("Mecánica en Runtime", "Simulación de conjuntos o retroceso recursivo", "Acceso directo a tabla de saltos / switch hardware"),
        ("Vulnerabilidad ReDoS", "Crítica bajo patrones patológicos", "Inmune por diseño (tiempo acotado lineal)")
    ]

    for row_idx, (col1, col2, col3) in enumerate(criterios):
        p_row = tf_t.paragraphs[0] if row_idx == 0 else tf_t.add_paragraph()
        p_row.space_after = Pt(6)

        is_hdr = (row_idx == 0)
        c_text = C_ACCENT if is_hdr else C_WHITE
        sz = Pt(11.5) if is_hdr else Pt(10)

        r1 = add_r(p_row, f"{col1:<32}")
        r1.font.bold = True
        r1.font.size = sz
        r1.font.color.rgb = c_text

        r2 = add_r(p_row, f" |  {col2:<46}")
        r2.font.bold = is_hdr
        r2.font.size = sz
        r2.font.color.rgb = C_BLUE if not is_hdr else c_text

        r3 = add_r(p_row, f" |  {col3}")
        r3.font.bold = is_hdr
        r3.font.size = sz
        r3.font.color.rgb = RGBColor(74, 222, 128) if not is_hdr else c_text

    # ==========================================
    # SLIDE 8: [PARTE 3 - LUIS] IMPLEMENTACIÓN EN HARDWARE Y CACHÉ
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    add_bg(s8)
    add_slide_header(s8, "Parte 3 • Luis Rojas", "Implementación Física: Memoria, RAM y Caché L1", "¿Cómo interactúa el autómata con la microarquitectura moderna del procesador?")

    add_card(s8, Inches(1.0), Inches(2.2), Inches(5.4), Inches(4.6))
    tx = s8.shapes.add_textbox(Inches(1.3), Inches(2.4), Inches(4.8), Inches(4.2))
    tf = tx.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = add_r(p, "Tablas de Transición Bidimensionales")
    r.font.size = Pt(17)
    r.font.bold = True
    r.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(8)
    r2 = add_r(p2, "• Matriz clásica [Estado × Carácter]:\n"
                    "   proximo_estado = tabla[estado_actual][caracter]\n\n"
                    "• Ventaja: Tiempo de acceso O(1) puro por carácter leído.\n\n"
                    "• Desafío: Matriz muy dispersa (sparse matrix) con desperdicio de memoria.\n\n"
                    "• Solución moderna: Compresión de filas/columnas en vectores paralelos (estilo Flex y Yacc) para caber íntegramente en la memoria caché L1 del CPU.")
    r2.font.size = Pt(11)
    r2.font.color.rgb = C_GRAY

    add_card(s8, Inches(6.9), Inches(2.2), Inches(5.4), Inches(4.6))
    tx2 = s8.shapes.add_textbox(Inches(7.2), Inches(2.4), Inches(4.8), Inches(4.2))
    tf2 = tx2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    r = add_r(p, "Autómatas Compilados Directos")
    r.font.size = Pt(17)
    r.font.bold = True
    r.font.color.rgb = C_ACCENT

    p2 = tf2.add_paragraph()
    p2.space_before = Pt(8)
    r2 = add_r(p2, "• Codificación directa mediante sentencias switch / case anidadas o instrucciones de salto (goto).\n\n"
                    "• El código compilador es convertido directamente a tablas de salto (Jump Tables) en código máquina.\n\n"
                    "• Predicción de ramas de hardware (Branch Predictor): El procesador aprende el flujo de tokens más habitual y minimiza paradas del pipeline.\n\n"
                    "• Rendimiento: Supera los cientos de millones de caracteres procesados por segundo.")
    r2.font.size = Pt(11)
    r2.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 9: [PARTE 4 - PAOLA] HERRAMIENTAS Y MOTOR RE2
    # ==========================================
    s9 = prs.slides.add_slide(blank_layout)
    add_bg(s9)
    add_slide_header(s9, "Parte 4 • Paola Peña", "Herramientas Industriales y el Paradigma RE2", "De los generadores históricos a la revolución de Google en motores deterministas.")

    tools = [
        ("Flex / Lex", "Estándar Clásico en C/C++",
         "• Genera código C con tablas de AFD altamente comprimidas.\n"
         "• Empleado en GNU Compiler Collection (GCC) y proyectos base de UNIX.\n"
         "• Excelente velocidad pero integración rígida con código fuente moderno."),

        ("ANTLR 4", "Autómatas Predictivos ALL(*)",
         "• Desarrollado por Terence Parr en Java, C#, Python y Go.\n"
         "• Emplea autómatas finitos adaptativos que se generan y cachean dinámicamente en memoria.\n"
         "• Soporta análisis léxico contextual y desambiguación avanzada."),

        ("Google RE2", "Determinismo Absoluto",
         "• Diseñado por Russ Cox para eliminar de raíz el backtracking.\n"
         "• Garantiza escaneo lineal estricto O(n) con límite estricto de memoria.\n"
         "• Es la base de seguridad en Kubernetes, Chromium y Cloudflare.")
    ]

    for idx, (name, role, desc) in enumerate(tools):
        cx = Inches(1.0) + idx * Inches(3.9)
        add_card(s9, cx, Inches(2.2), Inches(3.6), Inches(4.6))
        tx = s9.shapes.add_textbox(cx + Inches(0.15), Inches(2.4), Inches(3.3), Inches(4.2))
        tf = tx.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        r = add_r(p, name)
        r.font.size = Pt(18)
        r.font.bold = True
        r.font.color.rgb = C_ACCENT

        p2 = tf.add_paragraph()
        p2.space_before = Pt(4)
        p2.space_after = Pt(10)
        r2 = add_r(p2, role)
        r2.font.size = Pt(11)
        r2.font.bold = True
        r2.font.color.rgb = C_WHITE

        for line in desc.split("\n"):
            p_line = tf.add_paragraph()
            p_line.space_after = Pt(6)
            r_l = add_r(p_line, line)
            r_l.font.size = Pt(10.5)
            r_l.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 10: [PARTE 4 - PAOLA] CIBERSEGURIDAD Y ATAQUES REDOS
    # ==========================================
    s10 = prs.slides.add_slide(blank_layout)
    add_bg(s10)
    add_slide_header(s10, "Parte 4 • Paola Peña", "Ciberseguridad: La Catástrofe del Backtracking (ReDoS)", "Cómo un mal diseño léxico puede derribar servidores y servicios en la nube.")

    add_card(s10, Inches(1.0), Inches(2.2), Inches(5.4), Inches(4.6))
    tx = s10.shapes.add_textbox(Inches(1.3), Inches(2.4), Inches(4.8), Inches(4.2))
    tf = tx.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = add_r(p, "El Problema ReDoS")
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(248, 113, 113)

    p2 = tf.add_paragraph()
    p2.space_before = Pt(8)
    r2 = add_r(p2, "• Regular Expression Denial of Service:\n\n"
                    "• Ocurre en motores que simulan AFN con retroceso recursivo ingenuo (Python re, JavaScript RegExp).\n\n"
                    "• Patrón vulnerable clásico: (a+)+$\n\n"
                    "• Con una cadena patológica de entrada como:\n"
                    "   'aaaaaaaaaaaaaaaaaaaaaX'\n\n"
                    "• El motor explora 2ⁿ permutaciones posibles antes de fallar, congelando el CPU al 100% durante horas o días.")
    r2.font.size = Pt(11)
    r2.font.color.rgb = C_GRAY

    add_card(s10, Inches(6.9), Inches(2.2), Inches(5.4), Inches(4.6))
    tx2 = s10.shapes.add_textbox(Inches(7.2), Inches(2.4), Inches(4.8), Inches(4.2))
    tf2 = tx2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    r = add_r(p, "La Solución Formal: AFD Puro")
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(74, 222, 128)

    p2 = tf2.add_paragraph()
    p2.space_before = Pt(8)
    r2 = add_r(p2, "• Determinización previa obligatoria: Al convertir el patrón a AFD, todos los caminos alternativos se colapsan en estados únicos.\n\n"
                    "• Cero Retrocesos: Cada carácter de la entrada se inspecciona exactamente una sola vez.\n\n"
                    "• Resultado:\n"
                    "   - Con AFN con backtracking: 2³⁰ operaciones (> 1.000 millones).\n"
                    "   - Con AFD determinista: exactamente 30 operaciones (< 1 microsegundo).\n\n"
                    "• Conclusión: Los compiladores comerciales exigen AFDs deterministas por razones estrictas de seguridad.")
    r2.font.size = Pt(11)
    r2.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 11: [PARTE 4 - PAOLA] TENDENCIAS 2026: LEXERS ZERO-COPY
    # ==========================================
    s11 = prs.slides.add_slide(blank_layout)
    add_bg(s11)
    add_slide_header(s11, "Parte 4 • Paola Peña", "Tendencias 2026: Lexers Zero-Copy y Streaming", "Máxima eficiencia en repositorios masivos a escala de gigabytes.")

    add_card(s11, Inches(1.0), Inches(2.2), Inches(11.333), Inches(4.6))
    tx = s11.shapes.add_textbox(Inches(1.3), Inches(2.4), Inches(10.7), Inches(4.2))
    tf = tx.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    r = add_r(p, "Innovaciones Léxicas Contemporáneas")
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(10)
    r2 = add_r(p2, "1. Tokenización Zero-Copy (Rust `logos`, Go `text/scanner`):\n"
                    "   • Los tokens no crean nuevas cadenas en la memoria dinámica (heap).\n"
                    "   • Generan estructuras livianas con punteros de inicio y longitud (&str / slice) sobre el archivo original mapeado en memoria (mmap).\n"
                    "   • Reducen la presión sobre el recolector de basura (GC) y logran escaneo a más de 3 GB/s.\n\n"
                    "2. Procesamiento Léxico en Streaming:\n"
                    "   • Capacidad de tokenizar archivos de gigabytes por fragmentos (chunks) sin cargarlos completos en memoria RAM.\n\n"
                    "3. Aplicación en el Reto Evaluado (EduLang):\n"
                    "   • Implementamos un analizador léxico estructurado con AFD unificado para palabras clave en español, demostrando que los principios teóricos resuelven barreras reales de inclusión educativa.")
    r2.font.size = Pt(12)
    r2.font.color.rgb = C_GRAY

    # ==========================================
    # SLIDE 12: CONCLUSIONES Y CIERRE
    # ==========================================
    s12 = prs.slides.add_slide(blank_layout)
    add_bg(s12)
    add_slide_header(s12, "Equipo ParseCore", "Conclusiones Finales de la Investigación", "Síntesis integradora para la defensa formal del Tema 1.")

    add_card(s12, Inches(1.0), Inches(2.2), Inches(11.333), Inches(4.6))
    tx = s12.shapes.add_textbox(Inches(1.4), Inches(2.4), Inches(10.5), Inches(4.2))
    tf = tx.text_frame
    tf.word_wrap = True

    conclusiones = [
        "1. Sinergia Teórica Inquebrantable: El AFN es el lenguaje natural del diseño declarativo humano; el AFD es el lenguaje implacable y determinista del hardware físico.",
        "2. Pipeline Clásico Vigente: Thompson → Construcción de Subconjuntos → Minimización de Hopcroft sigue siendo la tríada dorada para generar analizadores léxicos óptimos.",
        "3. La Ciberseguridad manda: El abandono del backtracking hacia el determinismo tipo RE2 ya no es solo cuestión de velocidad, sino de protección crítica contra ataques ReDoS.",
        "4. Alta Eficiencia Moderna: Las técnicas Zero-Copy demuestran que el análisis léxico continúa evolucionando para satisfacer las demandas de compilación en tiempo real en la nube.",
        "5. Vocación Humana: Los compiladores y sus autómatas no son conceptos abstractos aislados, sino herramientas con la capacidad de transformar positivamente la educación (EduLang)."
    ]

    for idx, c in enumerate(conclusiones):
        p_c = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p_c.space_after = Pt(8)
        r = add_r(p_c, c)
        r.font.size = Pt(12)
        r.font.color.rgb = C_WHITE if idx == 0 else C_GRAY

    output_path = r"C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\Presentacion_Tema1_ParseCore.pptx"
    prs.save(output_path)
    print(f"Presentación generada exitosamente en: {output_path}")

if __name__ == '__main__':
    create_presentation()
