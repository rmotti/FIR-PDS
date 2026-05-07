"""
Questão 2 — Filtro Passa-Faixa FIR
Banda: 150–250 Hz | Transição: 50 Hz | Ripple: 0,05 dB | Rejeição: 50 dB | fs = 1 kHz
Janela: Hamming (justificada pelas especificações)
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import firwin, freqz
import os

os.makedirs('graficos', exist_ok=True)

fs         = 1000
f_low      = 150
f_high     = 250
transition = 50
ripple_dB  = 0.05
atten_dB   = 50
nyq        = fs / 2

# Justificativa da janela:
# Hamming: atenuação ≈ 53 dB (> 50 dB) e ripple ≈ 0,019 dB (< 0,05 dB)
# → mínima janela que atende ambas as especificações.
#
# Estimativa de ordem (Hamming): N ≈ 8 / (Δf / fs) = 8 / (50/1000) = 160
delta_n = transition / fs
order   = int(np.ceil(8.0 / delta_n))
if order % 2 == 0:
    order += 1  # ordem ímpar → filtro Type I (fase linear garantida)

print(f'Ordem estimada: {order} (taps: {order + 1})')

h = firwin(order + 1, [f_low / nyq, f_high / nyq], window='hamming', pass_zero=False)
w, H = freqz(h, worN=8192, fs=fs)

mag_dB = 20 * np.log10(np.abs(H) + 1e-12)
phase  = np.unwrap(np.angle(H)) * 180 / np.pi

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 9))
fig.suptitle(
    f'Questão 2 — Filtro Passa-Faixa FIR · Janela Hamming · Ordem {order}\n'
    f'Banda: {f_low}–{f_high} Hz · Transição: {transition} Hz · fs = {fs} Hz',
    fontsize=12, fontweight='bold'
)

ax1.plot(w, mag_dB, 'steelblue', linewidth=1.5)
ax1.axvline(f_low,             color='red',    linestyle='--', alpha=0.75, label=f'fl = {f_low} Hz')
ax1.axvline(f_high,            color='green',  linestyle='--', alpha=0.75, label=f'fh = {f_high} Hz')
ax1.axvline(f_low - transition, color='red',   linestyle=':',  alpha=0.5,  label='Bordas de transição')
ax1.axvline(f_high + transition, color='green', linestyle=':',  alpha=0.5)
ax1.axhline(-atten_dB,  color='orange', linestyle=':', alpha=0.7, label=f'-{atten_dB} dB (rejeição)')
ax1.axhline(-ripple_dB, color='purple', linestyle=':', alpha=0.7, label=f'-{ripple_dB} dB (ripple)')
ax1.set_xlim([0, nyq])
ax1.set_ylim([-80, 5])
ax1.set_title('Resposta em Magnitude', fontsize=11)
ax1.set_xlabel('Frequência (Hz)')
ax1.set_ylabel('Magnitude (dB)')
ax1.legend(fontsize=8)
ax1.grid(True, alpha=0.3)

ax2.plot(w, phase, 'darkorange', linewidth=1.5)
ax2.axvline(f_low,  color='red',   linestyle='--', alpha=0.75, label=f'fl = {f_low} Hz')
ax2.axvline(f_high, color='green', linestyle='--', alpha=0.75, label=f'fh = {f_high} Hz')
ax2.set_xlim([0, nyq])
ax2.set_title('Resposta em Fase', fontsize=11)
ax2.set_xlabel('Frequência (Hz)')
ax2.set_ylabel('Fase (graus)')
ax2.legend(fontsize=8)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('graficos/questao2_passa_faixa.png', dpi=150, bbox_inches='tight')
plt.close()
print('Questão 2: graficos/questao2_passa_faixa.png salvo.')
