# Análise Completa de Rua (`teste rua.mlg`) & Proposta `v34-seq` — Citroën ZX 2.0 16V EW10A

**Data:** 15/12/2026 | **Log analisado:** [teste rua.mlg](../datalogs/v33d_v33e_lenta_e_rua/teste%20rua.mlg) (19,1 min | 14.926 amostras | Full Sequential `Poll level = High`)
**Arquivos gerados (separados — [CurrentTune.msq](../tune/ZX_EW10A_Speeduino.msq) 100% intacto):**
- Mapa proposto `v34-seq`: [Tune_proposto_v34_seq.msq](../historico_msq/v34_seq_tipin_2step_frio.msq)
- Tabela VE `v34-seq`: [sugestao_VE_v34_seq.csv](../tabelas_ve/sugestao_VE_v34_seq.csv)
- Auditoria célula a célula: [sugestao_VE_v34_seq_detalhado.csv](../tabelas_ve/sugestao_VE_v34_seq_detalhado.csv)

---

## 1. Saúde do Motor (19,1 min em Full Sequential até 7.303 RPM)

| Indicador | Medido no `teste rua.mlg` | Status |
| :--- | :---: | :---: |
| **Sincronismo (`Full Sync`)** | `Sync status = 2` (100% do tempo), **`0 Sync Loss` rodando** (`1 → 1`) | **PERFEITO** |
| **Rotação Máxima** | **`7.303 RPM`** (limpo, sem falhas) | **PERFEITO** |
| **Duty Cycle Máximo** | **`67,3%`** @ `6.925 RPM` *(teto de segurança `85%`)* | **MUITO SEGURO** |
| **Temperatura Água (`CLT`) / `Gwarm`** | `79–92 °C` / **`100%` cravado** | **PERFEITO** |
| **Temperatura Ar (`IAT`)** | **`59–68 °C`** *(ar quente do cofre sem filtro/captação fria)* | **ATENÇÃO** *(perde ~5–7% de ar)* |
| **Bateria (`Battery V`)** | Mediana **`13,70 V`** (`12,10–13,90 V`) | **SAUDÁVEL** |
| **Marcha Lenta na rua (`36–40 kPa × 800 RPM`)** | `n = 5.853` amostras em **`1,012 λ`** | **EXCELENTE** |
| **WOT (`90 kPa`)** | `3.000–5.000 RPM`: **`0,92–0,94 λ`** *(magro para potência)* \| `5.500–6.500 RPM`: **`0,86–0,88 λ`** | **AJUSTADO NA `v34`** |

---

## 2. Diagnóstico Cirúrgico dos 2 Sintomas Relatados

### A) Por que o 2-Step NÃO pipocou nenhuma vez (`Hard Launch = 0` em todas as tentativas!)
Nos **3 acionamentos** gravados no log (`t = 318 s`, `t = 566 s` e `t = 688 s`):
- O `Soft Limit` (`3.000–3.100 RPM`) com **`Adv = -10,0°` (`10° DPMS`)** matou tanto o torque do EW10A aspirado que o motor ficou **travado em `3.015–3.199 RPM`**, **sem nunca alcançar o `Hard Limit` (`3.200–3.500 RPM`)!**
- Como nunca encostou no Hard Limit, **`Hard Launch` ficou em `0` o tempo inteiro** — sem corte de faísca (`Spark Only`), não manda mistura crua pro coletor inox quente para estourar!

**Correção aplicada na `v34-seq`:**
- **`lnchSoftLim`: `3.000 → 3.400 RPM`** *(apenas 100 RPM abaixo do corte final — sobe cheio de força com 28° e arrebenta pra dentro do corte!)*
- **`lnchHardLim`: `3.200 → 3.500 RPM`**
- **`lnchRetard`: `-10° → -4°`** *(atraso suficiente para jogar fogo/calor no escapamento SEM travar o motor antes de 3.500 RPM)*
- **`lnchFuelAdd`: `25% → 15%`** *(enriquece para `~0,78–0,80 λ` ideal para explosão sem encharcar vela)*
- **`hardCutType`: `"Full" → "Rolling"`** com janela curtinha **`[-100, -60, -30, -10 RPM]`** e **`[45, 70, 90, 100%]`** *(corte bem rápido tipo metralhadora; se preferir tiro mais espaçado/seco, basta alternar para `"Full"` mantendo `3.400 / 3.500 / -4° / 15%`)*.

### B) Por que dá a "cabeçada quando abre o TBI"
Nos 6 eventos de abertura rápida do TBI (`Tip-in #1` a `#6`), a causa **NÃO é falta — é AFOGAMENTO severo (`0,686–0,709 λ`, fundo de escala rica da sonda!)**:
- Exemplo real (`t = 91,79 s`, `1.008 RPM`, pisando apenas `16%` de TPS): `AE = 142%` em modo `PW Adder` somou **`+5,5 ms` extras** sobre `3,95 ms`, fazendo o pulso saltar para **`9,75–11,68 ms`** (quase o triplo de combustível!) por `260 ms` — derrubando o giro de `1.065 → 735 RPM`!
- Em **Full Sequential**, a atomização na entrada da válvula é muito superior à Semi-Sequencial, exigindo bem menos `AE`.

**Correção aplicada na `v34-seq`:**
- **`aeTime`: `260 ms → 150 ms`**
- **`taeRates`: `[19, 57, 72, 70%] → [10, 22, 32, 38%]`** *(nos mesmos `taeBins = [70, 290, 570, 1010 %/s]`)*.

---

## 3. Resumo das 12 Constantes Alteradas no `Tune_proposto_v34_seq.msq`

*(Auditoria automática: `810/810` constantes válidas, **delta máximo de VE = `12,00%`**, `82` células alteradas de `91` válidas com `n ≥ 15`, **IAC 100% igual ao `v32`**, **`advTable1` e `idleAdvValues` 100% intactas**, **NENHUMA constante exige Power Cycle!**)*

1. **`veTable` (82 células medidas, todas `n ≥ 15` e `≤ ±12%`):**
   - **WOT `90 kPa`:** `3.000 (+4 → 64)`, `3.500 (+5 → 68)`, `4.000 (+6 → 78)`, `5.000 (+5 → 90)`, `5.500 (-1 → 93)`, `6.500 (+1 → 82)` → fecha o WOT inteiro em **`0,87 λ`**.
   - **Carga média (`60–80 kPa`) e Cruzeiro (`30–50 kPa`, `2.000–3.500 RPM`):** soma `+2` a `+5` pontos (tira o `1,08–1,17 λ` e crava `1,00 λ`).
   - **Lenta (`36–40 kPa × 800 RPM`, `n = 5.853`):** `+1` ponto (`36→37`, `38→39`), puxando `1,012 → 0,99 λ`.
2. **Aceleração Rápida (`aeTime`, `taeRates`):** `150 ms` e `[10, 22, 32, 38%]` (mata a cabeçada).
3. **2-Step (`lnchSoftLim`, `lnchHardLim`, `lnchRetard`, `lnchFuelAdd`, `hardCutType`, `rollingProtRPMDelta`, `rollingProtCutPercent`):** `3.400 / 3.500 RPM`, `-4°`, `+15%`, Rolling curto `[-100, -60, -30, -10]` / `[45, 70, 90, 100%]`.
4. **Partida a Frio no Etanol (`crankingEnrichValues`, `injBatRates`):**
   - `crankingEnrichValues`: `[150, 130, 120, 105]` → **`[210, 175, 130, 105%]`** (`0, 30, 60, 100 °C`).
   - `injBatRates`: `[118, 112, 106, 100, 100, 98]` → **`[180, 155, 110, 100, 100, 98%]`** *(corrige o dead time em `9–10 V` no arranque e `12,5 V` na ventoinha sem alterar a rodagem quente em `13,7–13,9 V`!)*.

---

## 4. Baseline do Dinamômetro Virtual (`Puxada #5`, 3ª marcha, `v33e`, `IAT = 63–67 °C`)

*(Estimativa relativa para comparação antes/depois — pneus `195/50 R15`, `BE4 3ª ~1,32 × diff ~4,29`, massa `~1.235 kg`)*:
- `3.500 RPM`: `~88 cv roda` (`0,942 λ`, `28°`)
- `4.500 RPM`: `~132 cv roda` (`0,930 λ`, `28°`)
- `5.500 RPM`: `~146 cv roda` (`0,872 λ`, `28°`)
- **`6.000 RPM` (pico):** **`~151 cv roda`** (~`173 cv` motor est., `0,884 λ`, `28°`)
- `6.500 RPM`: `~139 cv roda` (`0,907 λ`, `29°`)

> [!TIP]
> **Onde ainda tem potência grátis esperando por você:**
> 1. **Acertar `WOT 3.000–5.000 RPM` de `0,94 → 0,87 λ`** (já aplicado nesta `v34-seq`!).
> 2. **Instalar filtro esportivo + captação de ar frio fora do cofre:** seu `IAT` rodou em **`60–67 °C`** — baixar para `~32 °C` rende **+6 a +9 cv reais** de graça!
> 3. **Aprovar a proposta de ponto (`advTable1` + `idleAdvValues ±6°`)** da [02_proposta_v33.md](./07_etapa_v33_proposta_seq.md) após validar esta `v34-seq` (tira o excesso de ponto em `2.000–3.000 RPM` e libera `+2°` seguros em `4.500–7.500 RPM`).
