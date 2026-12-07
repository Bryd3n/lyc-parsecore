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
├── 01_Informe/                     # Informe académico formal (APA 7ma)
├── 02_Benchmarking/                # Actividad II: R, Python, Rust y Mojo
│   ├── Rust/                       # Implementación disponible
│   └── README.md                   # Hardware e instrucciones de ejecución
├── 03_DSL_Drones/                  # Actividad III: especificación y escenarios A/B
├── 04_Defensas_Individuales/       # Material de apoyo y enlaces a las defensas
│   ├── Brayan/
│   └── video_brayan.txt
└── 05_Generadores_y_Scripts/       # Scripts de generación de documentos
```

---

## ✅ Estado actual del repositorio

- [x] Código Rust del benchmark de matrices 600×600.
- [x] Guion y presentación de la defensa individual de Brayan.
- [x] Video de la defensa individual de Brayan (8:21 min).
- [ ] Informe final en PDF (APA 7ma).
- [ ] Códigos R, Python y Mojo.
- [ ] Especificación del DSL y escenarios A/B.
- [ ] Videos de Eliseo, Luis y Paola.

---

## 🧮 Benchmark — Rust

**Algoritmo:** multiplicación de matrices densas 600×600 en `f64` (216,000,000 operaciones `O(N³)`), sin librerías externas.

**Resultado de referencia:** 38.401 ms promedio de 3 corridas, checksum `88209.000000`, 8.240 MB en los tres buffers contiguos.

```powershell
cd 02_Benchmarking/Rust
cargo run --release
```

El resto de los lenguajes se integrará en `02_Benchmarking/` cuando el equipo entregue sus implementaciones.

---

## 🎥 Defensa individual — Brayan Carreño

- Video: 8:21 min, rostro visible y audio normalizado.
- Enlace: ver [`04_Defensas_Individuales/video_brayan.txt`](04_Defensas_Individuales/video_brayan.txt).
- Material de apoyo: [`04_Defensas_Individuales/Brayan/`](04_Defensas_Individuales/Brayan/).
