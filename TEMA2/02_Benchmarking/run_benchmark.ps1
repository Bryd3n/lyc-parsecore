param(
    [ValidateSet("menu", "rust", "python", "r", "mojo", "all")]
    [string]$Lang = "menu"
)

$BaseDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$env:Path = "$env:USERPROFILE\.cargo\bin;$env:Path"

# Diccionario central de comandos por lenguaje
$Comandos = @{
    rust = @{
        Nombre  = "Rust (LLVM Release)"
        Carpeta = Join-Path $BaseDir "Rust"
        Check   = { Get-Command cargo -ErrorAction SilentlyContinue }
        Run     = { cargo run --release }
        Install = "winget install -e --id Rustlang.Rustup"
    }
    python = @{
        Nombre  = "Python (CPython VM)"
        Carpeta = Join-Path $BaseDir "Python"
        Check   = { Get-Command python -ErrorAction SilentlyContinue }
        Run     = {
            if (Test-Path "benchmark_matrices.py") {
                python benchmark_matrices.py --n 600 --reps 3
            } else {
                Write-Host "[AVISO] Falta crear Python\benchmark_matrices.py" -ForegroundColor Yellow
            }
        }
        Install = "winget install -e --id Python.Python.3.12"
    }
    r = @{
        Nombre  = "R (GNU R)"
        Carpeta = Join-Path $BaseDir "R"
        Check   = {
            $cmd = Get-Command Rscript -ErrorAction SilentlyContinue
            if ($cmd) { return $cmd }
            $rBins = Get-ChildItem "C:\Program Files\R\*\bin\Rscript.exe" -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | Select-Object -First 1
            if ($rBins) { return $rBins.FullName }
            return $null
        }
        Run     = {
            $rExe = (Get-Command Rscript -ErrorAction SilentlyContinue).Source
            if (-not $rExe) {
                $rExe = (Get-ChildItem "C:\Program Files\R\*\bin\Rscript.exe" -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | Select-Object -First 1).FullName
            }
            if (Test-Path "benchmark_matrices.R") {
                & $rExe --vanilla benchmark_matrices.R 600 3
            } else {
                Write-Host "[AVISO] Falta crear R\benchmark_matrices.R" -ForegroundColor Yellow
            }
        }
        Install = "winget install -e --id RProject.R --accept-package-agreements --accept-source-agreements"
    }
    mojo = @{
        Nombre  = "Mojo (MLIR + LLVM via WSL2)"
        Carpeta = Join-Path $BaseDir "Mojo"
        Check   = {
            $distros = wsl -l -q 2>$null
            if ($LASTEXITCODE -eq 0 -and $distros) { return $true }
            return $null
        }
        Run     = {
            if (Test-Path "benchmark_n600.mojo") {
                # Traduce la carpeta actual (Windows) a su ruta WSL /mnt/<unidad>/...
                $dir   = (Get-Location).Path
                $drive = $dir.Substring(0, 1).ToLower()
                $rest  = ($dir.Substring(2) -replace '\\', '/')
                $wslPath = "/mnt/$drive$rest"
                wsl bash -lc "cd '$wslPath' && (mojo run benchmark_n600.mojo || ~/.pixi/bin/pixi run benchmark)"
            } else {
                Write-Host "[AVISO] Falta crear Mojo\benchmark_n600.mojo" -ForegroundColor Yellow
            }
        }
        Install = "wsl --install -d Ubuntu  (y luego instalar pixi + mojo dentro de Ubuntu)"
    }
}

function Invoke-LangBenchmark([string]$Key) {
    $cfg = $Comandos[$Key]
    Write-Host "`n======================================================" -ForegroundColor Cyan
    Write-Host " Ejecutando: $($cfg.Nombre)" -ForegroundColor Cyan
    Write-Host "======================================================" -ForegroundColor Cyan

    if (-not (& $cfg.Check)) {
        Write-Host "[NO INSTALADO] $($cfg.Nombre) no está disponible todavía." -ForegroundColor Red
        Write-Host "Comando para instalar: $($cfg.Install)" -ForegroundColor Yellow
        return
    }

    Push-Location $cfg.Carpeta
    try {
        & $cfg.Run
    } finally {
        Pop-Location
    }
}

if ($Lang -eq "menu") {
    Write-Host "`n=== DICCIONARIO DE BENCHMARKING (TEMA 2 - PARSECORE) ===" -ForegroundColor Cyan
    foreach ($k in @("rust", "python", "r", "mojo")) {
        $ok = if (& $Comandos[$k].Check) { "[OK]" } else { "[FALTA]" }
        $color = if ($ok -eq "[OK]") { "Green" } else { "Yellow" }
        Write-Host ("  {0,-8} -> {1,-32} {2}" -f $k, $Comandos[$k].Nombre, $ok) -ForegroundColor $color
    }
    Write-Host "`nUso rápido:"
    Write-Host "  .\run_benchmark.ps1 -Lang rust"
    Write-Host "  .\run_benchmark.ps1 -Lang python"
    Write-Host "  .\run_benchmark.ps1 -Lang r"
    Write-Host "  .\run_benchmark.ps1 -Lang mojo"
    Write-Host "  .\run_benchmark.ps1 -Lang all`n"
    exit 0
}

if ($Lang -eq "all") {
    foreach ($k in @("rust", "python", "r", "mojo")) {
        Invoke-LangBenchmark $k
    }
} else {
    Invoke-LangBenchmark $Lang
}
