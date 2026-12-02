#PMM GEM with only one output figure final

import sys
import numpy as np
import matplotlib.pyplot as plt
import os

save_dir = r"D:\ammu\Dr.Shivaganga R\Mypaper\conference\conference 2 - bioinformatics\fig"
os.makedirs(save_dir, exist_ok=True)

def save_figure(filename):
    path = os.path.join(save_dir, filename)
    plt.savefig(path, dpi=300, bbox_inches='tight')
    print("Saved absolute path:", os.path.abspath(path))

print("Enter text t1")
a = input().strip().lower()
a = list(a)

symbols = ['a', 'g', 'c', 't']

# -----------------------------------
# Construct PMM
# -----------------------------------
temp = {ch: [] for ch in symbols}

for i in range(len(a)):
    if a[i] in temp:
        temp[a[i]].append(i + 1)   # 1-based indexing

max_len = max(len(temp[ch]) for ch in symbols)

PMM = []
for ch in symbols:
    row = temp[ch] + [0] * (max_len - len(temp[ch]))
    PMM.append(row)

print("\nPMM")
for i in range(len(PMM)):
    for j in range(len(PMM[i])):
        print(PMM[i][j], end=" ")
    print()

# dictionary form for searching
PMM_dict = {symbols[i]: [x for x in PMM[i] if x != 0] for i in range(len(symbols))}

# -----------------------------------
# Read pattern
# -----------------------------------
print("\nEnter pattern")
p = input().strip().lower()
p = list(p)

# -----------------------------------
# Construct GEM
# -----------------------------------
temp_pattern = {ch: [] for ch in symbols}

for i in range(len(p)):
    if p[i] in temp_pattern:
        temp_pattern[p[i]].append(i + 1)

gem_rows = []

for ch in symbols:
    pos = temp_pattern[ch]

    if len(pos) == 0:
        gem_rows.append([])
    else:
        first = pos[0]
        row = [first]
        for x in pos[1:]:
            row.append(x - first)
        gem_rows.append(row)

max_gem_len = max(len(row) for row in gem_rows) if gem_rows else 0

GEM = []
for row in gem_rows:
    GEM.append(row + [0] * (max_gem_len - len(row)))

print("\nGEM")
for i in range(len(GEM)):
    for j in range(len(GEM[i])):
        print(GEM[i][j], end=" ")
    print()

GEM_dict = {symbols[i]: [x for x in GEM[i] if x != 0] for i in range(len(symbols))}

# -----------------------------------
# Phase II Searching (corrected)
# -----------------------------------
print("\nSearching...")

matches = []

anchor = p[0]                      # first symbol of pattern
anchor_candidates = PMM_dict[anchor]

# symbols appearing in pattern, in order of first appearance
pattern_symbols = []
for ch in p:
    if ch not in pattern_symbols:
        pattern_symbols.append(ch)

for s in anchor_candidates:

    valid = True

    # -----------------------------------
    # Step 1: validate anchor symbol p[0]
    # -----------------------------------
    anchor_gem = GEM_dict[anchor]

    for offset in anchor_gem[1:]:   # skip first entry
        pos = s + offset

        if pos not in PMM_dict[anchor]:
            valid = False
            break

    if not valid:
        continue

    # save valid start position
    start_index = s

    # -----------------------------------
    # Step 2: validate remaining symbols
    # -----------------------------------
    for ch in pattern_symbols[1:]:

        gem_row = GEM_dict[ch]

        if len(gem_row) == 0:
            continue

        # expected first occurrence of this symbol
        symbol_start = start_index + gem_row[0] - 1

        if symbol_start not in PMM_dict[ch]:
            valid = False
            break

        # validate remaining offsets of this symbol
        for offset in gem_row[1:]:
            pos = symbol_start + offset

            if pos not in PMM_dict[ch]:
                valid = False
                break

        if not valid:
            break

    if valid:
        matches.append(start_index)

# -----------------------------------
# Output
# -----------------------------------
if len(matches) == 0:
    print("No pattern occurrence found.")
else:
    print("Pattern occurs at position(s):", matches)


import matplotlib.pyplot as plt

# -----------------------------------
# Publication-style figure for long sequences
# -----------------------------------

anchor = p[0]
anchor_candidates = PMM_dict[anchor]

# rejected candidate positions
rejected = [x for x in anchor_candidates if x not in matches]

plt.figure(figsize=(14, 2.8))

# -----------------------------------
# Baseline of DNA sequence
# -----------------------------------
plt.hlines(
    y=1,
    xmin=1,
    xmax=len(a),
    linewidth=2,
    color='gray'
)

# -----------------------------------
# PMM anchor candidate positions
# -----------------------------------
plt.scatter(
    anchor_candidates,
    [1.03] * len(anchor_candidates),
    s=20,
    color='black',
    label='PMM candidates'
)

# -----------------------------------
# Rejected positions after GEM pruning
# -----------------------------------
for x in rejected:
    plt.vlines(
        x=x,
        ymin=0.988,
        ymax=1.012,
        linewidth=1.2,
        color='gray'
    )

# -----------------------------------
# Accepted motif occurrences
# -----------------------------------
for idx, s in enumerate(matches, start=1):

    end = s + len(p) - 1

    # motif span highlighted in RED
    plt.hlines(
        y=1,
        xmin=s,
        xmax=end,
        linewidth=6,
        color='red'
    )

    # motif labels
    if len(matches) <= 15 or idx % max(1, len(matches)//10) == 0:

        plt.text(
            s,
            1.045,
            f"M{idx}",
            fontsize=8,
            color='red',
            fontweight='bold'
        )

# -----------------------------------
# Dynamic x-axis tick spacing
# -----------------------------------
if len(a) <= 100:
    step = 10
elif len(a) <= 500:
    step = 25
elif len(a) <= 1000:
    step = 50
else:
    step = max(100, len(a)//12)

ticks = list(range(1, len(a) + 1, step))
plt.xticks(ticks)

# -----------------------------------
# Axis formatting
# -----------------------------------
plt.xlim(1, len(a))
plt.ylim(0.965, 1.07)

plt.yticks([])

plt.xlabel("Sequence position", fontsize=11)
plt.title(
    "Locating motif",
    fontsize=12,
    fontweight='bold'
)

# clean publication-style frame
ax = plt.gca()

ax.spines['left'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

# -----------------------------------
# Layout and saving
# -----------------------------------
plt.tight_layout()

save_figure("figure001.png")

plt.show()
plt.close()
