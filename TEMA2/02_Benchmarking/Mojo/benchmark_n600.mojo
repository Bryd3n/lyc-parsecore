"""
Benchmark Mojo N=600 - protocolo comun del equipo ParseCore.
Actividad II - Tema 2: Lenguajes y Compiladores (UNEG 2026-II).

Este archivo adapta el aporte preliminar de Luis Rojas (N=512, inicializacion
constante y checksum muestreado) al protocolo oficial:
  - N = 600, Float64.
  - A[i,j] = ((i*1 + j) % 100) * 0.01
  - B[i,j] = ((i*2 + j) % 100) * 0.01
  - orden i-k-j, 3 repeticiones.
  - traza sum(C[i,i]) como checksum.

Ejecucion en Linux/WSL2 o CI (Mojo 1.2+):
    pixi run benchmark
    # o: mojo build benchmark_n600.mojo -o benchmark_n600 && ./benchmark_n600
"""

from std.time import perf_counter_ns


def inicializar_matriz(n: Int, factor: Int) -> List[Float64]:
    """Matriz n x n row-major con la formula acordada."""
    var total = n * n
    var datos = List[Float64](capacity=total)
    for i in range(n):
        for j in range(n):
            var valor = Float64((i * factor + j) % 100) * 0.01
            datos.append(valor)
    return datos^


def crear_matriz_ceros(n: Int) -> List[Float64]:
    var total = n * n
    var datos = List[Float64](capacity=total)
    for _ in range(total):
        datos.append(0.0)
    return datos^


@always_inline
def multiplicar_matrices(
    imm a: List[Float64], imm b: List[Float64], mut c: List[Float64], n: Int
) -> None:
    """C = A * B con orden i-k-j y punteros sin chequeo de limites."""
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
    var total = n * n
    for idx in range(total):
        c[idx] = 0.0


def traza(m: List[Float64], n: Int) -> Float64:
    """Checksum oficial: suma de la diagonal principal."""
    var s: Float64 = 0.0
    for i in range(n):
        s = s + m[i * n + i]
    return s


def main():
    var n: Int = 600
    var repeticiones: Int = 3
    var memoria_base_mb = Float64(3 * n * n * 8) / (1024.0 * 1024.0)

    print("=== BENCHMARKING ACTIVIDAD II: MOJO (MLIR + LLVM) ===")
    print("Algoritmo: Multiplicacion de Matrices Densas " + String(n) + "x" + String(n) + " (Float64)")
    print("Repeticiones: " + String(repeticiones))
    print("Inicializacion: A=((i*1+j)%100)*0.01; B=((i*2+j)%100)*0.01")
    print("------------------------------------------------------")

    var a = inicializar_matriz(n, 1)
    var b = inicializar_matriz(n, 2)
    var c = crear_matriz_ceros(n)

    var acumulado_ms: Float64 = 0.0
    var minimo_ms: Float64 = -1.0
    var maximo_ms: Float64 = 0.0
    var checksum: Float64 = 0.0

    for r in range(repeticiones):
        reiniciar_matriz(c, n)
        var inicio = perf_counter_ns()
        multiplicar_matrices(a, b, c, n)
        var fin = perf_counter_ns()
        var ms = Float64(fin - inicio) / 1_000_000.0
        checksum = traza(c, n)
        acumulado_ms = acumulado_ms + ms
        if minimo_ms < 0.0 or ms < minimo_ms:
            minimo_ms = ms
        if ms > maximo_ms:
            maximo_ms = ms
        print(
            "Ejecucion " + String(r + 1) + ": " + String(ms)
            + " ms | Checksum (Traza): " + String(checksum)
        )

    var promedio_ms = acumulado_ms / Float64(repeticiones)
    print("------------------------------------------------------")
    print("Tiempo promedio: " + String(promedio_ms) + " ms")
    print("Tiempo minimo:   " + String(minimo_ms) + " ms")
    print("Tiempo maximo:   " + String(maximo_ms) + " ms")
    print("Memoria base de estructuras (3 buffers Float64): " + String(memoria_base_mb) + " MB")
    print("Checksum final (Traza): " + String(checksum))
