"""
Benchmark: multiplicación de matrices cuadradas (O(n^3)).
Actividad II - Tema 2: Lenguajes y Compiladores (UNEG 2026-II)
Equipo: ParseCore | Integrante: Luis Rojas
Algoritmo: Multiplicación de matrices cuadradas (O(n^3)) - procesamiento intensivo.

Mide:
- Tiempo promedio de ejecución (ms) sobre N repeticiones.
- Memoria pico estimada (MB) por las estructuras de datos principales.

Compilación (Mojo 24.3, época en que existía fn):
    mojo build benchmark_matriz_legacy_fn.mojo -o benchmark_legacy
    ./benchmark_legacy

Ejecución directa:
    mojo run benchmark_matriz_legacy_fn.mojo

Medición de memoria pico real en Linux (recomendado para el informe):
    /usr/bin/time -v ./benchmark_legacy
    # Buscar la línea: "Maximum resident set size (kbytes)"

Nota de evolución del lenguaje:
- Mojo 24.x usaba `fn` para funciones estrictas e `inout` para préstamos mutables.
- Desde Mojo 1.x, `fn` fue eliminado y unificado en `def`; `read` pasó a `imm`.
- Esta variante se compiló y ejecutó con Mojo 24.3.0 (~44 ms).
- No compila en Mojo 1.x; para el toolchain actual usar benchmark_matriz.mojo.
"""

from time import now


fn crear_matriz(n: Int, valor: Float64) -> List[Float64]:
    """Crea una matriz n x n almacenada en forma lineal (row-major)."""
    var total = n * n
    var datos = List[Float64](capacity=total)
    for _ in range(total):
        datos.append(valor)
    return datos^


fn multiplicar_matrices(
    a: List[Float64], b: List[Float64], inout c: List[Float64], n: Int
) -> None:
    """
    Multiplica C = A * B para matrices n x n en representación lineal.
    `imm` = préstamo inmutable (solo lectura); `mut` = préstamo mutable.
    Tipado estático + compilación nativa (MLIR/LLVM) permiten optimizar el bucle.
    """
    for i in range(n):
        for k in range(n):
            var aik = a[i * n + k]
            var fila_i = i * n
            var fila_k = k * n
            for j in range(n):
                c[fila_i + j] = c[fila_i + j] + aik * b[fila_k + j]


fn reiniciar_matriz(inout c: List[Float64], n: Int) -> None:
    """Pone en cero la matriz resultado antes de cada repetición."""
    var total = n * n
    for idx in range(total):
        c[idx] = 0.0


fn checksum(m: List[Float64], n: Int) -> Float64:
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

    fn __init__(
        inout self,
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


fn ejecutar_benchmark(n: Int, repeticiones: Int) -> ResultadoBenchmark:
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
        var inicio = now()
        multiplicar_matrices(a, b, c, n)
        var fin = now()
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


fn main() raises:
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
