$word = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $files = @(
        "C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\Guion_Defensa_Tema1_ParseCore.docx",
        "C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\Informe_Tema1_ParseCore.docx"
    )
    foreach ($f in $files) {
        if (Test-Path $f) {
            $pdf = [System.IO.Path]::ChangeExtension($f, ".pdf")
            Write-Host "Convirtiendo $f a PDF..."
            $doc = $word.Documents.Open($f)
            $doc.SaveAs([ref]$pdf, [ref]17) # 17 = wdFormatPDF
            $doc.Close([ref]$false)
            Write-Host "PDF generado exitosamente: $pdf"
        }
    }
}
catch {
    Write-Warning "No se pudo invocar Word COM: $_"
}
finally {
    if ($word) {
        $word.Quit()
    }
}
