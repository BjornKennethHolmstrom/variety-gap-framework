# figure2_variety_gap_dynamics.py
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 100, 500)

dim_D = 5 + 0.08 * t + 0.0005 * t**2 + 0.5 * np.sin(0.2 * t)

dim_V = np.full_like(t, 5.0)
dim_V[t > 20] = 6.0
dim_V[t > 60] = 6.5
dim_V[t > 85] = 7.0

G = dim_D - dim_V
G_crit = 8.0

cross_idx = np.where(G > G_crit)[0]
cross_t = t[cross_idx[0]] if len(cross_idx) > 0 else t[-1]

fig, ax = plt.subplots(figsize=(10.5, 6.5))

ax.plot(t, dim_D, label=r'$\mathrm{dim}(D)$ — disturbance variety', color='#dc2626', lw=2.5)
ax.plot(t, dim_V, label=r'$\mathrm{dim}(V)$ — value architecture variety', color='#16a34a', lw=2.5)
ax.axhline(G_crit, color='gray', ls='--', lw=1.5, alpha=0.6,
           label=r'$G_{\mathrm{crit}}$ (SNR threshold)')

ax.fill_between(t, dim_V, dim_D, where=(G > 0), alpha=0.15, color='#f97316',
                label=r'Variety gap $G$')
ax.fill_between(t, dim_V, dim_D, where=(G > G_crit), alpha=0.25, color='red',
                label='Unobservable regime')

# ── Annotations for institutional steps ───────────────────────────────────────
ax.annotate('Initial institutional\ninnovation (t≈20)',
            xy=(20, 6.0), xytext=(8, 10.5),
            arrowprops=dict(arrowstyle='->', color='#16a34a', lw=1.2),
            fontsize=8, color='#16a34a', fontweight='bold')

ax.annotate('Institutional reform\n(minor value expansion, t≈60)',
            xy=(60, 6.5), xytext=(40, 11.5),
            arrowprops=dict(arrowstyle='->', color='#16a34a', lw=1.2),
            fontsize=8, color='#16a34a', fontweight='bold')

ax.annotate(r'$G > G_{\mathrm{crit}}$', xy=(cross_t, G_crit),
            xytext=(cross_t + 15, G_crit + 1.5),
            arrowprops=dict(arrowstyle='->', color='red', lw=1.5),
            fontsize=10, color='red', fontweight='bold')

ax.set_xlabel('Time (years)', fontsize=12)
ax.set_ylabel('Effective dimensionality', fontsize=12)
ax.set_title(
    'Variety gap dynamics (conceptual illustration)\n'
    'Institutional innovations are too infrequent and too small to keep pace with accelerating disturbance variety',
    fontsize=13, fontweight='bold')
ax.legend(loc='upper left', fontsize=9)
ax.grid(True, alpha=0.3)
ax.set_xlim(0, 100)
ax.set_ylim(0, max(dim_D) + 2)

plt.tight_layout()

import os
output_dir = 'outputs'
os.makedirs(output_dir, exist_ok=True)

for fmt in ['svg', 'pdf', 'png', 'eps', 'tif']:
    plt.savefig(os.path.join(output_dir, f'figure2_variety_gap_dynamics.{fmt}'),
                dpi=300, bbox_inches='tight')
plt.show()
