import zipfile
import re

z = zipfile.ZipFile("docs/5.docx", "r")
for name in z.namelist():
    if name.endswith(".xml"):
        content = z.read(name).decode("utf-8", errors="ignore")
        # Search for indonesian words that might indicate notes or lecturer revisions
        matches = re.findall(r'([^<>]{0,50}(?:ganti|judul|revisi|dosen|catatan|kurang|salah|tambah|hapus|cek)[^<>]{0,50})', content, re.IGNORECASE)
        if matches:
            print(f"=== MATCHES IN {name} ===")
            for m in set(matches):
                # filter out normal paper words if any
                print("  ->", m.strip())
