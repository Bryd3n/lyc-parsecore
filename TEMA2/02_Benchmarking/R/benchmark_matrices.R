#!/usr/bin/env Rscript
# =============================================================================
# Equipo ParseCore - Lenguajes y Compiladores 2026-II (UNEG)
# Actividad II - Benchmarking en GNU R
#
# Algoritmo unico acordado por el equipo:
#   Multiplicacion de matrices densas C = A * B, N x N, Float64
#   Inicializacion determinista, orden i-k-j, checksum = traza(C)
#
# Este script reemplaza la criba de Eratostenes por el mismo producto
# matricial que Rust, Python y Mojo. Implementa la variante ESCALAR
# (bucles R puros), que es la comparable 1:1 con los otros lenguajes.
#
# Uso:
#   Rscript benchmark_matrices.R [N] [REPS] [scalar|vector]
#   Rscript benchmark_matrices.R 600 3
# =============================================================================

args  <- commandArgs(trailingOnly = TRUE)
N     <- if (length(args) >= 1) as.integer(args[1]) else 600L
REPS  <- if (length(args) >= 2) as.integer(args[2]) else 3L
MODE  <- if (length(args) >= 3) tolower(args[3]) else "scalar"

if (is.na(N) || N < 2L) stop("N debe ser un entero >= 2")
if (is.na(REPS) || REPS < 1L) stop("REPS debe ser un entero >= 1")
if (!MODE %in% c("scalar", "vector")) stop("MODE debe ser 'scalar' o 'vector'")

invisible(compiler::enableJIT(3))

# -----------------------------------------------------------------------------
# Inicializacion determinista en almacenamiento plano row-major.
# R indexa desde 1; las formulas acordadas usan base 0.
#   A[i,j] = ((i*1 + j) %% 100) * 0.01
#   B[i,j] = ((i*2 + j) %% 100) * 0.01
# -----------------------------------------------------------------------------
inicializar <- function(n, factor) {
  m <- numeric(n * n)
  for (i in 0:(n - 1L)) {
    base <- i * n
    for (j in 0:(n - 1L)) {
      m[base + j + 1L] <- ((i * factor + j) %% 100L) * 0.01
    }
  }
  m
}

# -----------------------------------------------------------------------------
# Variante escalar: tres bucles R explicitos en orden i-k-j.
# Es la version oficial para la tabla comparativa.
# -----------------------------------------------------------------------------
multiplicar_escalar <- function(a, b, n) {
  c <- numeric(n * n)
  for (i in 0:(n - 1L)) {
    fi <- i * n
    for (k in 0:(n - 1L)) {
      aik <- a[fi + k + 1L]
      fk  <- k * n
      for (j in 0:(n - 1L)) {
        idx <- fi + j + 1L
        c[idx] <- c[idx] + aik * b[fk + j + 1L]
      }
    }
  }
  c
}

# -----------------------------------------------------------------------------
# Variante vectorizada (referencia idiomatica): el bucle j interno se delega
# a operaciones vectoriales de R. No se usa para la fila oficial porque el
# costo del bucle interno queda fuera del lenguaje R puro.
# -----------------------------------------------------------------------------
multiplicar_vector <- function(a, b, n) {
  c <- numeric(n * n)
  idx <- seq_len(n)
  for (i in 0:(n - 1L)) {
    fi <- i * n
    fila <- fi + idx
    for (k in 0:(n - 1L)) {
      aik <- a[fi + k + 1L]
      fk  <- k * n
      c[fila] <- c[fila] + aik * b[fk + idx]
    }
  }
  c
}

multiplicar_escalar <- compiler::cmpfun(multiplicar_escalar)
multiplicar_vector  <- compiler::cmpfun(multiplicar_vector)
multiplicar <- if (MODE == "vector") multiplicar_vector else multiplicar_escalar

traza <- function(c, n) {
  s <- 0
  for (i in 0:(n - 1L)) s <- s + c[i * n + i + 1L]
  s
}

cat("=== BENCHMARKING ACTIVIDAD II: GNU R ===\n")
cat("Implementacion:", R.version.string, "\n")
cat(sprintf("Algoritmo: Multiplicacion de Matrices Densas %dx%d (Float64)\n", N, N))
cat("Variante oficial:", MODE, "\n")
cat("Repeticiones:", REPS, "\n")
cat("Plataforma:", R.version$platform, "|", Sys.info()[["sysname"]],
    Sys.info()[["release"]], "\n")
cat("------------------------------------------------------\n")

a <- inicializar(N, 1L)
b <- inicializar(N, 2L)

# Calentamiento (no medido): activa JIT y calienta cache.
invisible(multiplicar(a, b, min(N, 64L)))

tiempos <- numeric(REPS)
checks  <- numeric(REPS)
for (r in seq_len(REPS)) {
  gc(reset = TRUE, verbose = FALSE)
  t0 <- proc.time()[["elapsed"]]
  cc <- multiplicar(a, b, N)
  t1 <- proc.time()[["elapsed"]]
  tiempos[r] <- (t1 - t0) * 1000
  checks[r]  <- traza(cc, N)
  cat(sprintf("Ejecucion %d: %.3f ms | Checksum (Traza): %.6f\n",
              r, tiempos[r], checks[r]))
}

cat("------------------------------------------------------\n")
cat(sprintf("Tiempo promedio: %.3f ms\n", mean(tiempos)))
cat(sprintf("Tiempo minimo:   %.3f ms\n", min(tiempos)))
cat(sprintf("Tiempo maximo:   %.3f ms\n", max(tiempos)))
cat(sprintf("Memoria base de estructuras (3 buffers Float64): %.6f MB\n",
            3 * N * N * 8 / (1024^2)))
g <- gc()
cat(sprintf("Memoria R (max used, heap): %.3f MB\n", sum(g[, 6])))
cat(sprintf("Checksum final (Traza): %.6f\n", checks[REPS]))

# Validacion del checksum de referencia para N=600.
if (N == 600L && abs(checks[REPS] - 88209) > 1e-3) {
  cat("ERROR: checksum distinto de 88209.000000; revise indices inicializacion.\n")
  quit(status = 1L)
}
