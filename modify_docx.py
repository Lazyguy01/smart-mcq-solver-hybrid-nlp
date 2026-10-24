import docx
from docx.shared import Inches, Pt
import re

doc = docx.Document('DL GenAI Project Report Guidelines.docx')

# Remove all existing paragraphs to replace with our content but keep styles
for p in doc.paragraphs:
    p._element.getparent().remove(p._element)

with open('Final_Project_Report.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_code_block = False

def check_and_insert_images(text, document):
    if "Visualizing this confirmed that there were no severe class imbalances" in text:
        try: document.add_picture('answer_dist.png', width=Inches(4.5))
        except: pass
    if "MCQSolverMLP" in text:
        try: document.add_picture('diagram_mlp.png', width=Inches(4.5))
        except: pass
    if "cross-encoder/nli-deberta-v3-base" in text:
        try: document.add_picture('diagram_deberta.png', width=Inches(4.5))
        except: pass
    if "Siamese sequence network architecture" in text:
        try: document.add_picture('diagram_sbert.png', width=Inches(4.5))
        except: pass
    if "F1 (Macro)" in text:
        try: document.add_picture('model_compare.png', width=Inches(4.5))
        except: pass
    if "As seen in the confusion matrix below" in text:
        try: document.add_picture('confusion_matrix.png', width=Inches(4.0))
        except: pass

def add_bold_heading(text, level, document):
    try:
        document.add_heading(text, level=level)
    except:
        p = document.add_paragraph()
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(14 if level == 1 else (12 if level == 2 else 11))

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
        add_bold_heading(clean_line[2:], 1, doc)
    elif clean_line.startswith('## '):
        add_bold_heading(clean_line[3:], 2, doc)
    elif clean_line.startswith('### '):
        add_bold_heading(clean_line[4:], 3, doc)
        
    # Skip the AI images from the markdown
    elif clean_line.startswith('![') and '](' in clean_line:
        continue 
    
    # Unordered Lists
    elif clean_line.startswith('* ') or clean_line.startswith('- '):
        text = clean_line[2:].replace('**', '').replace('_', '')
        try:
            doc.add_paragraph(text, style='List Bullet')
        except:
            doc.add_paragraph(text)
        check_and_insert_images(text, doc)
    
    # Ordered Lists
    elif re.match(r'^\d+\.\s', clean_line):
        text = clean_line.split(' ', 1)[1].replace('**', '').replace('_', '')
        try:
            doc.add_paragraph(text, style='List Number')
        except:
            doc.add_paragraph(text)
        check_and_insert_images(text, doc)
        
    # Tables (Basic handling)
    elif clean_line.startswith('|'):
        doc.add_paragraph(clean_line)
        check_and_insert_images(clean_line, doc)
        
    # Horizontal rules
    elif clean_line.startswith('---'):
        continue
        
    # Normal paragraph
    else:
        text = clean_line.replace('**', '')
        doc.add_paragraph(text)
        check_and_insert_images(text, doc)

doc.save('DL GenAI Project Report Guidelines.docx')
print("Successfully generated condensed DL GenAI Project Report Guidelines.docx")
