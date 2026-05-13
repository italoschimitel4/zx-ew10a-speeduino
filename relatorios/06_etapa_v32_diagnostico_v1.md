# Etapa 06 — `v32`: Consolidação Semi-Sequencial & Diagnóstico Completo Inicial (`v1`)

**Data:** 13/05/2026 (Diagnóstico e auditoria em 14/12/2026) | **Snapshots:** [`v32_base_calibracao_ia.msq`](../historico_msq/v32_base_calibracao_ia.msq) \| [`v32b_backup_pre_v33.msq`](../historico_msq/v32b_backup_pre_v33.msq) | **Tag:** `v32`

## Alterações Exatas (`v31` → `v32` — 5 constantes/tabelas)
- **`veTable`:** `164` células refinadas (média `-0,55`, variação `-15` a `+18`).
- **`iacOLStepVal` / `iacCrankSteps`:** pequeno acréscimo de passos em baixa temperatura (`[90, 87, 81, 75, 72, 66, 60, 60, 60, 66]`) — configuração de IAC validada como referência definitiva do carro.
- **`wueBins` / `wueRates`:** ajustados até `102 °C` (deixando `WUE = 103%` em `80 °C` — posteriormente zerado para `100%` na `v33`).
- **Backup pré-v33 (`v32b`):** teste pontual de 2-Step em `4.000 / 4.100 RPM`, `-12°`, `+25%` antes de iniciar a migração para `v33`.

---

# Diagnóstico de Calibração Speeduino — Citroën ZX 2.0 16V (EW10A Etanol)

**Arquivos analisados (somente leitura — `CurrentTune.msq` 100% intacto):**
- Mapa atual: [CurrentTune.msq](../tune/ZX_EW10A_Speeduino.msq) (`13/05/2026 07:50`, Firmware `Speeduino 2024.02`)
- Backup ativo nos logs: [2026-04-27_11.53.33-zx-v31.msq](../historico_msq/v31_refino_ve_rua.msq) (`09/05/2026 09:08`) e [2026-04-27_11.53.33-zx-v32.msq](../historico_msq/v32_base_calibracao_ia.msq) (`13/05/2026 07:11`)
- Calibração O2 enviada à ECU: `std_ms2geno2.log` (`0.0V = 5.85 AFR` até `5.0V = 11.70 AFR`)
- Logs analisados: **18 logs binários `.mlg`** em `../datalogs/`, com foco nos **6 logs quentes de 09/05/2026** (`28.333` amostras com motor ligado até **6.993 RPM**), sendo o mais recente [2026-05-09_12.55.21.mlg](../datalogs/v31_v32_semiseq/2026-05-09_12.55.21.mlg) (`11.409` amostras, 14,3 min).
- Script criado e executado (lê nativamente `.mlg` e `.csv`): [analisar_log.py](./07_etapa_v33_proposta_seq.md)
- Tabela VE proposta (separada para revisão): [sugestao_VE_v1.csv](./07_etapa_v33_proposta_seq.md) | Detalhamento célula a célula: [sugestao_VE_v1_detalhado.csv](./07_etapa_v33_proposta_seq.md)

> [!NOTE]
> Não foi encontrado nenhum script `analisar_log.py` nem arquivos `.csv` nas pastas `.` ou `.\CitroenZxEW10`. Todos os datalogs salvos estão no formato binário `.mlg` (MLVLG v2) do TunerStudio. Criei um [analisar_log.py](./07_etapa_v33_proposta_seq.md) novo que decodifica `.mlg` (com validação de CRC = 0 erros em todos os 18 arquivos) e também suporta `.csv`/`.msl`.

---

## 0. Dois Achados Críticos Antes de Qualquer Alteração

> [!CAUTION]
> **1. Os logs mais recentes (09/05) foram gravados no mapa `v31` — e o `CurrentTune.msq` (`v32`, 13/05) criou um buraco POBRE em WOT de média rotação!**
> Comparando o canal `VE1` gravado nos logs de 09/05 contra os `.msq`, todos os 6 logs quentes rodaram na tabela VE da **`zx-v31.msq`** (erro médio `0.49` VE), enquanto o **`CurrentTune.msq`** alterou **164 células** quatro dias depois (erro médio `2.70–6.63` VE).
> Porque a `afrTable` da ECU está com alvo **8,2–8,4 AFR** em 2.200–3.500 RPM / 90–100 kPa, o `CurrentTune.msq` (`v32`) **cortou `-6` pontos de VE (-11,3%) em `90 kPa × 2.400–3.000 RPM`** (de `56/53/53` para `50/47/47`), onde o carro já estava perfeito em `7,6–7,8 AFR`! Isso projeta **8,5 a 8,8 AFR em WOT** nessa faixa com **28–29° de ponto** — **não faça puxadas em baixa/média carga plena no `CurrentTune.msq` antes de restaurar essa faixa!**

> [!WARNING]
> **2. Inconsistência na escala da sonda (`stoich = 8.6` no MSQ vs `9.0` AFR esperado):**
> No `CurrentTune.msq`, `stoich` está em **`8.6`** (por isso o canal `Lambda` dos logs é calculado como `AFR / 8.6`). Ao mesmo tempo, a curva analógica da sonda (`std_ms2geno2.log`) está configurada em **`0.0V = 5.85 AFR` / `5.0V = 11.70 AFR`**, que bate numericamente com **duas** possibilidades distintas (diferença de **4,65% na mistura real**):
> - **Caso A (Controlador 0–5V = 0,65–1,30 λ, ex: FuelTech Nano / ODG / Pandoo configurado 0,65–1,30):** `0,65 × 9,0 = 5,85` e `1,30 × 9,0 = 11,70`. Seu mostrador de **AFR está correto na escala 9,0**, mas o `stoich = 8.6` faz o mostrador de **Lambda** ler `+4,65%` mais alto que o real. Solução: alterar `stoich` para `9.0` em *Engine Constants*.
> - **Caso B (Controlador 0–5V = 0,68–1,36 λ, ex: AEM 30-4110 escala 10–20 gas):** `10/14,7 × 8,6 = 5,85` e `20/14,7 × 8,6 = 11,70`. Nesse caso sua leitura de AFR no TS está na **escala 8,6** (estequiométrico real = `8,6 AFR` e WOT ideal = `7,3–7,6 AFR`, e não `7,6–7,9`).
>
> **Confirme qual marca/modelo de condicionador Wideband você usa e qual a faixa 0–5V de Lambda configurada nele antes de dar Burn na VE!**

---

## 1. Checklist de Saúde do Motor (Saúde Primeiro)

| Parâmetro | Resultado nos Logs (09/05 — 6 logs quentes + 12 anteriores) | Status | Diagnóstico Técnico |
| :--- | :--- | :---: | :--- |
| **Sync Loss** | **0 perdas com motor ligado (`RPM > 500`)** em todos os 18 logs | **OK** | Roda fônica 60-2 + sensor super limpos. Os eventos em `partida.mlg` e `09.33.23.mlg` (t=551–558s) ocorreram apenas em partida/parada (0–425 RPM). |
| **Battery V** | Mediana **13,8–13,9 V** (mín. `13,4–13,6 V` nas puxadas; `12,6 V` em lenta) | **OK** | Alternador saudável. As quedas para 12,6–13,1 V em `12.55.21` aconteceram apenas durante quedas de lenta para 500–640 RPM (e `10,8 V` em `09.33.23` foi repartida no motor de arranque). |
| **CLT (Água)** | **81–91 °C** em regime quente (mediana `87 °C`) | **OK** | Controle térmico excelente. Ventoinha configurada em `90 °C` com histerese `6 °C` (desliga a `84 °C`). |
| **IAT (Ar Adm.)** | Subiu de `22 °C` (frio) até **`63 °C` mediana / `68 °C` pico** (`12.55.21`) | **ALERTA** | **Heat-soak elevado!** A 68 °C vs 25 °C ambiente, perde-se ~10–12% de densidade de ar (potência perdida no cofre quente). Comparando `09.27.09` (IAT 35–41 °C) vs `12.55.21` (IAT 59–65 °C) célula a célula, o WOT ficou praticamente neutro (`-1,4%` a `+1,4%`) e o cruzeiro empobreceu levemente (`+1,9%` mediana) — sinal de que o sensor sofre *heat-soak* em baixa vazão de ar e a curva `airDenRates` (`97% @ 60°C`) está razoável para evitar empobrecimento excessivo, mas um *cold air intake* traria ganho real de força! |
| **Duty Cycle** | Máximo **68,3%** (`6.925 RPM`, `MAP=90`, `PW=5,91 ms`, `AFR=7,1`) | **OK (<85%)** | Excelente folga! Em semi-sequencial (1 pulso/360°), em `7.500 RPM` o período é `8,00 ms`. Ao corrigir WOT de `7,1` para `7,75 AFR`, o PW cai para `~5,45 ms` (**DC ~68% a 7.500 RPM**). |
| **WOT AFR > 8.2** | Apenas **22 / 3.467 amostras estacionárias (0,63%)** nos logs `v31` | **ATENÇÃO** | Os picos de 9,0–11,5 AFR em WOT foram atraso de transporte da sonda (~200–250 ms) logo após sair de `DFCO`. As 22 amostras estacionárias (>8,2) foram em `2.400–2.700 RPM / 85 kPa` (8,3–9,0 AFR) e `3.500 RPM / 85–88 kPa` (8,2–8,3 AFR). **Risco crítico está no `CurrentTune.msq` (`v32`)** pelo corte de VE em 2.400–3.000 RPM citado acima! |
| **Loops/s (ECU)** | **1.453–1.777 loops/s** (mediana ~1.750) | **OK** | Processamento da Speeduino folgado, sem travamentos. |

### Achados Extras de Calibração que Afetam Diretamente Potência e Dirigibilidade

1. **Corte de Giro por Temperatura (`hardRevMode = "Coolant based"`) está cortando ANTES de 7.500 RPM!**
   - No `CurrentTune.msq`, `coolantProtTemp = [-10, 0, 60, 100, 110, 112] °C` mapeia `coolantProtRPM = [3500, 4000, 6500, 7500, 5500, 500] RPM`.
   - **Prova no log:** em `teste v31.mlg` (`t=153,42s`), com `CLT = 75 °C`, o carro bateu no **`Hard Limiter = 1` a `6.856 RPM`** (interpolação linear `6500 + 15/40 × 1000 = 6.875 RPM`)!
   - Mesmo em temperatura normal de trabalho (**85 °C**), o corte rígido entra em **`7.125 RPM`** — **antes mesmo do `SoftRevLim = 7.400 RPM`**! Além disso, `112 °C -> 500 RPM` apaga o motor subitamente em caso de aquecimento.
   - **Sugestão:** ajustar a curva para atingir **`7.500 RPM` já em `75–80 °C`** e manter `7.500 RPM` até `100 °C`, caindo para `4.500 RPM` em `108 °C` e `3.000 RPM` em `112 °C` (modo emergência dirigível), com `SoftRevLim = 7.350 RPM`.

2. **Enriquecimento de Aquecimento (`WUE`) NUNCA desliga com motor quente!**
   - `wueBins` coloca **`80 °C = 103%`** e só chega em **`100%` a `100 °C`** (voltando para `103%` em `102 °C`).
   - Como a temperatura normal de rodagem é **83–90 °C**, o log confirma **`Gwarm = 102–103%` o tempo inteiro**! Isso mascara +2% a +3% de combustível fora da tabela VE.
   - **Sugestão:** zerar WUE em `100%` aos **`75–80 °C`** (ex: `60°C: 105%, 80°C: 100%, 100°C: 100%, 104°C: 104%`). *Atenção:* faça isso separadamente ou sabendo que vai enxugar ~2% o mapa inteiro de forma uniforme.

3. **Altitude (`Baro = 92 kPa`) + Restrição da TBI menor em alta:**
   - A pressão barométrica local nos logs é **`92 kPa`** (~800 m de altitude) e `multiplyMAP = "Baro"`. Por isso, em plena carga o motor trabalha na **linha de `90 kPa`** (nunca atinge a linha de `100 kPa`!).
   - Nas puxadas em `12.41.56.mlg` (5.300–6.993 RPM, `TPS = 94–99%`), o MAP cai de `92 kPa` para **`87–88 kPa`** (queda de `4–5 kPa`), refletindo a perda de carga da borboleta menor da Xsara Picasso / filtro em alta vazão.

4. **Marcha Lenta instável (`604–1.145 RPM`, mediana `884` vs alvo `800 RPM`):**
   - O `Advance _Current` em lenta oscila violentamente entre **`4°` e `33°`** porque `idleAdvValues` está muito agressivo (`-12°` a `+12°` somado à base de `15–22°`), brigando com o motor de passo (`IAC = 65–71` passos, onde `iacCLminValue = 63` é maior que `iacOLStepVal = 60`, impedindo a malha fechada de baixar a rotação até 800 RPM!).
   - **Sugestão:** reduzir `iacCLminValue` para ~`45–50` passos, suavizar `idleAdvValues` para `[-6, -3, -1, +1, +3, +6]` e enxugar a VE da lenta (hoje em `7,9–8,2 AFR`, rica).

5. **Itens desligados/descalibrados para revisar depois:**
   - **EGO Closed-Loop (`egoAlgorithm = "No correction"`):** limites ainda em escala de gasolina (`ego_min_afr = 10.0`, `ego_max_afr = 17.0`). Antes de ativar EGO um dia, corrigir para `7.0–10.5 AFR` e corrigir a `afrTable`.
   - **Knock (`knock_mode = "Analog"`, `knock_pin = 3`, `knock_threshold = 7.5V`, `knock_maxRPM = 1000`):** configuração inoperante/lixo (ADC da Mega vai até 5V); se não houver módulo condicionador de detonação ligado no pino 3, mudar para `"Off"`.

---

## 2. Análise da Tabela VE (Onde Sobra / Onde Falta)

### A Causa-Raiz dos Desvios: a `afrTable` Atual Está Incoerente
No `CurrentTune.msq`, a tabela alvo `afrTable` está com valores trocados para Etanol 9.0:
- **Cruzeiro / Lenta (0–50 kPa):** `8.0–8.4 AFR` (**muito rico** — deveria ser `~8.9–9.0 AFR`).
- **Média RPM WOT (2.200–3.500 RPM, 90–100 kPa):** **`8.2–8.4 AFR`** (**muito pobre para WOT** — deveria ser `~7.7–7.8 AFR`).
- **Alta RPM WOT (5.000–8.000 RPM, 90–100 kPa):** `7.3–7.5 AFR` (**rico demais** — perde potência; alvo ideal `~7.7–7.8 AFR`).

### Diagnóstico por Região (Comparando Logs `v31` vs `CurrentTune v32`)

| Região (MAP × RPM) | AFR Medido (`v31`) | O que o `v32` (`CurrentTune`) fez | Diagnóstico Real Hoje (`CurrentTune`) | Ação em `sugestao_VE_v1.csv` |
| :--- | :---: | :--- | :--- | :--- |
| **WOT Alta (90 kPa, 5.000–6.500 RPM)** | **`7,1–7,3`** (muito gordo!) | Tirou só `-2` a `-4` em 90 kPa (tirou `-9` a `-11` em 100 kPa que o motor não usa) | Ainda **~3–4% gordo** (~7,45–7,55 AFR) + 2% de WUE ativo -> **folga direta de potência!** | Reduzir **`-2` a `-3`** em 90 kPa (`80->77`, `82->80`, `75->72`) visando **7,75 AFR**. |
| **WOT Média (80–90 kPa, 2.000–3.500 RPM)** | **`7,6–7,9`** (ótimo!) | **Tirou `-3` a `-7` pontos!** (`90 kPa × 2700–3000`: `53 -> 47`) | **PERIGOSAMENTE POBRE** (projeção **8,5–8,8 AFR** em WOT!) | **Restaurar `+2` a `+6` pontos** (no teto de `+12%` em 2.700–3.000 RPM: `47 -> 53`). |
| **WOT Baixa (80–90 kPa, 1.300–1.800 RPM)** | **`6,1–7,1`** (afogando) | Tirou `-14/-15` em 1.300 (ótimo!), mas manteve `1.800 RPM` alto | `1.300 RPM` ficou ok; `1.800 RPM` ainda está **~10% gordo** | Reduzir `-5` em `80–90 kPa × 1.800 RPM`. |
| **Lenta e Baixo Cruzeiro (26–50 kPa, 800–2.200 RPM)** | **`7,7–8,3`** (rico) | Manteve quase igual | **Sobrando 8–12% de combustível** (cheiro forte, consumo alto) | Reduzir **`-2` a `-4` pontos** rumo a `~9,0 AFR` (lenta 36 kPa × 800 RPM: `29 -> 26`). |
| **Cruzeiro Rodoviário (20–40 kPa, 2.700–3.500 RPM)** | **`8,8–9,1`** (perfeito!) | **Adicionou `+4` a `+11` pontos (+15% a +35%!)** | **Muito gordo em estrada** (~7,4–7,9 AFR desperdiçando etanol) | Cortar de volta **`-4` a `-5` pontos** (limitado a `-12%` nesta 1ª iteração; vai precisar de 2ª passada). |

### Resumo da Sugestão Automática ([sugestao_VE_v1.csv](./07_etapa_v33_proposta_seq.md))
- **Critérios de segurança aplicados:** somente células com **`n >= 15`** amostras válidas estacionárias (filtrando `CLT < 75 °C`, `DFCO + 0,6s`, `AE / |TPS DOT| > 30 + 0,3s`, sonda saturada e corte de giro); alteração estritamente limitada a **`±12%`** em relação ao `CurrentTune.msq` (132 células válidas, 119 alteradas, 30 limitadas ao teto de ±12%).
- **Linha `100 kPa`:** mantida inalterada por ter `0` amostras em Baro `92 kPa` (regra `n >= 15`). Se for descer a serra/nível do mar, replique manualmente o perfil da linha `90 kPa` (+3 a +4 pontos) na linha `100 kPa`!

```text
DELTA VE PROPOSTA vs CurrentTune.msq (MAP alto -> baixo; '.' = sem alteração)
MAP\RPM  600  800 1000 1300 1800 2000 2200 2400 2700 3000 3500 4000 5000 5500 6500 7500
100 kPa    .    .    .    .    .    .    .    .    .    .    .    .    .    .    .    .
 90 kPa    .    .    .    .   -5   +2   +4   +5   +6   +6   +2   -1   -3   -2   -3    .
 80 kPa    .    .    .   -1   -5   +1   +2   +4   +2   +4   +1   -2    .    .    .    .
 70 kPa    .    .   -1   +2   -2    .   -1   +3   -2    .   -1   -4    .    .    .    .
 66 kPa    .   -5   -2    .   -6   -1   +2   +2   -1    .   -1   -4    .    .    .    .
 60 kPa    .    .   -3   -2   -5   -4    .    .   -2   -1   -2   -7    .    .    .    .
 56 kPa    .    .   +5   +3   -4   -3   -1   +4   -3   +1    .   -7    .    .    .    .
 50 kPa    .    .   +5   +2   -4   -4   -3   -3   -3   -2   -4    .    .    .    .    .
 46 kPa    .   -4   -3   -2   -4   -4   -3    .   -3   -3   -5    .    .    .    .    .
 40 kPa   -3   -4   -4   -2   -3   -4   -4   -1   -1   -2   -5    .    .    .    .    .
 36 kPa   -4   -3   -3   -3   -2   -3   -4    .   -4   -4   -5    .    .    .    .    .
 30 kPa   -3   -3    .   -3   -2   -3   -3    .   -4   -4   -5    .    .    .    .    .
 26 kPa    .   -3   -2   -3   -2   -1   -2   +1    .    .    .    .    .    .    .    .
 20 kPa    .    .    .   -2   -3   +1   -1   -2   -4    .   -5    .    .    .    .    .
 10 kPa    .    .    .   -3   -2    .    .    .    .    .    .   -4    .    .    .    .
  0 kPa    .    .    .    .    .    .    .    .    .    .    .    .    .    .    .    .
```

---

## 3. Análise do Ponto de Ignição (`advTable1` — Somente Leitura)

Nenhuma alteração automática foi feita no ponto. A tabela atual (`advTable1`, com `TrigAng = -132°`, `Wasted Spark`, `Dwell = 3,0 ms`) apresenta **duas características opostas**:

```text
advTable1 ATUAL (graus APMS) — MAP alto -> baixo
MAP\RPM  600  800 1000 1400 1800 2000 2200 2400 2700 3000 3500 4000 5000 5500 6000 7500
100 kPa   18   12   11   19   26   27   27   27   28   28   28   27   27   28   27   30
 90 kPa   19   13   12   20   27   27   27   27   28   29   29   28   28   29   28   31
 80 kPa   20   14   13   20   27   26   25   24   24   29   30   29   29   30   29   32
 70 kPa   21   15   14   21   27   25   23   23   23   29   31   30   30   31   30   33
 60 kPa   21   17   16   22   28   25   24   23   24   30   31   31   31   32   31   33
 50 kPa   22   19   18   23   28   26   25   24   25   30   32   31   31   32   31   34
 40 kPa   22   18   17   23   29   27   27   26   26   31   32   31   31   32   31   34
 30 kPa   22   16   15   22   29   27   31   31   27   31   32   31   31   32   31   34
```

### Diagnóstico Técnico do Ponto Atual
1. **Inversão perigosa em 1.800–2.700 RPM (NÃO está conservador aqui!):**
   - Entre **2.000 e 2.700 RPM**, a carga parcial (`60–70 kPa`) está em **`23–25°`**, enquanto em **plena carga (`90–100 kPa`) o avanço SOBE para `27–28°`**!
   - Fisicamente deve ser sempre o contrário: carga alta enche mais o cilindro, queima mais rápido e exige **menos** avanço que carga parcial. Em um EW10A original (~10,8–11,0:1 de taxa), **`26–28°` em WOT a 1.800–2.700 RPM** é agressivo até no etanol (principalmente com IAT de 60–68 °C e se o `v32` empobreceu essa zona!).
2. **WOT de Média/Alta Rotação (4.000–7.500 RPM, 90–100 kPa) — Folga Segura de Potência:**
   - Hoje está plano em **`28–29°`** (linha 90 kPa) / **`27–28°`** (100 kPa) de 4.000 a 6.000 RPM, subindo para `30–31°` em 7.500 RPM.
   - Com **etanol hidratado** e VVT desligado, um 2.0 16V aspirado de câmara rápida como o EW10A normalmente aceita com segurança e entrega mais potência com **`29–31°` entre 5.000 e 6.500 RPM** e **`31–32°` em 7.500 RPM** (ganho gradual de `+1°` a `+2°` por vez, conferindo aceleração `rpm/s` nos logs).
3. **Cruzeiro Leve (30–56 kPa, 2.000–3.500 RPM) — Folga de Eficiência:**
   - O "buraco" de `23–26°` em 50–70 kPa (2.200–2.700 RPM) tira torque de retomada suave e eficiência. Em etanol e carga leve (`30–50 kPa`), `32–36°` traz respostas mais leves e menor consumo.
4. **Compensação de IAT (`iatRetRates`):**
   - Hoje só atrasa `1°` em `80 °C` e `2°` em `100 °C`. Como seu IAT atinge `68 °C` no trânsito, recomendo começar a tirar **`-1°` em `65 °C`** e **`-2°` em `80 °C`**.

### Sugestão Pontual de Evolução do Ponto (Para Sua Aprovação — Apenas Após Acertar VE e Conferir Ponto Base na Pistola!)
- **Pré-requisito obrigatório:** confirmar com pistola estroboscópica (com `FixAng` travado em `10°` ou `15°`) que `TrigAng = -132°` coincide exatamente com o PMS real do motor!
- **Linha `90–100 kPa` (WOT) proposta de referência:**
  - `1.800 RPM`: baixar de `26–27°` -> **`21–22°`**
  - `2.000–2.400 RPM`: baixar de `27°` -> **`23–24°`**
  - `2.700 RPM`: baixar de `28°` -> **`25°`**
  - `3.000 RPM`: ajustar de `28–29°` -> **`26–27°`**
  - `3.500–4.000 RPM`: manter **`28°`**
  - `5.000–6.000 RPM`: evoluir em testes de `+1°` por vez de `28°` -> **`30°`** (máx. `31°` se `rpm/s` continuar subindo sem sinal de detonação)
  - `7.500 RPM`: **`31–32°`**
- **Linhas `50–70 kPa` (2.000–2.700 RPM):** suavizar o vale de `23–25°` para **`28–31°`** (sempre maior que 90–100 kPa na mesma rotação!).

---

## 4. Acerto do 2-Step (Launch Control em 3.500 RPM — Corte Rápido + Estouros)

No `CurrentTune.msq`, o Launch Control foi recentemente subido para **4.000/4.100 RPM** e tem 4 travas que explicam um corte lento ou sem tiros secos:
1. **`hardCutType = "Full"`:** corta 100% da ignição de todos os cilindros juntos -> o RPM cai muito (200–400 RPM) antes de voltar a acender, gerando som lento/arrastado em vez de "metralhadora" rápida.
2. **Janela de Soft Limit minúscula (`100 RPM`: 4.000 -> 4.100):** em ponto morto o EW10A cruza 100 RPM em ~30 ms — não dá tempo de atrasar o ponto e aquecer/encher o escapamento antes do corte rígido.
3. **`lnchFuelAdd = 25%` excessivo no etanol:** somado à VE já rica, afoga a mistura (~6,0 AFR), o que **apaga/abafa** a pós-combustão no escape em vez de estourar seco.
4. **`flatSArm = 3.200 RPM`:** se o botão/embreagem for acionado acima desse RPM, a Speeduino interpreta como Flat Shift (desligado) e não arma o Launch.

| Parâmetro (TunerStudio) | Valor Atual (`CurrentTune.msq`) | Valor Recomendado (2-Step 3.500 RPM) | Por quê? |
| :--- | :---: | :---: | :--- |
| **Engine Protection → Protection Cut (`engineProtectType`)** | `"Spark Only"` | **Manter `"Spark Only"`** | Corta apenas ignição mantendo injeção — indispensável para gerar estouros. |
| **Engine Protection → Cut method (`hardCutType`)** | `"Full"` | **`"Rolling"`** | Corte alternado por evento de ignição -> giro trava seco em 3.500 RPM com cadência muito mais rápida ("rat-tat-tat") e explosões contínuas no coletor! |
| **Rolling Cut Curve (`rollingProtRPMDelta` / `Cut%`)** | `-250:25%`, `-200:40%`, `-100:75%`, `-50:90%` | **`-150:35%`, `-100:60%`, `-50:85%`, `-20:95%`** | Janela mais curta e agressiva: não "amarra" o motor cedo demais e dispara corte rápido colado nos 3.500 RPM (vale também para o corte final em 7.500 RPM!). |
| **Launch → Soft rev limit (`lnchSoftLim`)** | `4000 RPM` | **`3100–3200 RPM`** | Janela de 300–400 RPM dá tempo de atrasar o ponto e jogar gás quente/chama no escapamento antes do corte rígido. |
| **Launch → Hard rev limit (`lnchHardLim`)** | `4100 RPM` | **`3500 RPM`** | Rotação-alvo solicitada. |
| **Launch → Soft limit absolute timing (`lnchRetard`)** | `-12°` (APMS absoluto) | **Começar em `-8°` a `-10°`** (até `-12°` se quiser mais forte) | Na Speeduino 2024.02 este valor é **ponto absoluto** (negativo = depois do PMS). `-8°` a `-10°` com Rolling Cut já produz tiros altos no inox 2,5" direto com menor estresse térmico nas válvulas. |
| **Launch → Fuel adder during launch (`lnchFuelAdd`)** | `25%` | **`10%` a `15%`** | Evita encharcar velas com etanol (~6,8–7,2 AFR detona muito mais forte no escape quente do que ~6,0 AFR afogado). |
| **Launch → TPS threshold (`lnchCtrlTPS`)** | `15%` | **Manter `15–25%`** | Evita acionamento acidental ao manobrar. |
| **Clutch Input → Launch / Flat Shift switch RPM (`flatSArm`)** | `3200 RPM` | **`2500 RPM`** | Mantenha claro que o botão/embreagem deve ser pressionado **abaixo** desse RPM (ex: em marcha lenta) antes de acelerar. |

> [!IMPORTANT]
> **Cuidado mecânico no 2-Step:** mesmo sem catalisador, nunca segure o 2-Step com ponto negativo (`-8°` a `-12°`) por mais de **2 a 3 segundos contínuos** — a temperatura dos gases de escape (EGT) sobe muito rápido nas válvulas de escape originais do EW10A e o excesso de etanol pode lavar o filme de óleo dos cilindros se abusado.

---

## 5. Sequência Segura Recomendada (Antes de Dar Burn)

1. **Verificação obrigatória antes de mexer na VE:**
   - Confirme o modelo da sua wideband e a faixa Lambda `0–5V` (para decidirmos se `stoich` deve ir para `9.0` ou se a tabela alvo deve ficar referenciada em `8.6`).
   - Confirme se o ponto base (`TrigAng = -132°`) já foi conferido com pistola estroboscópica.
2. **Correções de base no TunerStudio (revisar visualmente antes do Burn):**
   - Corrigir a **`afrTable`** (9,0 em lenta/cruzeiro, transição suave 8,7 -> 8,1 em 60–80 kPa, e 7,7–7,8 em 90–100 kPa).
   - Corrigir **`coolantProtRPM`** para liberar `7.500 RPM` entre `75 °C` e `100 °C` (com `SoftRevLim = 7.350 RPM`).
   - Aplicar a [sugestao_VE_v1.csv](./07_etapa_v33_proposta_seq.md) (prioridade absoluta: eliminar o buraco pobre em 2.400–3.000 RPM WOT e tirar o excesso em 5.000–6.500 RPM e cruzeiro!).
   - Configurar o **2-Step em 3.500 RPM** com `hardCutType = "Rolling"` conforme a tabela acima.
   - *(Opcional nesta ou na próxima rodada)* Zerar `wueRates` para `100%` aos `80 °C` e ajustar `iacCLminValue` / `idleAdvValues` para estabilizar a lenta.
3. **Novo log de validação:** grave um log `.mlg` quente incluindo lenta, cruzeiro constante (2.500–3.500 RPM), 2 puxadas limpas de 2.000–7.000 RPM e um teste curto (1–2s) do 2-Step. Rodaremos o [analisar_log.py](./07_etapa_v33_proposta_seq.md) na Iteração 2 e, com a VE cravada, partimos para o refino seguro do ponto de ignição!
