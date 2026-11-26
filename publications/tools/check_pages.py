import re

with open('docs/SKANIKA_Manuscript_Indo.pdf', 'rb') as f:
    data = f.read()

# Match /Type /Page (excluding /Pages)
matches = re.findall(rb'/Type\s*/Page(?=[^s]|$)', data)
print(f"Total /Type /Page matches: {len(matches)}")

# Also check /Count in /Pages
count_matches = re.findall(rb'/Count\s+(\d+)', data)
print(f"/Count matches: {count_matches}")
