import zipfile
import difflib

z1 = zipfile.ZipFile("docs/5_JISKa_Manuscript_With_Conclusion_Figure.docx", "r")
z2 = zipfile.ZipFile("docs/5.docx", "r")

files1 = set(z1.namelist())
files2 = set(z2.namelist())

print("Files only in orig:", files1 - files2)
print("Files only in mod:", files2 - files1)
print("Files in both:", len(files1 & files2))

common_files = files1 & files2
for fname in sorted(common_files):
    if fname.endswith(".png") or fname.endswith(".jpeg"):
        continue
    c1 = z1.read(fname).decode('utf-8', errors='ignore')
    c2 = z2.read(fname).decode('utf-8', errors='ignore')
    if c1 != c2:
        print(f"\n=== FILE MODIFIED: {fname} ===")
        # Check difference in length
        print(f"Len orig: {len(c1)}, Len mod: {len(c2)}")
        # If document.xml, let's show differences
        if fname == "word/document.xml":
            pass
        else:
            diff = list(difflib.unified_diff(c1.splitlines(), c2.splitlines(), n=2))
            for l in diff[:20]:
                print(l)
