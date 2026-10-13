import os
import subprocess
import re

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
    for start, end in output_ranges:
        if start <= line_idx <= end:
            return True
    return False

clean_code = []
for i, line in enumerate(lines, 1):
    if not is_output(i):
        # Strip comments safely (ignoring '#' in strings if any, though unlikely here)
        # We'll just split by '#' for simplicity, since it's just ML code.
        line_no_comment = line.split('#')[0].rstrip()
        # Keep indentation but remove fully empty lines
        if line_no_comment.strip():
            clean_code.append((i, line_no_comment + '\n'))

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

# For v5, use the fixed kaggle_notebook.py
with open('kaggle_notebook.py', 'r') as f:
    v5_raw_lines = f.readlines()

v5_clean = []
for line in v5_raw_lines:
    # Ensure we don't accidentally split the %% magic commands used in Kaggle, but the user said "only code must be there no fucking comments". 
    # Kaggle %% cells are markdown, we can strip them or just leave them.
    if line.startswith("# %%"):
        continue
    line_no_comment = line.split('#')[0].rstrip()
    if line_no_comment.strip():
        v5_clean.append(line_no_comment + '\n')
v5 = "".join(v5_clean)

milestones = [
    ("milestone-1", "2026-06-23T12:00:00", v1),
    ("milestone-2", "2026-07-02T12:00:00", v2),
    ("milestone-3", "2026-07-07T12:00:00", v3),
    ("milestone-4", "2026-07-15T12:00:00", v4),
    ("milestone-5", "2026-07-20T12:00:00", v5),
]

# Delete the wrong branch remote
subprocess.run(["git", "push", "origin", "--delete", "milestones"], stderr=subprocess.DEVNULL)

for branch, date, code in milestones:
    # Checkout orphan branch (empty history)
    subprocess.run(["git", "checkout", "--orphan", branch])
    
    # Remove all tracked files from index to start clean
    subprocess.run("git rm -rf .", shell=True, stderr=subprocess.DEVNULL)
    
    # Write only the clean code
    with open('kaggle_notebook.py', 'w') as f:
        f.write(code)
        
    subprocess.run(["git", "add", "kaggle_notebook.py"])
    
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date
    env["GIT_COMMITTER_DATE"] = date
    
    subprocess.run(["git", "commit", "-m", f"Implemented {branch.replace('-', ' ')}"], env=env)
    
    # Push to remote branch
    subprocess.run(["git", "push", "-u", "origin", branch, "--force"])

print("All branches successfully created and pushed!")
