"""
Questão 1 — Filtro Passa-Altas
Ordem 50 | fs = 5 kHz | fc = 1 kHz | Janelas: Hann, Hamming, Blackman
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import firwin, freqz
import os

os.makedirs('graficos', exist_ok=True)

fs    = 5000
fc    = 1000
order = 50
nyq   = fs / 2

windows = ['hann', 'hamming', 'blackman']
colors  = ['steelblue', 'darkorange', 'forestgreen']

fig, axes = plt.subplots(2, 3, figsize=(16, 9))
fig.suptitle(
    'Questão 1 — Filtro Passa-Altas FIR\n'
    'Ordem 50 · fs = 5 kHz · fc = 1 kHz',
    fontsize=13, fontweight='bold'
)

for i, (win, color) in enumerate(zip(windows, colors)):
    h = firwin(order + 1, fc / nyq, window=win, pass_zero=False)
    w, H = freqz(h, worN=8192, fs=fs)

    mag_dB = 20 * np.log10(np.abs(H) + 1e-12)
    phase  = np.unwrap(np.angle(H)) * 180 / np.pi

    ax_m = axes[0, i]
    ax_m.plot(w, mag_dB, color=color, linewidth=1.5)
    ax_m.axvline(fc, color='red', linestyle='--', alpha=0.75, label=f'fc = {fc} Hz')
    ax_m.axhline(-3, color='gray', linestyle=':', alpha=0.6, label='-3 dB')
    sb_att = np.min(mag_dB[w > fc * 1.2])
    ax_m.annotate(f'Min SB ≈ {sb_att:.1f} dB',
                  xy=(0.98, 0.05), xycoords='axes fraction', ha='right', fontsize=8,
                  bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.8))
    ax_m.set_xlim([0, nyq])
    ax_m.set_ylim([-100, 5])
    ax_m.set_title(f'Janela {win.capitalize()} — Magnitude', fontsize=10)
    ax_m.set_xlabel('Frequência (Hz)')
    ax_m.set_ylabel('Magnitude (dB)')
    ax_m.legend(fontsize=8)
    ax_m.grid(True, alpha=0.3)

    ax_p = axes[1, i]
    ax_p.plot(w, phase, color=color, linewidth=1.5)
    ax_p.axvline(fc, color='red', linestyle='--', alpha=0.75, label=f'fc = {fc} Hz')
    ax_p.set_xlim([0, nyq])
    ax_p.set_title(f'Janela {win.capitalize()} — Fase', fontsize=10)
    ax_p.set_xlabel('Frequência (Hz)')
    ax_p.set_ylabel('Fase (graus)')
    ax_p.legend(fontsize=8)
    ax_p.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('graficos/questao1_passa_altas.png', dpi=150, bbox_inches='tight')
plt.close()
print('Questão 1: graficos/questao1_passa_altas.png salvo.')
