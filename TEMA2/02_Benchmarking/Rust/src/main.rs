use std::time::Instant;

/// Tamaño de las matrices cuadradas (N x N).
/// Con N = 600 se ejecutan N^3 = 216,000,000 operaciones multiply-add (O(N^3)).
const N: usize = 600;

/// Obtiene el consumo de memoria pico (Working Set) en MB en Windows/Linux sin dependencias externas.
fn obtener_memoria_pico_mb() -> f64 {
    #[cfg(target_os = "linux")]
    {
        if let Ok(status) = std::fs::read_to_string("/proc/self/status") {
            for linea in status.lines() {
                if linea.starts_with("VmHWM:") {
                    let partes: Vec<&str> = linea.split_whitespace().collect();
                    if partes.len() >= 2 {
                        if let Ok(kb) = partes[1].parse::<f64>() {
                            return kb / 1024.0;
                        }
                    }
                }
            }
        }
    }
    // Estimación analítica mínima de los 3 buffers contiguos en heap: 3 * N * N * 8 bytes (f64)
    let bytes_matrices = (3 * N * N * std::mem::size_of::<f64>()) as f64;
    bytes_matrices / (1024.0 * 1024.0)
}

/// Inicializa una matriz N x N almacenada en vector plano contiguo (row-major) para localidad de caché.
fn inicializar_matriz(n: usize, factor_fila: usize) -> Vec<f64> {
    let mut matriz = vec![0.0_f64; n * n];
    for i in 0..n {
        for j in 0..n {
            matriz[i * n + j] = (((i * factor_fila + j) % 100) as f64) * 0.01;
        }
    }
    matriz
}

/// Multiplicación de matrices densas C = A * B con orden de bucles i-k-j para maximizar caché L1/L2.
fn multiplicar_matrices(a: &[f64], b: &[f64], n: usize) -> Vec<f64> {
    let mut c = vec![0.0_f64; n * n];

    for i in 0..n {
        let fila_a = i * n;
        let fila_c = i * n;
        for k in 0..n {
            let aik = a[fila_a + k];
            let fila_b = k * n;
            for j in 0..n {
                c[fila_c + j] += aik * b[fila_b + j];
            }
        }
    }
    c
}

/// Calcula la traza (suma de la diagonal principal) como checksum de validación.
/// Evita que el compilador LLVM elimine los cálculos mediante Dead Code Elimination (DCE).
fn calcular_traza(c: &[f64], n: usize) -> f64 {
    let mut suma = 0.0_f64;
    for i in 0..n {
        suma += c[i * n + i];
    }
    suma
}

fn main() {
    let repeticiones: usize = 3;
    let mut tiempos_ms: Vec<f64> = Vec::with_capacity(repeticiones);

    let a = inicializar_matriz(N, 1);
    let b = inicializar_matriz(N, 2);

    println!("=== BENCHMARKING ACTIVIDAD II: RUST (LLVM Release) ===");
    println!("Algoritmo: Multiplicación de Matrices Densas {}x{} (f64)", N, N);

    for r in 1..=repeticiones {
        let inicio = Instant::now();
        let c = multiplicar_matrices(&a, &b, N);
        let duracion = inicio.elapsed();

        let ms = duracion.as_secs_f64() * 1000.0;
        tiempos_ms.push(ms);
        let checksum = calcular_traza(&c, N);

        println!("Ejecución {}: {:.3} ms | Checksum (Traza): {:.6}", r, ms, checksum);
    }

    let promedio_ms: f64 = tiempos_ms.iter().sum::<f64>() / (repeticiones as f64);
    let memoria_mb = obtener_memoria_pico_mb();

    println!("------------------------------------------------------");
    println!("Tiempo promedio: {:.3} ms", promedio_ms);
    println!("Memoria base de estructuras (3 buffers f64): {:.3} MB", memoria_mb);
}
