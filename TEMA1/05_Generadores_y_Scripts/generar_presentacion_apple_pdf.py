# -*- coding: utf-8 -*-
"""
Generador de Presentación Estilo Apple en PDF de Alta Resolución (16:9 Panorámica)
Tema: Comparativa de AFD vs AFN en el análisis léxico de lenguajes modernos (Planteamiento 1)
Equipo: ParseCore (Brayan Carreño, Eliseo Meneses, Luis Rojas, Paola Peña)
Materia: Lenguajes y Compiladores (UNEG - Lapso 2026-II)
Docente: Ing. Félix Márquez, Msc.
"""

import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Presentación Tema 1 - ParseCore</title>
<style>
  @page {
    size: 1920px 1080px;
    margin: 0;
  }
  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }
  body {
    background-color: #030712;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", Roboto, sans-serif;
    color: #F8FAFC;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
  .slide {
    width: 1920px;
    height: 1080px;
    padding: 80px 100px;
    page-break-after: always;
    position: relative;
    overflow: hidden;
    background: #030712;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  /* Fondos con gradientes sutiles estilo Apple */
  .slide::before {
    content: "";
    position: absolute;
    top: -200px;
    right: -200px;
    width: 800px;
    height: 800px;
    background: radial-gradient(circle, rgba(0, 210, 255, 0.12) 0%, rgba(3, 7, 18, 0) 70%);
    pointer-events: none;
  }
  .slide::after {
    content: "";
    position: absolute;
    bottom: -200px;
    left: -200px;
    width: 800px;
    height: 800px;
    background: radial-gradient(circle, rgba(59, 130, 246, 0.1) 0%, rgba(3, 7, 18, 0) 70%);
    pointer-events: none;
  }

  /* Componentes Estilo Apple */
  .badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 8px 20px;
    background: rgba(0, 210, 255, 0.08);
    border: 1px solid rgba(0, 210, 255, 0.25);
    border-radius: 9999px;
    color: #00D2FF;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    width: fit-content;
  }
  .badge.green {
    background: rgba(16, 185, 129, 0.08);
    border-color: rgba(16, 185, 129, 0.3);
    color: #10B981;
  }
  .badge.purple {
    background: rgba(168, 85, 247, 0.08);
    border-color: rgba(168, 85, 247, 0.3);
    color: #C084FC;
  }

  .title-group {
    margin-top: 20px;
  }
  .slide-title {
    font-size: 52px;
    font-weight: 800;
    letter-spacing: -1.5px;
    line-height: 1.1;
    color: #FFFFFF;
  }
  .slide-title .gradient-text {
    background: linear-gradient(135deg, #00D2FF 0%, #3B82F6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
  .slide-subtitle {
    font-size: 20px;
    color: #94A3B8;
    margin-top: 10px;
    font-weight: 400;
  }

  /* Tarjetas Glassmorphism */
  .card {
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 24px;
    padding: 36px;
    box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.5);
    backdrop-filter: blur(20px);
    position: relative;
    z-index: 2;
  }
  .card:hover {
    border-color: rgba(0, 210, 255, 0.3);
  }

  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 36px;
    flex: 1;
    margin-top: 36px;
  }
  .grid-3 {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 32px;
    flex: 1;
    margin-top: 36px;
  }
  .grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 24px;
    flex: 1;
    margin-top: 36px;
  }

  .card-title {
    font-size: 26px;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .card-p {
    font-size: 17px;
    color: #CBD5E1;
    line-height: 1.6;
    margin-bottom: 12px;
  }
  .card-p strong {
    color: #FFFFFF;
  }

  /* Listas estilizadas */
  .feature-list {
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .feature-item {
    font-size: 16px;
    color: #94A3B8;
    line-height: 1.5;
    position: relative;
    padding-left: 28px;
  }
  .feature-item::before {
    content: "→";
    position: absolute;
    left: 0;
    top: 0;
    color: #00D2FF;
    font-weight: 700;
  }
  .feature-item strong {
    color: #F8FAFC;
  }

  /* Fórmulas matemáticas en cards */
  .formula-box {
    background: rgba(0, 210, 255, 0.05);
    border: 1px dashed rgba(0, 210, 255, 0.3);
    border-radius: 16px;
    padding: 20px;
    font-family: "SF Mono", Consolas, monospace;
    font-size: 24px;
    font-weight: 700;
    color: #00D2FF;
    text-align: center;
    margin: 16px 0;
  }

  /* Footer de Diapositiva */
  .slide-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 24px;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
    color: #64748B;
    font-size: 14px;
    font-weight: 500;
  }
  .footer-left {
    display: flex;
    gap: 16px;
  }

  /* Tabla de Comparación */
  .apple-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    border-radius: 20px;
    overflow: hidden;
    margin-top: 24px;
  }
  .apple-table th {
    background: rgba(30, 41, 59, 0.8);
    color: #00D2FF;
    font-size: 16px;
    font-weight: 700;
    text-align: left;
    padding: 18px 24px;
    border-bottom: 2px solid rgba(0, 210, 255, 0.3);
  }
  .apple-table td {
    background: rgba(15, 23, 42, 0.5);
    color: #E2E8F0;
    font-size: 16px;
    padding: 16px 24px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  }
  .apple-table tr:nth-child(even) td {
    background: rgba(15, 23, 42, 0.75);
  }
  .apple-table tr:hover td {
    background: rgba(30, 41, 59, 0.6);
  }
  .metric-high {
    color: #10B981;
    font-weight: 700;
  }
  .metric-warn {
    color: #F43F5E;
    font-weight: 700;
  }

  /* Portada Especial */
  .cover-container {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    height: 100%;
    text-align: center;
  }
  .cover-hero {
    font-size: 68px;
    font-weight: 900;
    letter-spacing: -2px;
    line-height: 1.05;
    margin: 24px 0 16px 0;
  }
  .cover-meta {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    width: 100%;
    max-width: 1400px;
    margin-top: 48px;
  }
  .member-card {
    background: rgba(15, 23, 42, 0.8);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 18px;
    padding: 20px;
    text-align: left;
  }
  .member-name {
    font-size: 18px;
    font-weight: 700;
    color: #FFFFFF;
  }
  .member-ci {
    font-size: 14px;
    color: #94A3B8;
    margin-top: 4px;
  }
  .member-role {
    font-size: 12px;
    color: #00D2FF;
    font-weight: 700;
    text-transform: uppercase;
    margin-top: 8px;
    letter-spacing: 1px;
  }
</style>
</head>
<body>

<!-- SLIDE 1: PORTADA APPLE -->
<section class="slide">
  <div class="cover-container">
    <div class="badge">UNIVERSIDAD NACIONAL EXPERIMENTAL DE GUAYANA • LAPSO 2026-II</div>
    <h1 class="cover-hero">
      Comparativa de <span class="gradient-text">AFD vs. AFN</span><br>
      en el Análisis Léxico Moderno
    </h1>
    <p class="slide-subtitle" style="font-size: 24px; max-width: 900px;">
      Planteamiento 1 • Equipo ParseCore • "Estructurando la sintaxis, optimizando la ejecución"
    </p>

    <div class="cover-meta">
      <div class="member-card">
        <div class="member-name">Brayan Carreño</div>
        <div class="member-ci">C.I. V-32.015.527 • Sección 01</div>
        <div class="member-role">Líder • Parte 1 (Fundamentos)</div>
      </div>
      <div class="member-card">
        <div class="member-name">Eliseo Meneses</div>
        <div class="member-ci">C.I. V-31.809.899 • Sección 03</div>
        <div class="member-role">Parte 2 (Algoritmos Rabin-Scott)</div>
      </div>
      <div class="member-card">
        <div class="member-name">Luis Rojas</div>
        <div class="member-ci">C.I. V-30.931.891 • Sección 01</div>
        <div class="member-role">Parte 3 (Complejidad y Caché)</div>
      </div>
      <div class="member-card">
        <div class="member-name">Paola Peña</div>
        <div class="member-ci">C.I. V-31.152.816 • Sección 01</div>
        <div class="member-role">Parte 4 (Ciberseguridad y ReDoS)</div>
      </div>
    </div>
  </div>

  <div class="slide-footer">
    <div class="footer-left">
      <span>Profesor: <strong>Ing. Félix Márquez, Msc.</strong></span>
      <span>•</span>
      <span>Asignatura: <strong>Lenguajes y Compiladores</strong></span>
    </div>
    <div>Ciudad Guayana, Noviembre 2026</div>
  </div>
</section>

<!-- SLIDE 2: AGENDA -->
<section class="slide">
  <div>
    <div class="badge">ESTRUCTURA DE LA EXPOSICIÓN</div>
    <div class="title-group">
      <h2 class="slide-title">Cuatro Bloques de <span class="gradient-text">Ingeniería Rigurosa</span></h2>
      <p class="slide-subtitle">Distribución equitativa y sinérgica para la defensa del Planteamiento 1.</p>
    </div>
  </div>

  <div class="grid-4">
    <div class="card">
      <div class="badge" style="font-size: 11px; margin-bottom: 16px;">BLOQUE 1</div>
      <div class="card-title">Brayan Carreño</div>
      <div style="color: #00D2FF; font-weight: 700; font-size: 14px; margin-bottom: 12px;">Fundamentos Formales</div>
      <ul class="feature-list">
        <li class="feature-item">El rol del Scanner Léxico</li>
        <li class="feature-item">Jerarquía de Chomsky (Tipo 3)</li>
        <li class="feature-item">5-Tupla formal M=(Q, Σ, δ, q₀, F)</li>
        <li class="feature-item">El origen del determinismo</li>
      </ul>
    </div>

    <div class="card">
      <div class="badge green" style="font-size: 11px; margin-bottom: 16px;">BLOQUE 2</div>
      <div class="card-title">Eliseo Meneses</div>
      <div style="color: #10B981; font-weight: 700; font-size: 14px; margin-bottom: 12px;">AFN vs. AFD y Pipeline</div>
      <ul class="feature-list">
        <li class="feature-item">Anatomía de la función δ</li>
        <li class="feature-item">Transiciones ε y bifurcaciones</li>
        <li class="feature-item">Construcción de Thompson</li>
        <li class="feature-item">Subconjuntos y Hopcroft</li>
      </ul>
    </div>

    <div class="card">
      <div class="badge purple" style="font-size: 11px; margin-bottom: 16px;">BLOQUE 3</div>
      <div class="card-title">Luis Rojas</div>
      <div style="color: #C084FC; font-weight: 700; font-size: 14px; margin-bottom: 12px;">Complejidad y Memoria</div>
      <ul class="feature-list">
        <li class="feature-item">Tiempo O(n) vs. O(m·n)</li>
        <li class="feature-item">Explosión espacial O(2ᵐ)</li>
        <li class="feature-item">Tablas de transición en RAM</li>
        <li class="feature-item">Optimización de caché L1</li>
      </ul>
    </div>

    <div class="card">
      <div class="badge" style="font-size: 11px; margin-bottom: 16px; border-color: #F43F5E; color: #F43F5E;">BLOQUE 4</div>
      <div class="card-title">Paola Peña</div>
      <div style="color: #F43F5E; font-weight: 700; font-size: 14px; margin-bottom: 12px;">Compiladores y Seguridad</div>
      <ul class="feature-list">
        <li class="feature-item">Motores Flex, ANTLR y RE2</li>
        <li class="feature-item">Vulnerabilidades ReDoS críticas</li>
        <li class="feature-item">Catástrofe de Backtracking</li>
        <li class="feature-item">Lexers Zero-Copy (Rust/Go)</li>
      </ul>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Tiempo Estimado Total: 12 Minutos</div>
    <div>Diapositiva 02 / 12</div>
  </div>
</section>

<!-- SLIDE 3: BRAYAN - LEXER Y CHOMSKY -->
<section class="slide">
  <div>
    <div class="badge">PARTE 1 • BRAYAN CARREÑO</div>
    <div class="title-group">
      <h2 class="slide-title">El Scanner Léxico en la <span class="gradient-text">Jerarquía de Chomsky</span></h2>
      <p class="slide-subtitle">La primera barrera formal entre el código fuente humano y la máquina determinista.</p>
    </div>
  </div>

  <div class="grid-2">
    <div class="card">
      <div class="card-title">⚡ Mecánica del Scanner Léxico</div>
      <p class="card-p">
        El compilador recibe inicialmente una <strong>corriente desestructurada de caracteres individuales</strong>. La función matemática del lexer es transformarla en unidades atómicas estructuradas:
      </p>
      <div class="formula-box">
        Token = 〈 Tipo, Lexema, Coordenada L:C 〉
      </div>
      <ul class="feature-list">
        <li class="feature-item"><strong>Eliminación de ruido:</strong> Descarta espacios en blanco y comentarios sin impacto semántico.</li>
        <li class="feature-item"><strong>Categorización estricta:</strong> Clasifica en Palabras Clave, Identificadores, Literales y Operadores.</li>
      </ul>
    </div>

    <div class="card">
      <div class="card-title">📐 Lenguajes Regulares (Tipo 3)</div>
      <p class="card-p">
        En la jerarquía formal de Noam Chomsky (1956), la fase léxica opera exclusivamente en el <strong>Tipo 3</strong>:
      </p>
      <ul class="feature-list" style="margin-top: 16px;">
        <li class="feature-item"><strong>Sin memoria de pila:</strong> A diferencia del parser sintáctico (Tipo 2), el lexer no requiere memoria infinita; solo memoriza el estado actual.</li>
        <li class="feature-item"><strong>Operadores Canónicos:</strong> Toda especificación léxica se compone de Concatenación, Unión ( | ) y Clausura de Kleene ( * ).</li>
        <li class="feature-item"><strong>Reconocedores Universales:</strong> Autómatas Finitos.</li>
      </ul>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Fundamentos Teóricos</div>
    <div>Diapositiva 03 / 12</div>
  </div>
</section>

<!-- SLIDE 4: BRAYAN - LA 5-TUPLA FORMAL -->
<section class="slide">
  <div>
    <div class="badge">PARTE 1 • BRAYAN CARREÑO</div>
    <div class="title-group">
      <h2 class="slide-title">Definición Matemática: <span class="gradient-text">La 5-Tupla Canónica</span></h2>
      <p class="slide-subtitle">El andamiaje algebraico sobre el cual se edifica cualquier reconocedor computacional.</p>
    </div>
  </div>

  <div class="card" style="padding: 24px 36px; text-align: center; margin-top: 24px;">
    <div style="font-size: 38px; font-weight: 800; font-family: 'SF Mono', Consolas, monospace; color: #00D2FF; letter-spacing: 4px;">
      M = ( Q,  Σ,  δ,  q₀,  F )
    </div>
  </div>

  <div class="grid-4" style="margin-top: 24px;">
    <div class="card" style="padding: 24px;">
      <div style="font-size: 32px; font-weight: 800; color: #00D2FF; margin-bottom: 8px;">Q & Σ</div>
      <div class="card-title" style="font-size: 18px;">Estados y Alfabeto</div>
      <p class="card-p" style="font-size: 14px;"><strong>Q:</strong> Conjunto finito de estados que capturan el historial del escaneo.<br><br><strong>Σ:</strong> Alfabeto finito de caracteres de entrada (ASCII/UTF-8).</p>
    </div>

    <div class="card" style="padding: 24px; border-color: rgba(0, 210, 255, 0.4); background: rgba(0, 210, 255, 0.05);">
      <div style="font-size: 32px; font-weight: 800; color: #00D2FF; margin-bottom: 8px;">δ</div>
      <div class="card-title" style="font-size: 18px;">Función de Transición</div>
      <p class="card-p" style="font-size: 14px;"><strong>El núcleo del debate:</strong> La regla matemática que determina el siguiente estado ante un carácter leído. Aquí radica la frontera entre AFN y AFD.</p>
    </div>

    <div class="card" style="padding: 24px;">
      <div style="font-size: 32px; font-weight: 800; color: #00D2FF; margin-bottom: 8px;">q₀</div>
      <div class="card-title" style="font-size: 18px;">Estado Inicial</div>
      <p class="card-p" style="font-size: 14px;">Estado de partida único (q₀ ∈ Q) donde se posiciona el cabezal lector al comenzar a escanear un nuevo lexema.</p>
    </div>

    <div class="card" style="padding: 24px;">
      <div style="font-size: 32px; font-weight: 800; color: #00D2FF; margin-bottom: 8px;">F</div>
      <div class="card-title" style="font-size: 18px;">Estados Finales</div>
      <p class="card-p" style="font-size: 14px;">Subconjunto (F ⊆ Q) de estados de aceptación. Si el autómata culmina en F, el token es formalmente reconocido y válido.</p>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Formalización Matemática</div>
    <div>Diapositiva 04 / 12</div>
  </div>
</section>

<!-- SLIDE 5: ELISEO - ANATOMÍA DE DELTA -->
<section class="slide">
  <div>
    <div class="badge green">PARTE 2 • ELISEO MENESES</div>
    <div class="title-group">
      <h2 class="slide-title">AFN vs. AFD: Anatomía de la <span class="gradient-text">Función δ</span></h2>
      <p class="slide-subtitle">Divergencia matemática entre el no determinismo exploratorio y la certeza determinista.</p>
    </div>
  </div>

  <div class="grid-2">
    <div class="card" style="border-color: rgba(244, 63, 94, 0.3);">
      <div class="badge" style="background: rgba(244, 63, 94, 0.1); border-color: rgba(244, 63, 94, 0.3); color: #F43F5E;">NO DETERMINISMO (AFN)</div>
      <div class="formula-box" style="color: #F43F5E; border-color: rgba(244, 63, 94, 0.4); margin: 20px 0;">
        δ: Q × (Σ ∪ {ε}) → 𝒫(Q)
      </div>
      <ul class="feature-list">
        <li class="feature-item"><strong>Bifurcaciones Múltiples:</strong> Ante un mismo carácter, puede ramificarse simultáneamente en varios estados válidos.</li>
        <li class="feature-item"><strong>Transiciones Espontáneas (ε):</strong> Cambia de estado sin consumir ningún carácter de la entrada.</li>
        <li class="feature-item"><strong>Ventaja:</strong> Construcción intuitiva e inmediata desde expresiones regulares.</li>
        <li class="feature-item"><strong>Desventaja:</strong> Su simulación directa en computadoras exige conjuntos activos o retroceso (backtracking).</li>
      </ul>
    </div>

    <div class="card" style="border-color: rgba(16, 185, 129, 0.3);">
      <div class="badge green">DETERMINISMO ESTRICTO (AFD)</div>
      <div class="formula-box" style="color: #10B981; border-color: rgba(16, 185, 129, 0.4); margin: 20px 0;">
        δ: Q × Σ → Q
      </div>
      <ul class="feature-list">
        <li class="feature-item"><strong>Unicidad Matemática:</strong> Para cada estado y símbolo, existe exactamente un único estado destino predecible.</li>
        <li class="feature-item"><strong>Cero Ambigüedad:</strong> Estrictamente sin transiciones ε. Cada paso consume un carácter de forma obligatoria.</li>
        <li class="feature-item"><strong>Ventaja Suprema:</strong> Reconocimiento en tiempo estrictamente lineal O(n).</li>
        <li class="feature-item"><strong>Uso Industrial:</strong> Es el estándar indiscutible de ejecución en compiladores de producción.</li>
      </ul>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Divergencia Operativa</div>
    <div>Diapositiva 05 / 12</div>
  </div>
</section>

<!-- SLIDE 6: ELISEO - PIPELINE RABIN-SCOTT -->
<section class="slide">
  <div>
    <div class="badge green">PARTE 2 • ELISEO MENESES</div>
    <div class="title-group">
      <h2 class="slide-title">Pipeline de <span class="gradient-text">Transformación Formal</span></h2>
      <p class="slide-subtitle">El Teorema de Rabin y Scott: Demostración práctica de equivalencia absoluta.</p>
    </div>
  </div>

  <div class="grid-3">
    <div class="card">
      <div class="badge" style="margin-bottom: 16px;">ETAPA 1</div>
      <div class="card-title" style="font-size: 22px;">Construcción de Thompson</div>
      <div style="color: #00D2FF; font-weight: 700; font-size: 14px; margin-bottom: 12px;">Regex  →  AFN (con ε)</div>
      <ul class="feature-list">
        <li class="feature-item">Mapeo inductivo de operadores regulares (unión, concatenación, Kleene).</li>
        <li class="feature-item">Complejidad temporal lineal <strong>O(m)</strong> proporcional a la longitud de la regex.</li>
        <li class="feature-item">Genera a lo sumo 2m estados y 4m transiciones simples con ε.</li>
      </ul>
    </div>

    <div class="card" style="border-color: rgba(16, 185, 129, 0.3);">
      <div class="badge green" style="margin-bottom: 16px;">ETAPA 2</div>
      <div class="card-title" style="font-size: 22px;">Construcción de Subconjuntos</div>
      <div style="color: #10B981; font-weight: 700; font-size: 14px; margin-bottom: 12px;">AFN  →  AFD Determinista</div>
      <ul class="feature-list">
        <li class="feature-item">Elimina el no determinismo agrupando estados alcanzables simultáneamente.</li>
        <li class="feature-item">Calcula de forma recursiva <strong>ε-closure(s)</strong> y transiciones <strong>move(T, a)</strong>.</li>
        <li class="feature-item">Cada estado resultante en el AFD representa un subconjunto activo del AFN.</li>
      </ul>
    </div>

    <div class="card" style="border-color: rgba(168, 85, 247, 0.3);">
      <div class="badge purple" style="margin-bottom: 16px;">ETAPA 3</div>
      <div class="card-title" style="font-size: 22px;">Minimización de Hopcroft</div>
      <div style="color: #C084FC; font-weight: 700; font-size: 14px; margin-bottom: 12px;">AFD  →  AFD Mínimo Único</div>
      <ul class="feature-list">
        <li class="feature-item">Elimina estados redundantes o indistinguibles.</li>
        <li class="feature-item">Partición iterativa: P = {F, Q \ F} con complejidad <strong>O(|Σ|·|Q| log |Q|)</strong>.</li>
        <li class="feature-item">Garantiza el autómata mínimo absoluto para optimizar memoria caché.</li>
      </ul>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Cadena Algorítmica Canónica</div>
    <div>Diapositiva 06 / 12</div>
  </div>
</section>

<!-- SLIDE 7: LUIS - MATRIZ DE RENDIMIENTO -->
<section class="slide">
  <div>
    <div class="badge purple">PARTE 3 • LUIS ROJAS</div>
    <div class="title-group">
      <h2 class="slide-title">Matriz Comparativa de <span class="gradient-text">Complejidad y Rendimiento</span></h2>
      <p class="slide-subtitle">El compromiso de la ingeniería: Velocidad de procesamiento vs. Consumo de memoria.</p>
    </div>
  </div>

  <table class="apple-table">
    <thead>
      <tr>
        <th style="width: 25%;">Dimensión / Criterio</th>
        <th style="width: 37%;">Autómata Finito No Determinístico (AFN)</th>
        <th style="width: 38%;">Autómata Finito Determinístico (AFD)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Complejidad Temporal</strong></td>
        <td class="metric-warn">O(m · n) simulado / Exponencial con retroceso</td>
        <td class="metric-high">Estrictamente Lineal O(n) determinista</td>
      </tr>
      <tr>
        <td><strong>Complejidad Espacial</strong></td>
        <td class="metric-high">Lineal O(m) respecto al patrón</td>
        <td class="metric-warn">Límite teórico O(2ᵐ) (Muy compacto en la práctica)</td>
      </tr>
      <tr>
        <td><strong>Construcción desde Regex</strong></td>
        <td class="metric-high">Inmediata (Algoritmo de Thompson O(m))</td>
        <td>Requiere Subconjuntos y Minimización</td>
      </tr>
      <tr>
        <td><strong>Transiciones Vacías (ε)</strong></td>
        <td>Permitidas (saltos de estado espontáneos)</td>
        <td class="metric-high">Estrictamente prohibidas (1 símbolo = 1 paso)</td>
      </tr>
      <tr>
        <td><strong>Mecánica en Runtime</strong></td>
        <td>Simulación de conjuntos activos o backtracking</td>
        <td class="metric-high">Acceso O(1) a tabla de saltos / switch hardware</td>
      </tr>
      <tr>
        <td><strong>Vulnerabilidad ReDoS</strong></td>
        <td class="metric-warn">Crítica en motores con retroceso ingenuo</td>
        <td class="metric-high">Inmune por diseño (tiempo acotado lineal O(n))</td>
      </tr>
    </tbody>
  </table>

  <div class="slide-footer">
    <div>ParseCore • Análisis Cuantitativo</div>
    <div>Diapositiva 07 / 12</div>
  </div>
</section>

<!-- SLIDE 8: LUIS - HARDWARE Y MEMORIA CACHÉ -->
<section class="slide">
  <div>
    <div class="badge purple">PARTE 3 • LUIS ROJAS</div>
    <div class="title-group">
      <h2 class="slide-title">Implementación Física: <span class="gradient-text">Memoria, RAM y Caché L1</span></h2>
      <p class="slide-subtitle">¿Cómo interactúa la tabla de autómatas con la microarquitectura moderna del CPU?</p>
    </div>
  </div>

  <div class="grid-2">
    <div class="card">
      <div class="card-title">🗄️ Tablas de Transición Bidimensionales</div>
      <p class="card-p">
        La forma clásica representa el autómata como una matriz en memoria:
      </p>
      <div class="formula-box" style="font-size: 20px;">
        proximo_estado = tabla[estado_actual][caracter]
      </div>
      <ul class="feature-list">
        <li class="feature-item"><strong>Acceso Instantáneo O(1):</strong> Una única instrucción de lectura indexada en memoria para cada carácter.</li>
        <li class="feature-item"><strong>Compresión de Vectores:</strong> Herramientas como Flex comprimen matrices dispersas en vectores paralelos densos, asegurando que quepan íntegramente en la <strong>memoria caché L1 del CPU</strong> para evitar accesos lentos a la memoria RAM.</li>
      </ul>
    </div>

    <div class="card">
      <div class="card-title">⚡ Autómatas Compilados Directos</div>
      <p class="card-p">
        Los compiladores de última generación traducen el AFD directamente a código nativo:
      </p>
      <ul class="feature-list" style="margin-top: 16px;">
        <li class="feature-item"><strong>Tablas de Salto por Hardware:</strong> Sentencias <code>switch/case</code> anidadas que el compilador traduce a Jump Tables en código máquina.</li>
        <li class="feature-item"><strong>Predictor de Ramas por Hardware (Branch Predictor):</strong> El CPU aprende los flujos léxicos más habituales y ejecuta instrucciones sin detener el pipeline.</li>
        <li class="feature-item"><strong>Rendimiento Real:</strong> Cientos de millones de caracteres analizados por segundo.</li>
      </ul>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Microarquitectura y Optimización</div>
    <div>Diapositiva 08 / 12</div>
  </div>
</section>

<!-- SLIDE 9: PAOLA - HERRAMIENTAS Y RE2 -->
<section class="slide">
  <div>
    <div class="badge" style="border-color: #F43F5E; color: #F43F5E;">PARTE 4 • PAOLA PEÑA</div>
    <div class="title-group">
      <h2 class="slide-title">Herramientas Industriales y el <span class="gradient-text">Paradigma RE2</span></h2>
      <p class="slide-subtitle">De los generadores históricos de UNIX a la revolución determinista de Google.</p>
    </div>
  </div>

  <div class="grid-3">
    <div class="card">
      <div class="badge" style="margin-bottom: 16px;">CLÁSICO</div>
      <div class="card-title" style="font-size: 22px;">Flex / Lex</div>
      <div style="color: #00D2FF; font-weight: 700; font-size: 14px; margin-bottom: 12px;">Estándar C / UNIX</div>
      <ul class="feature-list">
        <li class="feature-item">Genera código C de altísima velocidad con tablas comprimidas.</li>
        <li class="feature-item">Pilar histórico en GCC, Clang y proyectos base de sistemas operativos.</li>
        <li class="feature-item">Requiere compilación de archivos fuente separados (.l).</li>
      </ul>
    </div>

    <div class="card">
      <div class="badge purple" style="margin-bottom: 16px;">MODERNO</div>
      <div class="card-title" style="font-size: 22px;">ANTLR 4</div>
      <div style="color: #C084FC; font-weight: 700; font-size: 14px; margin-bottom: 12px;">Autómatas ALL(*) Adaptativos</div>
      <ul class="feature-list">
        <li class="feature-item">Framework multiplataforma creado por Terence Parr (Java, C#, Python, Go).</li>
        <li class="feature-item">Genera autómatas adaptativos en tiempo de ejecución.</li>
        <li class="feature-item">Capacidad de desambiguación léxica contextual avanzada.</li>
      </ul>
    </div>

    <div class="card" style="border-color: rgba(16, 185, 129, 0.4);">
      <div class="badge green" style="margin-bottom: 16px;">VANGUARDIA</div>
      <div class="card-title" style="font-size: 22px;">Google RE2</div>
      <div style="color: #10B981; font-weight: 700; font-size: 14px; margin-bottom: 12px;">Determinismo Implacable</div>
      <ul class="feature-list">
        <li class="feature-item">Creado por Russ Cox para erradicar de raíz el backtracking.</li>
        <li class="feature-item">Garantiza ejecución lineal <strong>O(n)</strong> con memoria estrictamente acotada.</li>
        <li class="feature-item">Infraestructura base en Chromium, Kubernetes y Cloudflare.</li>
      </ul>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Ecosistemas de Compilación</div>
    <div>Diapositiva 09 / 12</div>
  </div>
</section>

<!-- SLIDE 10: PAOLA - CIBERSEGURIDAD Y REDOS -->
<section class="slide">
  <div>
    <div class="badge" style="border-color: #F43F5E; color: #F43F5E;">PARTE 4 • PAOLA PEÑA</div>
    <div class="title-group">
      <h2 class="slide-title">Ciberseguridad: La Catástrofe del <span class="gradient-text">Backtracking (ReDoS)</span></h2>
      <p class="slide-subtitle">Cómo un motor no determinista con retroceso puede colapsar servidores en la nube.</p>
    </div>
  </div>

  <div class="grid-2">
    <div class="card" style="border-color: rgba(244, 63, 94, 0.4);">
      <div class="badge" style="background: rgba(244, 63, 94, 0.1); border-color: rgba(244, 63, 94, 0.3); color: #F43F5E;">EL ATAQUE REDOS</div>
      <div class="formula-box" style="color: #F43F5E; border-color: rgba(244, 63, 94, 0.4); margin: 20px 0; font-size: 22px;">
        Patrón Vulnerable: (a+)+$
      </div>
      <ul class="feature-list">
        <li class="feature-item"><strong>Entrada Patológica:</strong> Una cadena con 30 letras 'a' terminada en 'X': <code>"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaX"</code></li>
        <li class="feature-item"><strong>Catástrofe Combinatoria:</strong> Motores tradicionales (Python <code>re</code>, JavaScript <code>RegExp</code>) exploran <strong>2³⁰ permutaciones posibles (> 1.000 millones de pasos)</strong> antes de rechazar la cadena.</li>
        <li class="feature-item"><strong>Impacto:</strong> CPU al 100% durante horas, colapso de APIs e interrupción de servicios masivos.</li>
      </ul>
    </div>

    <div class="card" style="border-color: rgba(16, 185, 129, 0.4);">
      <div class="badge green">LA INMUNIDAD DEL AFD PURO</div>
      <div class="formula-box" style="color: #10B981; border-color: rgba(16, 185, 129, 0.4); margin: 20px 0; font-size: 22px;">
        Resolución en AFD: Exactamente 30 Pasos
      </div>
      <ul class="feature-list">
        <li class="feature-item"><strong>Determinización Previa:</strong> Los caminos redundantes colapsan en estados únicos durante la compilación del autómata.</li>
        <li class="feature-item"><strong>Cero Retrocesos:</strong> Cada carácter se inspecciona una sola vez. Tiempo total inferior a <strong>1 microsegundo</strong>.</li>
        <li class="feature-item"><strong>Mandato Industrial:</strong> Los compiladores comerciales exigen AFDs estrictos como requerimiento innegociable de seguridad y disponibilidad.</li>
      </ul>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Análisis de Vulnerabilidades</div>
    <div>Diapositiva 10 / 12</div>
  </div>
</section>

<!-- SLIDE 11: PAOLA - TENDENCIAS ZERO-COPY Y EDULANG -->
<section class="slide">
  <div>
    <div class="badge" style="border-color: #F43F5E; color: #F43F5E;">PARTE 4 • PAOLA PEÑA</div>
    <div class="title-group">
      <h2 class="slide-title">Tendencias 2026: <span class="gradient-text">Lexers Zero-Copy y EduLang</span></h2>
      <p class="slide-subtitle">Máxima velocidad de escaneo y aplicación altruista para la inclusión educativa.</p>
    </div>
  </div>

  <div class="grid-2">
    <div class="card">
      <div class="card-title">🚀 Tokenización Zero-Copy (Rust & Go)</div>
      <p class="card-p">
        En compiladores de alto rendimiento modernos (Rust con <code>logos</code> o Go con <code>text/scanner</code>):
      </p>
      <ul class="feature-list" style="margin-top: 16px;">
        <li class="feature-item"><strong>Sin asignaciones en Heap:</strong> Los tokens no generan copias de strings en memoria dinámica; operan mediante referencias y rodajas de memoria (<code>&str</code> / <code>slices</code>).</li>
        <li class="feature-item"><strong>Archivos en Streaming:</strong> Procesamiento sobre archivos mapeados en memoria (<code>mmap</code>) sin cargar el archivo completo en RAM.</li>
        <li class="feature-item"><strong>Velocidad Industrial:</strong> Escaneos que superan los <strong>3 Gigabytes por segundo</strong>.</li>
      </ul>
    </div>

    <div class="card">
      <div class="card-title">🌟 Reto Evaluado Altruista: EduLang</div>
      <p class="card-p">
        Implementamos un transpilador didáctico en español para enseñar programación a niños y jóvenes en comunidades vulnerables:
      </p>
      <ul class="feature-list" style="margin-top: 16px;">
        <li class="feature-item"><strong>Lexer Determinista Unificado:</strong> Tokeniza palabras en español (<code>definir</code>, <code>entero</code>, <code>mientras</code>, <code>si</code>, <code>mostrar</code>).</li>
        <li class="feature-item"><strong>Ruptura de la Barrera Lingüística:</strong> Democratiza el pensamiento algorítmico sin la barrera impuesta por el idioma inglés.</li>
        <li class="feature-item"><strong>Demostración Práctica:</strong> Los principios formales de los autómatas resuelven problemas reales de la humanidad.</li>
      </ul>
    </div>
  </div>

  <div class="slide-footer">
    <div>ParseCore • Fronteras Tecnológicas y Reto Social</div>
    <div>Diapositiva 11 / 12</div>
  </div>
</section>

<!-- SLIDE 12: CONCLUSIONES FINALES -->
<section class="slide">
  <div>
    <div class="badge">EQUIPO PARSECORE</div>
    <div class="title-group">
      <h2 class="slide-title">Conclusiones Finales de la <span class="gradient-text">Investigación</span></h2>
      <p class="slide-subtitle">Síntesis integradora para la culminación formal del Tema 1.</p>
    </div>
  </div>

  <div class="card" style="padding: 36px; margin-top: 24px;">
    <ul class="feature-list" style="gap: 20px;">
      <li class="feature-item" style="font-size: 19px;">
        <strong>1. Sinergia Teórica Inquebrantable:</strong> El AFN es el lenguaje natural del diseño declarativo humano; el AFD es el ejecutor determinista e implacable del hardware físico.
      </li>
      <li class="feature-item" style="font-size: 19px;">
        <strong>2. Pipeline Clásico Vigente:</strong> Thompson → Construcción de Subconjuntos → Minimización de Hopcroft sigue siendo la tríada de oro insustituible para traducir expresiones regulares a código máquina óptimo.
      </li>
      <li class="feature-item" style="font-size: 19px;">
        <strong>3. La Ciberseguridad Manda:</strong> El abandono del backtracking hacia el determinismo tipo RE2 ya no es solo cuestión de velocidad, sino de protección crítica contra ataques ReDoS.
      </li>
      <li class="feature-item" style="font-size: 19px;">
        <strong>4. Alta Eficiencia Moderna:</strong> Las técnicas Zero-Copy demuestran que el análisis léxico continúa evolucionando para satisfacer las demandas de compilación masiva en tiempo real.
      </li>
      <li class="feature-item" style="font-size: 19px;">
        <strong>5. Vocación Humana:</strong> Los compiladores no son abstracciones aisladas; su aplicación formal en proyectos como EduLang tiene el poder tangible de transformar la educación social.
      </li>
    </ul>
  </div>

  <div class="slide-footer">
    <div>ParseCore • "Estructurando la sintaxis, optimizando la ejecución"</div>
    <div>¡Muchas Gracias por su Atención! • Diapositiva 12 / 12</div>
  </div>
</section>

</body>
</html>
"""

html_path = r"C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\presentacion_apple.html"
pdf_path = r"C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\Presentacion_Tema1_ParseCore.pdf"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"HTML generado en: {html_path}")

edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_exe):
    edge_exe = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

cmd = [
    edge_exe,
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    html_path
]

print("Renderizando PDF de alta resolución con Microsoft Edge...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Código de salida:", res.returncode)
if os.path.exists(pdf_path):
    print(f"PDF generado con éxito: {pdf_path} ({os.path.getsize(pdf_path)} bytes)")
else:
    print("Error al generar PDF:", res.stderr)
