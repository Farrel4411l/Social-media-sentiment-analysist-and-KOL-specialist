# -*- coding: utf-8 -*-
import subprocess
import os
import sys

def convert_to_pdf(docx_path, pdf_path):
    docx_path = os.path.abspath(docx_path)
    pdf_path = os.path.abspath(pdf_path)
    
    ps_script_content = f"""$ErrorActionPreference = 'Stop'
$w = New-Object -ComObject Word.Application
$w.Visible = $false
try {{
    $d = $w.Documents.Open('{docx_path}')
    $d.SaveAs([ref] '{pdf_path}', [ref] 17)
    $d.Close([ref] $false)
    Write-Output 'PDF_EXPORT_SUCCESS'
}} finally {{
    $w.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
}}
"""
    temp_ps1 = os.path.abspath("_temp_convert.ps1")
    with open(temp_ps1, "w", encoding="utf-8") as f:
        f.write(ps_script_content)
        
    try:
        res = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", temp_ps1],
            capture_output=True,
            text=True,
            timeout=60
        )
        print("STDOUT:", res.stdout.strip())
        if res.stderr.strip():
            print("STDERR:", res.stderr.strip())
    except subprocess.TimeoutExpired:
        print("[ERROR] Conversion timed out after 60s")
    finally:
        if os.path.exists(temp_ps1):
            os.remove(temp_ps1)
            
    if os.path.exists(pdf_path):
        print(f"[OK] Generated PDF: {pdf_path} ({os.path.getsize(pdf_path):,} bytes)")
        return True
    else:
        print(f"[ERROR] PDF generation failed for {docx_path}")
        return False

if __name__ == "__main__":
    docx = sys.argv[1] if len(sys.argv) > 1 else "docs/11.docx"
    pdf = sys.argv[2] if len(sys.argv) > 2 else "docs/test_11_out.pdf"
    convert_to_pdf(docx, pdf)
