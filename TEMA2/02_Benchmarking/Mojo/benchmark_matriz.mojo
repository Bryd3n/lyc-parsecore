"""
Benchmark: multiplicación de matrices cuadradas (O(n^3)).
Actividad II - Tema 2: Lenguajes y Compiladores (UNEG 2026-II)
Equipo: ParseCore | Integrante: Luis Rojas
Algoritmo: Multiplicación de matrices cuadradas (O(n^3)) - procesamiento intensivo.

Mide:
- Tiempo promedio de ejecución (ms) sobre N repeticiones.
- Memoria pico estimada (MB) por las estructuras de datos principales.

Compilación (WSL2/Ubuntu o Docker, Mojo 1.2+):
    mojo build benchmark_matriz.mojo -o benchmark_matriz
    ./benchmark_matriz

Ejecución directa:
    mojo run benchmark_matriz.mojo

Medición de memoria pico real en Linux (recomendado para el informe):
    /usr/bin/time -v ./benchmark_matriz
    # Buscar la línea: "Maximum resident set size (kbytes)"

Nota de evolución del lenguaje:
- Mojo <= 1.1 usaba `fn` para funciones estrictas y `read`/`inout` para
  préstamos. Desde Mojo 1.2, `fn` se unificó en `def` (con tipos estáticos
  obligatorios en este archivo) y `read` pasó a `imm`. La variante histórica
  con `fn` se conserva en `benchmark_matriz_legacy_fn.mojo`.
"""

from std.time import perf_counter_ns


def crear_matriz(n: Int, valor: Float64) -> List[Float64]:
    """Crea una matriz n x n almacenada en forma lineal (row-major)."""
    var total = n * n
    var datos = List[Float64](capacity=total)
    for _ in range(total):
        datos.append(valor)
    return datos^


@always_inline
def multiplicar_matrices(
    imm a: List[Float64], imm b: List[Float64], mut c: List[Float64], n: Int
) -> None:
    """
    Multiplica C = A * B para matrices n x n en representación lineal.
    `imm` = préstamo inmutable (solo lectura); `mut` = préstamo mutable.
    Se usan punteros no seguros para eliminar los chequeos de límites del
    `List` dentro del bucle caliente (los índices están garantizados por n).
    Tipado estático + compilación nativa (MLIR/LLVM) permiten optimizar el bucle.
    """
    var ap = a.unsafe_ptr()
    var bp = b.unsafe_ptr()
    var cp = c.unsafe_ptr()
    for i in range(n):
        var fila_i = i * n
        for k in range(n):
            var aik = ap[unsafe_offset = fila_i + k]
            var fila_k = k * n
            for j in range(n):
                cp[unsafe_offset = fila_i + j] = (
                    cp[unsafe_offset = fila_i + j]
                    + aik * bp[unsafe_offset = fila_k + j]
                )


def reiniciar_matriz(mut c: List[Float64], n: Int) -> None:
    """Pone en cero la matriz resultado antes de cada repetición."""
    var total = n * n
    for idx in range(total):
        c[idx] = 0.0


def checksum(m: List[Float64], n: Int) -> Float64:
    """Suma de control para evitar que el compilador elimine el cálculo."""
    var s: Float64 = 0.0
    var total = n * n
    var paso = total // 1024
    if paso < 1:
        paso = 1
    var i = 0
    while i < total:
        s = s + m[i]
        i = i + paso
    return s


struct ResultadoBenchmark:
    var tiempo_promedio_ms: Float64
    var tiempo_min_ms: Float64
    var tiempo_max_ms: Float64
    var memoria_pico_mb: Float64
    var control: Float64

    def __init__(
        out self,
        tiempo_promedio_ms: Float64,
        tiempo_min_ms: Float64,
        tiempo_max_ms: Float64,
        memoria_pico_mb: Float64,
        control: Float64,
    ):
        self.tiempo_promedio_ms = tiempo_promedio_ms
        self.tiempo_min_ms = tiempo_min_ms
        self.tiempo_max_ms = tiempo_max_ms
        self.memoria_pico_mb = memoria_pico_mb
        self.control = control


def ejecutar_benchmark(n: Int, repeticiones: Int) -> ResultadoBenchmark:
    """Ejecuta la multiplicación varias veces y calcula métricas."""
    var a = crear_matriz(n, 1.001)
    var b = crear_matriz(n, 1.002)
    var c = crear_matriz(n, 0.0)

    # Memoria pico estimada: 3 matrices de n*n valores Float64 (8 bytes).
    var bytes_totales = 3 * n * n * 8
    var memoria_mb = Float64(bytes_totales) / (1024.0 * 1024.0)

    var acumulado_ns: Int = 0
    var min_ns: Int = -1
    var max_ns: Int = 0

    # Calentamiento (1 corrida) para estabilizar caches/estado.
    reiniciar_matriz(c, n)
    multiplicar_matrices(a, b, c, n)
    var control = checksum(c, n)

    for _ in range(repeticiones):
        reiniciar_matriz(c, n)
        var inicio = perf_counter_ns()
        multiplicar_matrices(a, b, c, n)
        var fin = perf_counter_ns()
        var duracion = fin - inicio
        acumulado_ns = acumulado_ns + duracion
        if min_ns == -1 or duracion < min_ns:
            min_ns = duracion
        if duracion > max_ns:
            max_ns = duracion
        control = control + checksum(c, n)

    var promedio_ms = (Float64(acumulado_ns) / Float64(repeticiones)) / 1_000_000.0
    var min_ms = Float64(min_ns) / 1_000_000.0
    var max_ms = Float64(max_ns) / 1_000_000.0

    return ResultadoBenchmark(promedio_ms, min_ms, max_ms, memoria_mb, control)


def main():
    var n: Int = 512
    var repeticiones: Int = 5

    print("=== Benchmark Mojo (ParseCore / Luis Rojas) ===")
    print("Algoritmo: Multiplicación de matrices cuadradas O(n^3)")
    print("Tamaño de matriz: " + String(n) + " x " + String(n))
    print("Repeticiones medidas: " + String(repeticiones))
    print("Tipo de dato: Float64")
    print("")

    var r = ejecutar_benchmark(n, repeticiones)

    print("--- Resultados ---")
    print("Tiempo promedio (ms): " + String(r.tiempo_promedio_ms))
    print("Tiempo mínimo (ms):   " + String(r.tiempo_min_ms))
    print("Tiempo máximo (ms):   " + String(r.tiempo_max_ms))
    print("Memoria pico estimada (MB): " + String(r.memoria_pico_mb))
    print("Checksum (control): " + String(r.control))
    print("")
    print("Nota: memoria pico real con '/usr/bin/time -v ./benchmark_matriz' en Linux/WSL2.")
