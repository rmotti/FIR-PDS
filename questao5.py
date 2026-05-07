"""
Questão 5 — Filtro Rejeita-Faixa FIR
Rejeição: 45–55 Hz | fs = 300 Hz | Ordem = 120 | Janela: Kaiser (β = 8,0)
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import firwin, freqz
import os

os.makedirs('graficos', exist_ok=True)

fs             = 300
f_low, f_high  = 45, 55
order          = 120
beta           = 8.0
nyq            = fs / 2

h = firwin(order + 1, [f_low / nyq, f_high / nyq],
           window=('kaiser', beta), pass_zero=True)
w, H = freqz(h, worN=8192, fs=fs)

mag_dB = 20 * np.log10(np.abs(H) + 1e-12)
phase  = np.unwrap(np.angle(H)) * 180 / np.pi

mask_sb = (w >= f_low) & (w <= f_high)
sb_att  = np.min(mag_dB[mask_sb])
print(f'Atenuação na faixa rejeitada ({f_low}–{f_high} Hz): {sb_att:.1f} dB')

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 9))
fig.suptitle(
    f'Questão 5 — Filtro Rejeita-Faixa FIR · Janela Kaiser (β = {beta}) · Ordem {order}\n'
    f'Banda de rejeição: {f_low}–{f_high} Hz · fs = {fs} Hz',
    fontsize=12, fontweight='bold'
)

ax1.plot(w, mag_dB, 'steelblue', lw=1.5)
ax1.axvspan(f_low, f_high, alpha=0.12, color='red', label='Banda de rejeição')
ax1.axvline(f_low,  color='red',   linestyle='--', alpha=0.75, label=f'{f_low} Hz')
ax1.axvline(f_high, color='green', linestyle='--', alpha=0.75, label=f'{f_high} Hz')
ax1.annotate(f'Atenuação ≈ {sb_att:.1f} dB',
             xy=(0.5, 0.08), xycoords='axes fraction', ha='center', fontsize=9,
             bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.8))
ax1.set_xlim([0, nyq])
ax1.set_ylim([-100, 5])
ax1.set_title('Resposta em Magnitude', fontsize=11)
ax1.set_xlabel('Frequência (Hz)')
ax1.set_ylabel('Magnitude (dB)')
ax1.legend(fontsize=9)
ax1.grid(True, alpha=0.3)

ax2.plot(w, phase, 'darkorange', lw=1.5)
ax2.axvline(f_low,  color='red',   linestyle='--', alpha=0.75, label=f'{f_low} Hz')
ax2.axvline(f_high, color='green', linestyle='--', alpha=0.75, label=f'{f_high} Hz')
ax2.set_xlim([0, nyq])
ax2.set_title('Resposta em Fase', fontsize=11)
ax2.set_xlabel('Frequência (Hz)')
ax2.set_ylabel('Fase (graus)')
ax2.legend(fontsize=9)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('graficos/questao5_rejeita_faixa_kaiser.png', dpi=150, bbox_inches='tight')
plt.close()
print('Questão 5: graficos/questao5_rejeita_faixa_kaiser.png salvo.')
