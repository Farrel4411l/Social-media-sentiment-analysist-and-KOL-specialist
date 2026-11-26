import zipfile
import xml.etree.ElementTree as ET

z_orig = zipfile.ZipFile("docs/5_JISKa_Manuscript_With_Conclusion_Figure.docx", "r")
z_mod = zipfile.ZipFile("docs/5.docx", "r")

root_orig = ET.fromstring(z_orig.read("word/document.xml"))
root_mod = ET.fromstring(z_mod.read("word/document.xml"))

ns = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math'
}

body_orig = root_orig.find('w:body', ns)
body_mod = root_mod.find('w:body', ns)

children_orig = list(body_orig)
children_mod = list(body_mod)

print(f"Body children count: Orig={len(children_orig)}, Mod={len(children_mod)}")

# Let's inspect paragraphs and tables sequentially
for i in range(max(len(children_orig), len(children_mod))):
    if i >= len(children_orig):
        print(f"Extra child in mod at index {i}: {children_mod[i].tag}")
        continue
    if i >= len(children_mod):
        print(f"Missing child in mod at index {i}: {children_orig[i].tag}")
        continue
    
    el_orig = children_orig[i]
    el_mod = children_mod[i]
    
    tag_o = el_orig.tag.split('}')[-1]
    tag_m = el_mod.tag.split('}')[-1]
    
    txt_o = "".join(el_orig.itertext()).strip()
    txt_m = "".join(el_mod.itertext()).strip()
    
    if txt_o != txt_m:
        print(f"\n[Index {i}] Text difference ({tag_o} vs {tag_m}):")
        print(f"  ORIG: {repr(txt_o.encode('ascii', errors='backslashreplace').decode('ascii'))}")
        print(f"  MOD : {repr(txt_m.encode('ascii', errors='backslashreplace').decode('ascii'))}")
    elif tag_o != tag_m:
        print(f"\n[Index {i}] Tag difference: {tag_o} vs {tag_m}")
