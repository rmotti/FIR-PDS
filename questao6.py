"""
Questão 6 — Filtro Passa-Baixas FIR (Fenômeno de Gibbs)
fc = 20 kHz | fs = 100 kHz | Ordem = 40 | Janela: Retangular
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import firwin, freqz
import os

os.makedirs('graficos', exist_ok=True)

fs    = 100_000
fc    = 20_000
order = 40
nyq   = fs / 2

h = firwin(order + 1, fc / nyq, window='boxcar', pass_zero=True)
w, H = freqz(h, worN=8192, fs=fs)

mag_lin = np.abs(H)
mag_dB  = 20 * np.log10(mag_lin + 1e-12)
phase   = np.unwrap(np.angle(H)) * 180 / np.pi

gibbs_peak = np.max(mag_lin)
gibbs_pct  = (gibbs_peak - 1.0) * 100
print(f'Gibbs overshoot: {gibbs_pct:.2f}%  (teorico ~8,9%)')

fig, axes = plt.subplots(3, 1, figsize=(11, 13))
fig.suptitle(
    f'Questão 6 — Filtro Passa-Baixas FIR · Janela Retangular · Ordem {order}\n'
    f'Fenômeno de Gibbs · fc = {fc//1000} kHz · fs = {fs//1000} kHz',
    fontsize=12, fontweight='bold'
)

# Magnitude linear — overshoot visível
axes[0].plot(w / 1000, mag_lin, 'steelblue', lw=1.5)
axes[0].axvline(fc / 1000, color='red', linestyle='--', alpha=0.75, label=f'fc = {fc//1000} kHz')
axes[0].axhline(1.0, color='gray', linestyle=':', alpha=0.6, label='Ideal = 1')
axes[0].set_xlim([0, nyq / 1000])
axes[0].set_title(
    f'Magnitude Linear — Gibbs: overshoot ≈ {gibbs_pct:.1f}%  (teórico ≈ 8,9%)',
    fontsize=10
)
axes[0].set_xlabel('Frequência (kHz)')
axes[0].set_ylabel('Magnitude')
axes[0].legend(fontsize=9)
axes[0].grid(True, alpha=0.3)

# Magnitude em dB
axes[1].plot(w / 1000, mag_dB, 'steelblue', lw=1.5)
axes[1].axvline(fc / 1000, color='red',    linestyle='--', alpha=0.75, label=f'fc = {fc//1000} kHz')
axes[1].axhline(-21,        color='orange', linestyle='--', alpha=0.6,  label='≈ −21 dB (1º lóbulo)')
axes[1].set_xlim([0, nyq / 1000])
axes[1].set_ylim([-80, 5])
axes[1].set_title('Magnitude (dB) — Lóbulos laterais com decaimento lento (−20 dB/déc.)', fontsize=10)
axes[1].set_xlabel('Frequência (kHz)')
axes[1].set_ylabel('Magnitude (dB)')
axes[1].legend(fontsize=9)
axes[1].grid(True, alpha=0.3)

# Fase
axes[2].plot(w / 1000, phase, 'darkorange', lw=1.5)
axes[2].axvline(fc / 1000, color='red', linestyle='--', alpha=0.75, label=f'fc = {fc//1000} kHz')
axes[2].set_xlim([0, nyq / 1000])
axes[2].set_title('Fase — Linear (FIR simétrico)', fontsize=10)
axes[2].set_xlabel('Frequência (kHz)')
axes[2].set_ylabel('Fase (graus)')
axes[2].legend(fontsize=9)
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('graficos/questao6_passa_baixas_gibbs.png', dpi=150, bbox_inches='tight')
plt.close()
print('Questão 6: graficos/questao6_passa_baixas_gibbs.png salvo.')
