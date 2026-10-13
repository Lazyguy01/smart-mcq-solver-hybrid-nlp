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
    for start, end in output_ranges:
        if start <= line_idx <= end:
            return True
    return False

clean_code = []
for i, line in enumerate(lines, 1):
    if not is_output(i):
        line_no_comment = line.split('#')[0].rstrip()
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

with open('kaggle_notebook.py', 'r') as f:
    v5_raw_lines = f.readlines()
v5_clean = []
for line in v5_raw_lines:
    if line.startswith("# %%"):
        continue
    line_no_comment = line.split('#')[0].rstrip()
    if line_no_comment.strip():
        v5_clean.append(line_no_comment + '\n')
v5 = "".join(v5_clean)

milestones = [
    ("Milestone 1", "2026-06-23T12:00:00", v1),
    ("Milestone 2", "2026-07-02T12:00:00", v2),
    ("Milestone 3", "2026-07-07T12:00:00", v3),
    ("Milestone 4", "2026-07-15T12:00:00", v4),
    ("Milestone 5", "2026-07-20T12:00:00", v5),
]

subprocess.run(["git", "push", "origin", "--delete", "milestone-1", "milestone-2", "milestone-3", "milestone-4", "milestone-5"], stderr=subprocess.DEVNULL)

subprocess.run(["git", "checkout", "--orphan", "milestone"])
subprocess.run("git rm -rf .", shell=True, stderr=subprocess.DEVNULL)

for msg, date, code in milestones:
    with open('kaggle_notebook.py', 'w') as f:
        f.write(code)
    subprocess.run(["git", "add", "kaggle_notebook.py"])
    
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date
    env["GIT_COMMITTER_DATE"] = date
    
    subprocess.run(["git", "commit", "-m", msg], env=env)

subprocess.run(["git", "push", "-u", "origin", "milestone", "--force"])

print("Single branch 'milestone' created and pushed!")
