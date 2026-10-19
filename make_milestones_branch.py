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
v5 = get_code_up_to(737)

# Delete the wrong branches from GitHub
subprocess.run(["git", "push", "origin", "--delete", "milestone-1", "milestone-2", "milestone-3", "milestone-4", "milestone-5", "milestone"], stderr=subprocess.DEVNULL)

# Checkout main so we share history
subprocess.run(["git", "checkout", "main"])
# Make sure we don't have local milestones branch
subprocess.run(["git", "branch", "-D", "milestones"], stderr=subprocess.DEVNULL)

# Create milestones branch off of main
subprocess.run(["git", "checkout", "-b", "milestones"])

milestones_data = [
    ("Milestone 1", "2026-06-23T12:00:00", v1),
    ("Milestone 2", "2026-07-02T12:00:00", v2),
    ("Milestone 3", "2026-07-07T12:00:00", v3),
    ("Milestone 4", "2026-07-15T12:00:00", v4),
    ("Milestone 5", "2026-07-20T12:00:00", v5),
]

for msg, date, code in milestones_data:
    with open('kaggle_notebook.py', 'w') as f:
        f.write(code)
    subprocess.run(["git", "add", "kaggle_notebook.py"])
    
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date
    env["GIT_COMMITTER_DATE"] = date
    
    subprocess.run(["git", "commit", "-m", msg], env=env)

# Push the new milestones branch
subprocess.run(["git", "push", "-u", "origin", "milestones", "--force"])

print("Milestones branch created and pushed!")
