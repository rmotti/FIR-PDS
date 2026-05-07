# Questão 1 — Filtro Passa-Altas com Janelas de Hann, Hamming e Blackman

**Disciplina:** GRD-MEE-0072 – Processamento Digital de Sinais  
**Instituição:** UNIVERSIDADE CIMATEC

---

## Enunciado

Plote as respostas em magnitude e fase de um filtro **passa-altas** de ordem 50, considerando uma frequência de amostragem de **5 kHz** e frequência de corte de **1 kHz**, para as janelas **Hann**, **Hamming** e **Blackman**.

---

## Especificações do Filtro

| Parâmetro | Valor |
|---|---|
| Tipo | Passa-altas (FIR) |
| Ordem (N) | 50 |
| Frequência de amostragem (fs) | 5.000 Hz |
| Frequência de corte (fc) | 1.000 Hz |
| Número de coeficientes (N+1) | 51 |
| Frequência de corte normalizada | fc / (fs/2) = 1000/2500 = 0,4 |

---

## Fundamentação Teórica

### Método das Janelas

O método das janelas é uma técnica clássica para o projeto de filtros FIR. Parte-se da resposta ao impulso ideal do filtro (que possui duração infinita) e multiplica-se por uma **função janela** de comprimento finito. A escolha da janela determina o compromisso entre:

- **Largura da banda de transição** — janelas com melhor atenuação possuem bandas de transição mais largas para a mesma ordem.
- **Ripple na banda de passagem e rejeição** — determinado pelos lóbulos laterais da janela.

A frequência de corte normalizada para o projeto foi:

```
fc_norm = fc / Nyquist = 1000 / 2500 = 0,4
```

Para um filtro passa-altas com o método de janela, os coeficientes são obtidos a partir da subtração do passa-baixas equivalente de um filtro passa-tudo (delta de Dirac).

### Comparativo das Janelas

| Janela | Lóbulo lateral máximo | Atenuação mínima na SB | Largura da banda de transição |
|---|---|---|---|
| **Hann** | −31 dB | ≈ **44 dB** | 8π/N |
| **Hamming** | −41 dB | ≈ **53 dB** | 8π/N |
| **Blackman** | −57 dB | ≈ **74 dB** | 12π/N |

---

## Projeto e Implementação

```python
fs = 5000   # Hz
fc = 1000   # Hz
order = 50
nyq = fs / 2
fc_norm = fc / nyq  # = 0,4

for window in ['hann', 'hamming', 'blackman']:
    h = firwin(order + 1, fc_norm, window=window, pass_zero=False)
    w, H = freqz(h, worN=8192, fs=fs)
```

O parâmetro `pass_zero=False` na função `firwin` configura o filtro como **passa-altas** (a banda de passagem não inclui a frequência zero).

---

## Resultado — Gráfico

![Questão 1 — Filtro Passa-Altas](../graficos/questao1_passa_altas.png)

---

## Análise dos Resultados

### Janela de Hann
- Ripple na stopband: ≈ **−44 dB**
- Banda de transição: moderada
- Largura de transição: `8π/(N·π) = 8/50 = 0,16` (normalizada a fs)
- Características: boa atenuação para aplicações gerais, transições suaves

### Janela de Hamming
- Ripple na stopband: ≈ **−53 dB**
- Apresenta **maior atenuação** que a Hann com a mesma largura de banda de transição
- Possui um lóbulo lateral relativamente baixo em relação à transição
- É a janela mais utilizada em aplicações práticas de uso geral

### Janela de Blackman
- Ripple na stopband: ≈ **−74 dB**
- **Maior atenuação** entre as três janelas analisadas
- Custo: banda de transição mais larga para a mesma ordem (`12π/N`)
- Indicada quando alta rejeição é prioritária e ordem maior pode ser utilizada

### Resposta em Fase
Todos os filtros FIR simétricos (tipo I ou II) projetados pelo método das janelas apresentam **fase linear**, o que é uma propriedade fundamental de filtros FIR:

```
φ(ω) = −(N/2) · ω   [fase linear]
```

Para ordem N = 50 (51 coeficientes), o atraso de grupo é constante e igual a **N/2 = 25 amostras** em toda a banda de frequência.

---

## Conclusão

A comparação entre as três janelas evidencia o compromisso fundamental no projeto de filtros FIR:

1. **Hann** → menor atenuação (44 dB), banda de transição moderada
2. **Hamming** → atenuação intermediária (53 dB), mesmo custo de transição que Hann
3. **Blackman** → maior atenuação (74 dB), banda de transição mais larga

Para uma aplicação que exige **alta rejeição**, a janela Blackman é preferível. Para aplicações gerais de custo-benefício, a **Hamming** é a escolha mais comum. A janela Hann é indicada quando se prioriza **suavidade** na resposta ao impulso.
