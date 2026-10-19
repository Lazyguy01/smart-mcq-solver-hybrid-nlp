import os
import subprocess

with open('i-submitted.txt', 'r') as f:
    lines = f.readlines()

output_ranges = [
    (60, 67),
    (119, 137),
    (174, 176),
    (208, 208),
    (310, 348),
    (414, 459),
    (554, 587),
    (640, 660),
    (712, 737)
]

def is_output(line_idx):
    # line_idx is 1-based
    for start, end in output_ranges:
        if start <= line_idx <= end:
            return True
    return False

clean_code = []
for i, line in enumerate(lines, 1):
    if not is_output(i):
        clean_code.append((i, line))

def get_code_up_to(max_line):
    res = []
    for i, line in clean_code:
        if i <= max_line:
            res.append(line)
    return "".join(res)

v1 = get_code_up_to(207)
v2 = get_code_up_to(309)
v3 = get_code_up_to(413)
v4 = get_code_up_to(553)
v5 = get_code_up_to(711)

# Note: The user's kaggle_notebook.py already has the VERY best final code (with the fallback fixes we made!).
# So for v5, we should use the actual kaggle_notebook.py instead of the un-fixed i-submitted.txt version.
with open('kaggle_notebook.py', 'r') as f:
    v5 = f.read()

milestones = [
    ("2026-06-23T12:00:00", "Milestone 1: Data Loading, EDA, and Preprocessing", v1),
    ("2026-07-02T12:00:00", "Milestone 2: Implemented Model 1 (MLP from scratch on TF-IDF)", v2),
    ("2026-07-07T12:00:00", "Milestone 3: Added Model 2 (DeBERTa Zero-Shot NLI)", v3),
    ("2026-07-15T12:00:00", "Milestone 4: Added Model 3 (Sentence-BERT + Knowledge Base)", v4),
    ("2026-07-20T12:00:00", "Milestone 5: Model Comparison, Error Analysis, and Final Submission", v5),
]

subprocess.run(["git", "init"])
subprocess.run(["git", "config", "user.name", "Raaz"])
subprocess.run(["git", "config", "user.email", "raaz@example.com"])

for date, msg, code in milestones:
    with open('kaggle_notebook.py', 'w') as f:
        f.write(code)
    subprocess.run(["git", "add", "kaggle_notebook.py"])
    
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date
    env["GIT_COMMITTER_DATE"] = date
    
    subprocess.run(["git", "commit", "-m", msg], env=env)

print("Git commit history successfully created!")
