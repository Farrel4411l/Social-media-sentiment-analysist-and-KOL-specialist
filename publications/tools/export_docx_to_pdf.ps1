param (
    [Parameter(Mandatory=$true)]
    [string]$DocxPath,
    [Parameter(Mandatory=$true)]
    [string]$PdfPath
)

$ErrorActionPreference = 'Stop'
$DocxFullPath = [System.IO.Path]::GetFullPath($DocxPath)
$PdfFullPath = [System.IO.Path]::GetFullPath($PdfPath)

Write-Host "Converting '$DocxFullPath' to '$PdfFullPath'..."

if (-not (Test-Path $DocxFullPath)) {
    Write-Error "Source file does not exist: $DocxFullPath"
    exit 1
}

$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open($DocxFullPath)
    $doc.SaveAs([ref] $PdfFullPath, [ref] 17)
    $doc.Close([ref] $false)
    Write-Output "PDF_EXPORT_SUCCESS"
}
catch {
    Write-Error "Error during conversion: $_"
    exit 1
}
finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
}
