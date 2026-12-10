#!/usr/bin/env Rscript
# =============================================================================
# Equipo ParseCore - Lenguajes y Compiladores 2026-II (UNEG)
# Actividad II - Benchmarking en GNU R
# Algoritmo: Criba de Eratostenes (conteo de primos <= N)
#
# Se implementan DOS versiones del MISMO algoritmo:
#   1) criba_escalar()    : bucles while/for escalares (estilo imperativo,
#                           equivalente 1:1 al codigo de Python/Rust/Mojo)
#   2) criba_vectorizada(): usa asignacion vectorizada (estilo R idiomatico)
# El resultado oficial para la tabla comparativa es la version ESCALAR,
# porque es la que se compara de forma justa contra los otros tres lenguajes.
#
# Uso:  Rscript benchmark_criba.R [N] [REPETICIONES]
#       Rscript benchmark_criba.R 10000000 5
# =============================================================================

args <- commandArgs(trailingOnly = TRUE)
N    <- if (length(args) >= 1) as.integer(args[1]) else 10000000L
REPS <- if (length(args) >= 2) as.integer(args[2]) else 5L

# Valor esperado de pi(10^7) = 664579 (para validar correctitud)
ESPERADOS <- c("1000" = 168L, "100000" = 9592L, "1000000" = 78498L,
               "10000000" = 664579L, "100000000" = 5761455L)

# --- Version 1: ESCALAR (bucles explicitos) ---------------------------------
criba_escalar <- function(n) {
  es_primo <- rep(TRUE, n)          # vector logico (1 byte... 4 bytes en R)
  es_primo[1] <- FALSE
  i <- 2L
  while (i * i <= n) {              # i*i <= n  -> solo hasta raiz de n
    if (es_primo[i]) {
      j <- i * i
      while (j <= n) {              # tachar multiplos de i
        es_primo[j] <- FALSE
        j <- j + i
      }
    }
    i <- i + 1L
  }
  sum(es_primo)                     # conteo de primos
}

# --- Version 2: VECTORIZADA --------------------------------------------------
criba_vectorizada <- function(n) {
  es_primo <- rep(TRUE, n)
  es_primo[1] <- FALSE
  for (i in 2:floor(sqrt(n))) {
    if (es_primo[i]) {
      es_primo[seq.int(i * i, n, by = i)] <- FALSE   # tachado en bloque (C)
    }
  }
  sum(es_primo)
}

# --- Utilidad de medicion ----------------------------------------------------
# Memoria pico: gc(reset=TRUE) antes, y se lee la columna "max used (Mb)".
medir <- function(f, n, reps) {
  tiempos <- numeric(reps)
  picos   <- numeric(reps)
  resultado <- NA_integer_
  for (r in seq_len(reps)) {
    invisible(gc(reset = TRUE))                    # reinicia maximos
    t0 <- proc.time()[["elapsed"]]
    resultado <- f(n)
    t1 <- proc.time()[["elapsed"]]
    g <- gc()
    pico_mb <- sum(g[, 6])                         # max used (Mb): Ncells + Vcells
    tiempos[r] <- (t1 - t0) * 1000                 # ms
    picos[r]   <- pico_mb
  }
  list(resultado = resultado,
       t_prom = mean(tiempos), t_sd = sd(tiempos),
       t_min = min(tiempos), t_max = max(tiempos),
       mem_pico = max(picos))
}

# --- Ejecucion ---------------------------------------------------------------
cat("=====================================================\n")
cat(" Benchmark GNU R - Criba de Eratostenes\n")
cat("=====================================================\n")
cat(sprintf(" N = %s | repeticiones = %d\n", format(N, big.mark = ","), REPS))
cat(sprintf(" %s\n", R.version.string))
cat(sprintf(" SO: %s | Plataforma: %s\n", Sys.info()[["sysname"]], R.version$platform))
cat(sprintf(" JIT de bytecode (compiler::enableJIT): nivel %d\n",
            compiler::enableJIT(-1)))
cat("-----------------------------------------------------\n")

# Calentamiento (permite que el JIT compile la funcion a bytecode)
invisible(criba_escalar(1000L))
invisible(criba_vectorizada(1000L))

esperado <- ESPERADOS[as.character(N)]

res_esc <- medir(criba_escalar, N, REPS)
res_vec <- medir(criba_vectorizada, N, REPS)

verificar <- function(res) {
  if (is.na(esperado)) "sin referencia"
  else if (res == esperado) "OK" else "ERROR"
}

cat(sprintf("\n[ESCALAR]     primos = %d (%s)\n", res_esc$resultado, verificar(res_esc$resultado)))
cat(sprintf("  tiempo promedio : %10.2f ms (sd %.2f | min %.2f | max %.2f)\n",
            res_esc$t_prom, res_esc$t_sd, res_esc$t_min, res_esc$t_max))
cat(sprintf("  memoria pico    : %10.2f MB (R-gc max used)\n", res_esc$mem_pico))

cat(sprintf("\n[VECTORIZADA] primos = %d (%s)\n", res_vec$resultado, verificar(res_vec$resultado)))
cat(sprintf("  tiempo promedio : %10.2f ms (sd %.2f | min %.2f | max %.2f)\n",
            res_vec$t_prom, res_vec$t_sd, res_vec$t_min, res_vec$t_max))
cat(sprintf("  memoria pico    : %10.2f MB (R-gc max used)\n", res_vec$mem_pico))

cat(sprintf("\nAceleracion vectorizada vs escalar: %.1fx\n",
            res_esc$t_prom / res_vec$t_prom))

# Salida en formato CSV listo para la tabla del informe
cat("\n--- CSV (copiar a la tabla comparativa) ---\n")
cat("lenguaje,version,N,tiempo_ms_prom,memoria_pico_mb\n")
cat(sprintf("R,escalar,%d,%.2f,%.2f\n", N, res_esc$t_prom, res_esc$mem_pico))
cat(sprintf("R,vectorizada,%d,%.2f,%.2f\n", N, res_vec$t_prom, res_vec$mem_pico))

# Codigo de salida distinto de 0 si el resultado es incorrecto
if (!is.na(esperado) && (res_esc$resultado != esperado || res_vec$resultado != esperado)) {
  quit(status = 1)
}
