$ErrorActionPreference = 'Stop'
$docx = (Resolve-Path 'docs\11.docx').Path
$pdf = [System.IO.Path]::Combine((Split-Path $docx), 'test_11_export.pdf')
Write-Host "Opening: $docx"
$w = New-Object -ComObject Word.Application
$w.Visible = $false
try {
    $d = $w.Documents.Open($docx)
    Write-Host "Exporting to: $pdf"
    $d.ExportAsFixedFormat($pdf, 17)
    Write-Host "Closing doc..."
    $d.Close($false)
    Write-Host "SUCCESS_EXPORTED"
}
finally {
    $w.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
}
