# -*- coding: utf-8 -*-
"""
Organizador integral de la carpeta Tema 1 y generador de Informe en PDF
"""

import os
import shutil
import subprocess

base_dir = r"C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1"
repo_dir = r"C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\lyc-parsecore\TEMA1"

# 1. Generar Informe_Tema1_ParseCore.pdf mediante HTML estilizado con normas APA y Edge Headless
md_path = os.path.join(base_dir, "INFORME_TEMA1_PARSECORE.md")
with open(md_path, "r", encoding="utf-8") as f:
    md_text = f.read()

import re

def simple_markdown_to_html(md):
    # Convertir encabezados
    html = md
    # Bloques de codigo
    def repl_code(m):
        code = m.group(1).replace("<", "&lt;").replace(">", "&gt;")
        return f'<pre class="code-block"><code>{code}</code></pre>'
    html = re.sub(r'```[a-z]*\n(.*?)```', repl_code, html, flags=re.DOTALL)
    
    # Titulos
    html = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    
    # Negritas y cursivas
    html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html)
    html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html)
    
    # Listas
    html = re.sub(r'^\* (.*?)$', r'<li>\1</li>', html, flags=re.MULTILINE)
    
    # Parrafos simples
    lines = html.split('\n')
    out = []
    in_p = False
    for line in lines:
        s = line.strip()
        if not s:
            if in_p:
                out.append('</p>')
                in_p = False
            continue
        if s.startswith('<h') or s.startswith('<pre') or s.startswith('<li>') or s.startswith('<div') or s.startswith('</div') or s.startswith('<hr') or s.startswith('|'):
            if in_p:
                out.append('</p>')
                in_p = False
            out.append(line)
        else:
            if not in_p:
                out.append('<p>')
                in_p = True
            out.append(line)
    if in_p:
        out.append('</p>')
    return '\n'.join(out)

body_html = simple_markdown_to_html(md_text)

informe_html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Informe Tema 1 - ParseCore</title>
<style>
  @page {{
    size: letter;
    margin: 2.54cm;
    @bottom-center {{
      content: counter(page);
    }}
  }}
  body {{
    font-family: "Times New Roman", Times, serif;
    font-size: 12pt;
    line-height: 1.5;
    color: #111827;
    text-align: justify;
  }}
  h1 {{
    font-size: 15pt;
    font-weight: bold;
    text-align: center;
    margin-top: 24pt;
    margin-bottom: 12pt;
    page-break-after: avoid;
  }}
  h2 {{
    font-size: 13pt;
    font-weight: bold;
    margin-top: 18pt;
    margin-bottom: 8pt;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 12pt;
    font-weight: bold;
    font-style: italic;
    margin-top: 14pt;
    margin-bottom: 6pt;
    page-break-after: avoid;
  }}
  p {{
    margin-bottom: 10pt;
    text-indent: 0.5in;
  }}
  li {{
    margin-left: 0.5in;
    margin-bottom: 4pt;
  }}
  .code-block {{
    background: #F8FAFC;
    border-left: 3px solid #003366;
    border-top: 1px solid #E2E8F0;
    border-right: 1px solid #E2E8F0;
    border-bottom: 1px solid #E2E8F0;
    padding: 10pt;
    font-family: Consolas, monospace;
    font-size: 9.5pt;
    line-height: 1.25;
    margin: 12pt 0;
    white-space: pre-wrap;
    text-indent: 0;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 16pt 0;
    font-size: 10.5pt;
  }}
  th, td {{
    border: 1px solid #CBD5E1;
    padding: 8pt;
    text-align: left;
  }}
  th {{
    background: #003366;
    color: white;
    font-weight: bold;
  }}
  .portada {{
    page-break-after: always;
    text-align: center;
    padding-top: 40pt;
  }}
  .portada p {{
    text-indent: 0;
    margin-bottom: 4pt;
  }}
</style>
</head>
<body>
{body_html}
</body>
</html>
"""

temp_html = os.path.join(base_dir, "temp_informe.html")
pdf_informe_path = os.path.join(base_dir, "Informe_Tema1_ParseCore.pdf")
with open(temp_html, "w", encoding="utf-8") as f:
    f.write(informe_html_content)

edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_exe):
    edge_exe = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

subprocess.run([
    edge_exe,
    "--headless",
    "--disable-gpu",
    f"--print-to-pdf={pdf_informe_path}",
    temp_html
], capture_output=True)

if os.path.exists(temp_html):
    os.remove(temp_html)

print("Informe PDF generado:", os.path.exists(pdf_informe_path))

# 2. Estructurar la carpeta en subcarpetas temáticas limpias
carpetas = {
    "01_Informe": [
        "Informe_Tema1_ParseCore.docx",
        "Informe_Tema1_ParseCore.pdf",
        "INFORME_TEMA1_PARSECORE.md"
    ],
    "02_Presentacion": [
        "Presentacion_Tema1_ParseCore.pdf",
        "Presentacion_Tema1_ParseCore.pptx",
        "presentacion_apple.html"
    ],
    "03_Guion_Defensa": [
        "Guion_Defensa_Tema1_ParseCore.pdf",
        "Guion_Defensa_Tema1_ParseCore.docx",
        "GUIA_Y_GUION_DEFENSA_VIDEO.md"
    ],
    "04_Reto_Evaluado": [], # se mueve la carpeta entera o archivos
    "05_Generadores_y_Scripts": [
        "generar_informe.py",
        "generar_presentacion_apple_pdf.py",
        "generar_presentacion.py",
        "generar_guion_docx.py",
        "convert_informe.ps1",
        "convert_to_pdf.ps1"
    ]
}

for folder in carpetas.keys():
    os.makedirs(os.path.join(base_dir, folder), exist_ok=True)

# Mover archivos del informe
for f in carpetas["01_Informe"]:
    src = os.path.join(base_dir, f)
    dst = os.path.join(base_dir, "01_Informe", f)
    if os.path.exists(src) and src != dst:
        shutil.copy2(src, dst)

# Mover archivos de presentacion
for f in carpetas["02_Presentacion"]:
    src = os.path.join(base_dir, f)
    dst = os.path.join(base_dir, "02_Presentacion", f)
    if os.path.exists(src) and src != dst:
        shutil.copy2(src, dst)

# Mover archivos de guion
for f in carpetas["03_Guion_Defensa"]:
    src = os.path.join(base_dir, f)
    dst = os.path.join(base_dir, "03_Guion_Defensa", f)
    if os.path.exists(src) and src != dst:
        shutil.copy2(src, dst)

# Mover reto evaluado
src_reto = os.path.join(base_dir, "reto_evaluado")
dst_reto = os.path.join(base_dir, "04_Reto_Evaluado")
if os.path.exists(src_reto):
    for item in os.listdir(src_reto):
        s_item = os.path.join(src_reto, item)
        d_item = os.path.join(dst_reto, item)
        if not os.path.exists(d_item):
            shutil.copy2(s_item, d_item)

# Mover scripts
for f in carpetas["05_Generadores_y_Scripts"]:
    src = os.path.join(base_dir, f)
    dst = os.path.join(base_dir, "05_Generadores_y_Scripts", f)
    if os.path.exists(src) and src != dst:
        shutil.copy2(src, dst)

# Renombrar tema_1.pdf a Enunciado_Oficial_Tema1.pdf
src_enunciado = os.path.join(base_dir, "tema_1.pdf")
dst_enunciado = os.path.join(base_dir, "Enunciado_Oficial_Tema1.pdf")
if os.path.exists(src_enunciado):
    shutil.copy2(src_enunciado, dst_enunciado)

# Eliminar duplicados en raíz
for folder, files in carpetas.items():
    for f in files:
        root_file = os.path.join(base_dir, f)
        if os.path.isfile(root_file):
            try:
                os.remove(root_file)
            except:
                pass

# Eliminar GUIA_DEFENSA_VIDEO.md obsoleto si existe
old_guide = os.path.join(base_dir, "GUIA_DEFENSA_VIDEO.md")
if os.path.exists(old_guide):
    os.remove(old_guide)

old_reto = os.path.join(base_dir, "reto_evaluado")
if os.path.exists(old_reto):
    shutil.rmtree(old_reto, ignore_errors=True)

# Crear README.md principal de la carpeta
readme_content = """# TEMA 1: INTRODUCCIÓN A LOS LENGUAJES Y COMPILADORES
**Materia:** Lenguajes y Compiladores (Lapso 2026-II)  
**Universidad Nacional Experimental de Guayana (UNEG)**  
**Profesor:** Ing. Félix Márquez, Msc.  
**Equipo:** ParseCore (*"Estructurando la sintaxis, optimizando la ejecución"*)  
**Planteamiento Seleccionado:** **Planteamiento 1** — *"Comparativa de AFD vs. AFN en el análisis léxico de lenguajes modernos"*  

---

## 👥 Integrantes del Equipo
1. **Brayan Carreño** — C.I. V-32.015.527 (Líder - Sección 01)
2. **Eliseo Meneses** — C.I. V-31.809.899 (Sección 03)
3. **Luis Rojas** — C.I. V-30.931.891 (Sección 01)
4. **Paola Peña** — C.I. V-31.152.816 (Sección 01)

---

## 📂 Organización de la Carpeta

```text
TEMA 1/
├── 01_Informe/                   # Informe académico formal (Normas APA y portada UNEG)
│   ├── Informe_Tema1_ParseCore.pdf
│   ├── Informe_Tema1_ParseCore.docx
│   └── INFORME_TEMA1_PARSECORE.md
├── 02_Presentacion/              # Material de apoyo para la defensa en video
│   ├── Presentacion_Tema1_ParseCore.pdf    (Diseño Apple Widescreen 16:9 en alta resolución)
│   ├── Presentacion_Tema1_ParseCore.pptx   (Diapositivas editables en PowerPoint)
│   └── presentacion_apple.html
├── 03_Guion_Defensa/             # Guion palabra por palabra para la grabación de los 4 integrantes
│   ├── Guion_Defensa_Tema1_ParseCore.pdf
│   ├── Guion_Defensa_Tema1_ParseCore.docx
│   └── GUIA_Y_GUION_DEFENSA_VIDEO.md
├── 04_Reto_Evaluado/             # Código y pruebas del Reto Evaluado Altruista
│   ├── edulang_transpiler.py     (Transpilador y tokenizador didáctico en español)
│   └── ejemplo_educativo.edu     (Programa de ejemplo para validación)
├── 05_Generadores_y_Scripts/     # Scripts de compilación automática
│   ├── generar_informe.py
│   ├── generar_presentacion_apple_pdf.py
│   ├── generar_presentacion.py
│   └── generar_guion_docx.py
├── Enunciado_Oficial_Tema1.pdf   # Guía y pautas oficiales del docente
└── README.md                     # Índice principal y guía de entrega
```

---

## 🎬 Enlace al Video de Defensa
* **Google Drive:** [Registrar aquí el enlace del video unificado .mp4]
"""

with open(os.path.join(base_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(readme_content)

# 3. Sincronizar hacia lyc-parsecore/TEMA1
if os.path.exists(repo_dir):
    shutil.rmtree(repo_dir, ignore_errors=True)
shutil.copytree(base_dir, repo_dir)

print("¡Carpeta Tema 1 organizada y sincronizada con éxito!")
