"""
Questão 4 — Filtro Passa-Altas FIR
fc = 150 Hz | fs = 1000 Hz | Ordem = 60 | Janela: Blackman
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import firwin, freqz
import os

os.makedirs('graficos', exist_ok=True)

fs    = 1000
fc    = 150
order = 60
nyq   = fs / 2

h = firwin(order + 1, fc / nyq, window='blackman', pass_zero=False)
w, H = freqz(h, worN=8192, fs=fs)

mag_dB = 20 * np.log10(np.abs(H) + 1e-12)
phase  = np.unwrap(np.angle(H)) * 180 / np.pi

sb_att = np.min(mag_dB[w < fc * 0.7])
print(f'Atenuação mínima na stopband: {sb_att:.1f} dB')

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 9))
fig.suptitle(
    f'Questão 4 — Filtro Passa-Altas FIR · Janela Blackman · Ordem {order}\n'
    f'fc = {fc} Hz · fs = {fs} Hz',
    fontsize=12, fontweight='bold'
)

ax1.plot(w, mag_dB, 'steelblue', lw=1.5)
ax1.axvline(fc, color='red',    linestyle='--', alpha=0.75, label=f'fc = {fc} Hz')
ax1.axhline(-3,  color='gray',   linestyle=':',  alpha=0.6,  label='-3 dB')
ax1.axhline(-74, color='orange', linestyle='--', alpha=0.6,  label='≈ −74 dB (Blackman)')
ax1.annotate(f'Atenuação SB ≈ {sb_att:.1f} dB',
             xy=(0.02, 0.08), xycoords='axes fraction', fontsize=9,
             bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.8))
ax1.set_xlim([0, nyq])
ax1.set_ylim([-100, 5])
ax1.set_title('Resposta em Magnitude', fontsize=11)
ax1.set_xlabel('Frequência (Hz)')
ax1.set_ylabel('Magnitude (dB)')
ax1.legend(fontsize=9)
ax1.grid(True, alpha=0.3)

ax2.plot(w, phase, 'darkorange', lw=1.5)
ax2.axvline(fc, color='red', linestyle='--', alpha=0.75, label=f'fc = {fc} Hz')
ax2.set_xlim([0, nyq])
ax2.set_title('Resposta em Fase (fase linear)', fontsize=11)
ax2.set_xlabel('Frequência (Hz)')
ax2.set_ylabel('Fase (graus)')
ax2.legend(fontsize=9)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('graficos/questao4_passa_altas_blackman.png', dpi=150, bbox_inches='tight')
plt.close()
print('Questão 4: graficos/questao4_passa_altas_blackman.png salvo.')
