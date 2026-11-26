# -*- coding: utf-8 -*-
import zipfile
import re

with zipfile.ZipFile('Template_SKANIKA_2024.docx', 'r') as z:
    for name in z.namelist():
        if name.endswith('.xml'):
            content = z.read(name).decode('utf-8', errors='ignore')
            floats = re.findall(r'w:(?:sz|szCs)\s+w:val="([0-9]+\.[0-9]+)"', content)
            if floats:
                print(f'{name}: found float sz values:', set(floats))
