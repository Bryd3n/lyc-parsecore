"""
benchmark_matrices.py
Actividad II - Tema 2: Lenguajes y Compiladores (UNEG 2026-II)
Equipo: ParseCore | Integrante: Paola Peña
Algoritmo: multiplicación de matrices densas N x N en f64 (O(N^3)).

Implementación CPython pura: solo listas y bucles nativos, sin NumPy ni
extensiones C, para evidenciar el costo del intérprete y del GIL.

Uso:
    python benchmark_matrices.py                 # N=600, 3 repeticiones
    python benchmark_matrices.py --n 100 --reps 1
    python benchmark_matrices.py --n 600 --reps 3

Mide:
- Tiempo de cada ejecución y promedio/min/max (ms).
- Memoria pico real del proceso (VmHWM / Max RSS) en MB.
"""

from __future__ import annotations

import argparse
import platform
import sys
import time


N_POR_DEFECTO = 600
REPETICIONES_POR_DEFECTO = 3


def inicializar_matriz(n: int, factor_fila: int) -> list[float]:
    """Crea una matriz n x n plana (row-major) con la fórmula acordada."""
    total = n * n
    matriz = [0.0] * total
    for i in range(n):
        base = i * n
        for j in range(n):
            matriz[base + j] = ((i * factor_fila + j) % 100) * 0.01
    return matriz


def multiplicar_matrices(a: list[float], b: list[float], n: int) -> list[float]:
    """
    Multiplica C = A * B con orden de bucles i-k-j (mejor localidad de caché).
    Los índices se calculan una vez por fila para reducir trabajo en el
    bucle interno; aun así, cada acceso pasa por la VM de CPython.
    """
    c = [0.0] * (n * n)
    for i in range(n):
        fila_i = i * n
        for k in range(n):
            aik = a[fila_i + k]
            fila_k = k * n
            for j in range(n):
                c[fila_i + j] += aik * b[fila_k + j]
    return c


def calcular_traza(c: list[float], n: int) -> float:
    """Suma de la diagonal principal: checksum de validación acordado."""
    suma = 0.0
    for i in range(n):
        suma += c[i * n + i]
    return suma


def _memoria_pico_windows_mb() -> float:
    """PeakWorkingSetSize del proceso actual en Windows (vía psapi)."""
    try:
        import ctypes
        from ctypes import wintypes

        class PROCESS_MEMORY_COUNTERS(ctypes.Structure):
            _fields_ = [
                ("cb", wintypes.DWORD),
                ("PageFaultCount", wintypes.DWORD),
                ("PeakWorkingSetSize", ctypes.c_size_t),
                ("WorkingSetSize", ctypes.c_size_t),
                ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                ("PagefileUsage", ctypes.c_size_t),
                ("PeakPagefileUsage", ctypes.c_size_t),
            ]

        contadores = PROCESS_MEMORY_COUNTERS()
        contadores.cb = ctypes.sizeof(contadores)
        obtener = ctypes.windll.psapi.GetProcessMemoryInfo
        obtener.argtypes = [
            wintypes.HANDLE,
            ctypes.POINTER(PROCESS_MEMORY_COUNTERS),
            wintypes.DWORD,
        ]
        obtener.restype = wintypes.BOOL
        proceso = ctypes.windll.kernel32.GetCurrentProcess()
        if obtener(proceso, ctypes.byref(contadores), contadores.cb):
            return contadores.PeakWorkingSetSize / (1024.0 * 1024.0)
    except Exception:
        pass
    return 0.0


def obtener_memoria_pico_mb() -> float:
    """
    Memoria pico real del proceso.
    - Linux: VmHWM de /proc/self/status (igual que la implementación Rust).
    - Windows: PeakWorkingSetSize vía psapi.
    - Fallback: resource.ru_maxrss (KB en Linux).
    """
    try:
        with open("/proc/self/status", "r", encoding="utf-8") as status:
            for linea in status:
                if linea.startswith("VmHWM:"):
                    partes = linea.split()
                    if len(partes) >= 2:
                        return float(partes[1]) / 1024.0
    except OSError:
        pass

    if sys.platform == "win32":
        memoria = _memoria_pico_windows_mb()
        if memoria > 0.0:
            return memoria

    try:
        import resource

        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0
    except (ImportError, AttributeError):
        return 0.0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Benchmark CPython: multiplicación de matrices densas O(N^3)"
    )
    parser.add_argument("--n", type=int, default=N_POR_DEFECTO, help="Tamaño N (default: 600)")
    parser.add_argument(
        "--reps",
        type=int,
        default=REPETICIONES_POR_DEFECTO,
        help="Repeticiones medidas (default: 3)",
    )
    args = parser.parse_args()

    if args.n <= 0 or args.reps <= 0:
        parser.error("--n y --reps deben ser enteros positivos")

    n = args.n
    repeticiones = args.reps

    print("=== BENCHMARKING ACTIVIDAD II: PYTHON (CPython VM) ===")
    print(f"Implementación: {platform.python_implementation()} {platform.python_version()}")
    print(f"Algoritmo: Multiplicación de Matrices Densas {n}x{n} (f64)")
    print(f"Repeticiones: {repeticiones}")
    print(f"Plataforma: {platform.platform()}")
    print("-" * 56)

    a = inicializar_matriz(n, 1)
    b = inicializar_matriz(n, 2)

    tiempos_ms: list[float] = []
    checksum = 0.0

    for r in range(1, repeticiones + 1):
        inicio = time.perf_counter_ns()
        c = multiplicar_matrices(a, b, n)
        fin = time.perf_counter_ns()

        ms = (fin - inicio) / 1_000_000.0
        tiempos_ms.append(ms)
        checksum = calcular_traza(c, n)
        print(f"Ejecución {r}: {ms:.3f} ms | Checksum (Traza): {checksum:.6f}")

    promedio = sum(tiempos_ms) / len(tiempos_ms)
    minimo = min(tiempos_ms)
    maximo = max(tiempos_ms)
    memoria_pico = obtener_memoria_pico_mb()
    memoria_estructuras = (3 * n * n * 8) / (1024.0 * 1024.0)

    print("-" * 56)
    print(f"Tiempo promedio: {promedio:.3f} ms")
    print(f"Tiempo mínimo:   {minimo:.3f} ms")
    print(f"Tiempo máximo:   {maximo:.3f} ms")
    print(f"Memoria pico real (VmHWM/Max RSS): {memoria_pico:.3f} MB")
    print(f"Memoria base de estructuras (3 buffers f64): {memoria_estructuras:.3f} MB")
    print(f"Checksum final (Traza): {checksum:.6f}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
