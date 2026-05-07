"""
Questão 3 — Características dos filtros H(z)
a) H(z) = 1 / (1 + 2z⁻¹)
b) H(z) = 1 / (1 - 2z⁻¹)
c) H(z) = 1 - 2cos(θ)z⁻¹ + z⁻²
d) H(z) = (z⁻¹ - a) / (1 - az⁻¹),  |a| < 1
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import freqz, tf2zpk
import os

os.makedirs('graficos', exist_ok=True)

theta = np.pi / 4   # θ para o item c)
a_val = 0.5         # |a| < 1 para o item d)

filters = [
    (
        [1.0], [1.0, 2.0],
        r'a)  $H(z)=\dfrac{1}{1+2z^{-1}}$',
        'IIR instável · polo em z = −2'
    ),
    (
        [1.0], [1.0, -2.0],
        r'b)  $H(z)=\dfrac{1}{1-2z^{-1}}$',
        'IIR instável · polo em z = +2'
    ),
    (
        [1.0, -2*np.cos(theta), 1.0], [1.0],
        r'c)  $H(z)=1-2\cos\theta\,z^{-1}+z^{-2}$',
        f'FIR · zeros em $e^{{\\pm j\\pi/4}}$  (θ = π/4)'
    ),
    (
        [-a_val, 1.0], [1.0, -a_val],
        r'd)  $H(z)=\dfrac{z^{-1}-a}{1-az^{-1}}$',
        f'Passa-Tudo · a = {a_val} · |H(eʲω)| = 1  ∀ω'
    ),
]

fig = plt.figure(figsize=(18, 22))
fig.suptitle('Questão 3 — Características dos Filtros H(z)',
             fontsize=14, fontweight='bold')
gs = fig.add_gridspec(4, 3, hspace=0.55, wspace=0.38)

for row, (b, a, title_tex, subtitle) in enumerate(filters):
    zeros_arr, poles_arr, _ = tf2zpk(b, a)
    w, H = freqz(b, a, worN=4096)
    freq_n = w / np.pi
    mag_dB = 20 * np.log10(np.abs(H) + 1e-12)
    phase  = np.unwrap(np.angle(H)) * 180 / np.pi

    # ── Diagrama de pólos e zeros ──────────────────────────
    ax_pz = fig.add_subplot(gs[row, 0])
    th_c  = np.linspace(0, 2*np.pi, 300)
    ax_pz.plot(np.cos(th_c), np.sin(th_c), 'k--', lw=0.8, alpha=0.4)
    ax_pz.axhline(0, color='k', lw=0.5)
    ax_pz.axvline(0, color='k', lw=0.5)
    ax_pz.scatter(np.real(zeros_arr), np.imag(zeros_arr),
                  marker='o', s=90, color='royalblue', zorder=5, label='Zeros')
    ax_pz.scatter(np.real(poles_arr), np.imag(poles_arr),
                  marker='x', s=90, color='crimson', linewidths=2.5, zorder=5, label='Pólos')
    all_pts = np.concatenate([zeros_arr, poles_arr])
    lim = max(3.0, np.max(np.abs(all_pts)) * 1.35 + 0.4)
    ax_pz.set_xlim([-lim, lim])
    ax_pz.set_ylim([-lim, lim])
    ax_pz.set_aspect('equal')
    ax_pz.set_title(title_tex + '\n' + subtitle, fontsize=8.5)
    ax_pz.legend(fontsize=7)
    ax_pz.grid(True, alpha=0.25)

    # ── Magnitude ─────────────────────────────────────────
    ax_m = fig.add_subplot(gs[row, 1])
    ax_m.plot(freq_n, mag_dB, 'steelblue', lw=1.5)
    ax_m.set_title('Resposta em Magnitude', fontsize=9)
    ax_m.set_xlabel('Frequência norm. (×π rad/amostra)', fontsize=8)
    ax_m.set_ylabel('Magnitude (dB)', fontsize=8)
    ax_m.set_xlim([0, 1])
    ax_m.grid(True, alpha=0.3)

    # ── Fase ──────────────────────────────────────────────
    ax_p = fig.add_subplot(gs[row, 2])
    ax_p.plot(freq_n, phase, 'darkorange', lw=1.5)
    ax_p.set_title('Resposta em Fase', fontsize=9)
    ax_p.set_xlabel('Frequência norm. (×π rad/amostra)', fontsize=8)
    ax_p.set_ylabel('Fase (graus)', fontsize=8)
    ax_p.set_xlim([0, 1])
    ax_p.grid(True, alpha=0.3)

plt.savefig('graficos/questao3_funcoes_transferencia.png', dpi=150, bbox_inches='tight')
plt.close()
print('Questão 3: graficos/questao3_funcoes_transferencia.png salvo.')
