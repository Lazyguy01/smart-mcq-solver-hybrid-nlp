import docx
from docx.shared import Inches
import re

doc = docx.Document()
with open('Final_Project_Report.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_code_block = False

for line in lines:
    clean_line = line.strip()
    if not clean_line:
        continue
    
    if clean_line.startswith('```'):
        in_code_block = not in_code_block
        continue
        
    if in_code_block:
        doc.add_paragraph(clean_line)
        continue

    # Headings
    if clean_line.startswith('# '):
        doc.add_heading(clean_line[2:], level=1)
    elif clean_line.startswith('## '):
        doc.add_heading(clean_line[3:], level=2)
    elif clean_line.startswith('### '):
        doc.add_heading(clean_line[4:], level=3)
    # Images
    elif clean_line.startswith('![') and '](' in clean_line:
        match = re.search(r'\!\[.*?\]\((.*?)\)', clean_line)
        if match:
            img_path = match.group(1)
            try:
                doc.add_picture(img_path, width=Inches(5.5))
            except Exception as e:
                print(f"Could not add image {img_path}: {e}")
    # Unordered Lists
    elif clean_line.startswith('* ') or clean_line.startswith('- '):
        text = clean_line[2:].replace('**', '').replace('_', '')
        doc.add_paragraph(text, style='List Bullet')
    # Ordered Lists
    elif re.match(r'^\d+\.\s', clean_line):
        text = clean_line.split(' ', 1)[1].replace('**', '').replace('_', '')
        doc.add_paragraph(text, style='List Number')
    # Tables (Basic handling)
    elif clean_line.startswith('|'):
        doc.add_paragraph(clean_line)
    # Horizontal rules
    elif clean_line.startswith('---'):
        continue
    # Normal paragraph
    else:
        text = clean_line.replace('**', '')
        doc.add_paragraph(text)

doc.save('Final_Project_Report.docx')
print("Successfully generated Final_Project_Report.docx")
