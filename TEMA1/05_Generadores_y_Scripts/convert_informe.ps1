$word = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $docPath = "C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\Informe_Tema1_ParseCore.docx"
    $pdfPath = "C:\Users\bc151\Documents\UNIVERSIDAD\Semestre VII\Lenguajes y Compiladores\02_Temas_y_Proyectos\Tema 1\Informe_Tema1_ParseCore.pdf"
    Write-Host "Abriendo docx..."
    $doc = $word.Documents.Open($docPath)
    Write-Host "Guardando PDF..."
    $doc.SaveAs([ref]$pdfPath, [ref]17)
    $doc.Close([ref]$false)
    Write-Host "Informe PDF creado exitosamente: $pdfPath"
}
catch {
    Write-Host "Error al exportar Word: $_"
}
finally {
    if ($word) {
        $word.Quit()
    }
}
