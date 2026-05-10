# figure1_objective_as_observation.py
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5.5))

# ── Left panel: low‑rank C (GDP‑only) ────────────────────────────────────────
ax1.set_xlim(0, 12)
ax1.set_ylim(0, 12)
ax1.axis('off')
ax1.set_title('Low‑dimensional value architecture\n(dim(V) = 1)', fontsize=12, fontweight='bold')

# State vector x – label a few dimensions explicitly
state_dims = [
    ('Ecological\nhealth',    '#cbd5e1'),
    ('Care work',             '#cbd5e1'),
    ('Social trust',          '#cbd5e1'),
    ('Health\noutcomes',      '#cbd5e1'),
    ('Education\nquality',    '#cbd5e1'),
    ('Political\nlegitimacy', '#cbd5e1'),
    ('Innovation\ncapacity',  '#cbd5e1'),
    ('Community\ncohesion',   '#cbd5e1'),
    ('GDP',                   '#fca5a5'),  # highlighted – the only one that survives
]
for i, (label, color) in enumerate(state_dims):
    y = 10.8 - i * 1.05
    ax1.add_patch(mpatches.FancyBboxPatch((0.5, y - 0.35), 2.8, 0.7,
                     boxstyle="round,pad=0.05", facecolor=color, edgecolor='black'))
    ax1.text(1.9, y, label, ha='center', va='center', fontsize=6.5)

# Matrix C (low‑rank – only GDP row)
for i in range(9):
    color = '#fca5a5' if i == 8 else '#e5e7eb'
    ax1.add_patch(mpatches.FancyBboxPatch((4.2, 10.8 - i * 1.05 - 0.35), 1.8, 0.7,
                     boxstyle="round,pad=0.05", facecolor=color, edgecolor='black'))
ax1.text(5.1, 11.3, 'C', ha='center', fontsize=8, fontweight='bold')

# Output y
ax1.add_patch(mpatches.FancyBboxPatch((7.5, 5.2 - 0.35), 2.2, 0.7,
                 boxstyle="round,pad=0.05", facecolor='#fca5a5', edgecolor='black'))
ax1.text(8.6, 5.2, 'y = GDP', ha='center', fontsize=8, fontweight='bold')

# Arrows
ax1.annotate('', xy=(4.2, 6.0), xytext=(3.3, 6.0), arrowprops=dict(arrowstyle='->', lw=1.5))
ax1.annotate('', xy=(7.5, 6.0), xytext=(6.0, 6.0), arrowprops=dict(arrowstyle='->', lw=1.5))

ax1.text(8.5, 1.8, 'High‑dimensional reality\ncompressed to single metric',
         ha='center', fontsize=8.5, style='italic', color='gray')

# ── Right panel: full‑rank C ─────────────────────────────────────────────────
ax2.set_xlim(0, 12)
ax2.set_ylim(0, 12)
ax2.axis('off')
ax2.set_title('Higher‑dimensional value architecture\n(dim(V) > 1)', fontsize=12, fontweight='bold')

multi_dims = ['Ecological\nhealth', 'Social\nwellbeing', 'Care work']
for i, label in enumerate(multi_dims):
    y = 9.5 - i * 2.5
    ax2.add_patch(mpatches.FancyBboxPatch((0.5, y - 0.5), 2.5, 1.0,
                     boxstyle="round,pad=0.05", facecolor='#cbd5e1', edgecolor='black'))
    ax2.text(1.75, y, label, ha='center', va='center', fontsize=7)

# Full‑rank C
for i in range(3):
    for j in range(3):
        ax2.add_patch(mpatches.FancyBboxPatch((4.0 + j * 1.6, 9.5 - i * 2.5 - 0.5), 1.4, 0.9,
                         boxstyle="round,pad=0.05", facecolor='#93c5fd', edgecolor='black'))
ax2.text(6.4, 11.5, 'C (full rank)', ha='center', fontsize=8, fontweight='bold')

# Multi‑dimensional output
for i, label in enumerate(['Ecol.', 'Soc.', 'Care']):
    y = 9.5 - i * 2.5
    ax2.add_patch(mpatches.FancyBboxPatch((9.8, y - 0.5), 1.4, 0.9,
                     boxstyle="round,pad=0.05", facecolor='#fca5a5', edgecolor='black'))
    ax2.text(10.5, y, label, ha='center', va='center', fontsize=7)
ax2.text(10.5, 11.5, 'y', ha='center', fontsize=8, fontweight='bold')

# Arrows
ax2.annotate('', xy=(4.0, 7.0), xytext=(3.0, 7.0), arrowprops=dict(arrowstyle='->', lw=1.5))
ax2.annotate('', xy=(9.8, 7.0), xytext=(8.8, 7.0), arrowprops=dict(arrowstyle='->', lw=1.5))

ax2.text(6.4, 1.8, 'Multiple state dimensions\npreserved in observation',
         ha='center', fontsize=8.5, style='italic', color='gray')

# ── Overall caption ───────────────────────────────────────────────────────────
fig.text(0.5, -0.02,
         'Low‑dimensional value architectures compress a high‑dimensional reality into a single observable metric,\n'
         'destroying the information needed to detect threats in the excluded dimensions.',
         ha='center', fontsize=9, style='italic')

plt.tight_layout()

import os
output_dir = 'outputs'
os.makedirs(output_dir, exist_ok=True)

for fmt in ['svg', 'pdf', 'png', 'eps', 'tif']:
    plt.savefig(os.path.join(output_dir, f'figure1_objective_as_observation.{fmt}'),
                dpi=300, bbox_inches='tight')
plt.show()
