$ErrorActionPreference = "Stop"
$docx = (Resolve-Path "test_jiska_output.docx").Path
$pdf = [System.IO.Path]::ChangeExtension($docx, ".pdf")
Write-Host "Opening Word COM..."
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
try {
    Write-Host "Opening document: $docx"
    $d = $w.Documents.Open($docx)
    Write-Host "Saving as PDF: $pdf"
    $d.SaveAs([ref]$pdf, [ref]17)
    $d.Close([ref]$false)
    Write-Host "SUCCESS_PDF_CREATED"
}
catch {
    Write-Host "ERROR: $_"
}
finally {
    $w.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($w) | Out-Null
}
