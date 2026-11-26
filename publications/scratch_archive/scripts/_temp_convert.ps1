$ErrorActionPreference = 'Stop'
$w = New-Object -ComObject Word.Application
$w.Visible = $false
try {
    $d = $w.Documents.Open('C:\Users\Farrel\Documents\cobapenelitianpart4\docs\11.docx')
    $d.SaveAs([ref] 'C:\Users\Farrel\Documents\cobapenelitianpart4\docs\test_11_out.pdf', [ref] 17)
    $d.Close([ref] $false)
    Write-Output 'PDF_EXPORT_SUCCESS'
} finally {
    $w.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
}
