# TEMA 2: LOS LENGUAJES DE PROGRAMACIÓN

**Materia:** Lenguajes y Compiladores (Lapso 2026-II — Sección 01)  
**Universidad Nacional Experimental de Guayana (UNEG)**  
**Profesor:** Ing. Félix Márquez, Msc.  
**Equipo:** ParseCore — *"Estructurando la sintaxis, optimizando la ejecución."*  
**Ponderación:** 15 puntos (5 informe + repositorio | 10 defensa individual)

---

## 👥 Integrantes del Equipo

1. **Brayan Carreño** — C.I. V-32.015.527 (Líder — Sección 01)
2. **Eliseo Meneses** — C.I. V-31.809.899 (Sección 03)
3. **Luis Rojas** — C.I. V-30.931.891 (Sección 01)
4. **Paola Peña** — C.I. V-31.152.816 (Sección 01)

---

## 📂 Organización de la Carpeta

```text
TEMA2/
├── 01_Informe/                     # Informe académico formal (APA 7ma) + PDF
├── 02_Benchmarking/                # Actividad II: R, Python, Rust y Mojo
│   ├── Rust/                       # Implementación y resultados (i5)
│   ├── Python/                     # Implementación y resultados (Paola Peña)
│   ├── Mojo/                       # Aporte de Luis Rojas + N=600 validado
│   ├── R/                          # Pendiente de entrega (Eliseo Meneses)
│   └── README.md                   # Protocolo, hardware y tabla comparativa
├── 03_DSL_Drones/                  # Actividad III: especificación, escenarios A/B y validador
└── 04_Defensas_Individuales/       # Enlaces a las defensas individuales
    └── video_brayan.txt
```

---

## ✅ Estado actual del repositorio

- [x] Códigos Rust y Python del benchmark 600×600, con el protocolo común.
- [x] Mojo ajustado a N=600 y validado con el runtime oficial 1.2.0 (checksum equivalente).
- [x] Especificación del DSL AERO-PC, escenarios A/B y validador léxico-sintáctico.
- [x] Informe integrado en DOCX y PDF (APA 7ma; resumen de 244 palabras).
- [x] Video de la defensa individual de Brayan (8:21 min).
- [ ] Implementación R (Eliseo Meneses).
- [ ] Videos de Eliseo, Luis y Paola.

---

## 🧮 Benchmark — Resultados

**Algoritmo:** multiplicación de matrices densas 600×600 en `f64` (216,000,000 operaciones `O(N³)`), sin librerías externas. Tres corridas por lenguaje; traza `ΣC[i,i]` como checksum.

### Máquina de referencia (i5-13420H, Windows 11)

| Lenguaje | Tiempo promedio (ms) | Memoria pico / base (MB) | Checksum |
| :--- | ---: | ---: | ---: |
| **GNU R** | Pendiente | Pendiente | — |
| **Python 3.12.2** | 12,709.750 | 75.145 (pico del proceso; 8.240 base) | 88209.000000 |
| **Rust (LLVM release)** | 39.614 | 8.240 (3 buffers `f64`) | 88209.000000 |

### Validación de Mojo (runtime 1.2.0)

| Lenguaje | Tiempo promedio (ms) | Memoria pico (MB) | Checksum |
| :--- | ---: | ---: | ---: |
| **Mojo 1.2.0** | 67.186 | 19.04 (Max RSS) | 88209.00000000003 |

**Lectura:** en la i5, Rust es ~321× más rápido que Python. Mojo se validó con el runtime oficial 1.2.0 y checksum equivalente, lo que confirma el protocolo y la equivalencia matemática. Detalle completo en [`02_Benchmarking/README.md`](02_Benchmarking/README.md), [`02_Benchmarking/Mojo/README_MOJO_N600.md`](02_Benchmarking/Mojo/README_MOJO_N600.md) y en el informe [`01_Informe/Informe_Tema2_ParseCore.pdf`](01_Informe/Informe_Tema2_ParseCore.pdf).

```powershell
cd 02_Benchmarking/Rust;   cargo run --release
cd 02_Benchmarking/Python; python benchmark_matrices.py --n 600 --reps 3
cd 02_Benchmarking/Mojo;   pixi run benchmark   # runtime Mojo 1.2
```

---

## 🎥 Defensa individual — Brayan Carreño

- Video: 8:21 min, rostro visible y audio normalizado.
- Enlace: ver [`04_Defensas_Individuales/video_brayan.txt`](04_Defensas_Individuales/video_brayan.txt).
- Google Drive: [Defensa_Brayan_Tema2.mp4](https://drive.google.com/file/d/1LaoQ4n49Fh-CufN5Qqf1QoEotdTRuq4e/view?usp=sharing) (público, solo lectura).
