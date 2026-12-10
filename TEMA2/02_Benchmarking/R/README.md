# Benchmark GNU R — Criba de Eratóstenes (Equipo ParseCore)

## Requisitos
- GNU R >= 4.0 (probado con R 4.3.3). Sin paquetes externos (solo `compiler`, incluido en base).

## Instalación de R
- Ubuntu/Debian: `sudo apt update && sudo apt install r-base-core`
- Windows/macOS: https://cran.r-project.org/

## Ejecución
```bash
Rscript benchmark_criba.R              # N = 10.000.000, 5 repeticiones (por defecto)
Rscript benchmark_criba.R 10000000 5   # parámetros explícitos: N y repeticiones
```
N con valor de referencia validado automáticamente: 1000, 100000, 1000000, 10000000, 100000000.
El script termina con código de salida 1 si el conteo de primos es incorrecto.

## Qué mide
- **Tiempo promedio (ms)**: `proc.time()` (reloj transcurrido) sobre `REPS` repeticiones.
- **Memoria pico (MB)**: máximo de `gc()` (columna "max used") tras `gc(reset = TRUE)`.
  Incluye la memoria base del intérprete R, no solo la del algoritmo.
- Dos versiones del mismo algoritmo: **escalar** (comparable con Python/Rust/Mojo) y **vectorizada** (estilo idiomático de R).

## Condiciones controladas (completar al correr el benchmark oficial)
- CPU: ______  | RAM: ______ | SO: ______ | R: ______
- Cerrar otras aplicaciones; misma N y mismo hardware para los 4 lenguajes.
