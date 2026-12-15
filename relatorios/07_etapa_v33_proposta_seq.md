# Proposta de Calibração v33 (Auditada com Manual Oficial Speeduino + MS Lite) — Citroën ZX 2.0 16V (EW10A)

**Arquivos gerados e auditados (separados para revisão visual — [CurrentTune.msq](../tune/ZX_EW10A_Speeduino.msq) permanece 100% intacto):**
- Mapa Semi-Sequencial (Plano B): [Tune_proposto_v33.msq](../historico_msq/v33_proposta_seq.msq)
- Mapa Sequencial + Poll Level (Plano A — Teste Composite Logger): [Teste_Sync_Sequencial_v33.msq](../historico_msq/v33_teste_sync_seq.msq)
- Tabela VE recalculada: [sugestao_VE_v1.csv](../tabelas_ve/sugestao_VE_v1.csv)
- Auditoria célula a célula (amostras, AFR, Lambda, Gwarm, VE): [sugestao_VE_v1_detalhado.csv](../tabelas_ve/sugestao_VE_v1_detalhado.csv)
- Checklist de quarta-feira (MS Lite): [03_checklist_teste_quarta_v33.md](./07b_checklist_teste_sequencial_v33.md)
- Script atualizado: [analisar_log.py](../scripts/analisar_log.py)

> [!CAUTION]
> **Alerta encontrado no `CurrentTune.msq` (salvo em 15/12 às 13:00):** `iacCLminValue = 165` ficou **MAIOR** que `iacCLmaxValue = 99` (invertido!). **NÃO dê Burn no `CurrentTune.msq` atual.** Tanto o `Tune_proposto_v33.msq` quanto o `Teste_Sync_Sequencial_v33.msq` já corrigem os batentes do IAC para **`30` a `165` passos**!

> [!NOTE]
> **TunerStudio MS Lite (Free):** o recurso `File → Compare Tune` **NÃO existe na versão gratuita**. Para revisar visualmente antes de gravar, use **`File → Work Offline` (`Ctrl+W`)** → **`File → Load Tune (msq)` (`Ctrl+O`)**. E para aplicar alterações que exigem `Power Cycle`, **desligue a chave E desconecte o cabo USB** (Manual p. 70 e 92 — o USB mantém o Arduino Mega ligado mesmo sem 12 V!).

---

## 1. Base de Calibração Confirmada (`stoich = 8.6`, visualização em Lambda `λ` + `WUE = 100%` aos 80 °C)

Mantendo a base real da sonda (`stoich = 8.6`, `0–5 V = 5,85–11,70 AFR` / `0,680–1,360 λ`, `multiplyMAP = Baro`, `includeAFR = No`):
- **Lenta (`≤ 1.000 RPM`, `≤ 50 kPa`):** alvo **`0,988 λ`** (`8,5 AFR`)
- **Cruzeiro (`> 1.000 RPM`, `≤ 50 kPa`):** alvo **`1,000 λ`** (`8,6 AFR`)
- **Transição (`56–80 kPa`):** progressão suave **`0,965 → 0,930 → 0,907 λ`** (`8,3 → 8,0 → 7,8 AFR`)
- **Plena Carga / WOT (`90–100 kPa`):** alvo **`0,872 λ`** (`7,5 AFR`, faixa ótima `0,85–0,88 λ`)

**Compensação exata do WUE:** como os logs quentes rodaram com `Gwarm = 102–103%`, ao zerar o WUE para `100%` aos `80 °C` (Manual p. 72), o cálculo da VE compensou esse fator diretamente:

$$\text{VE}_{\text{ideal (WUE 100\%)}} = \text{VE}_{\text{log (v31)}} \times \frac{\text{Gwarm}_{\text{med}}}{100} \times \frac{\lambda_{\text{med}}}{\lambda_{\text{alvo}}}$$

- **Auditoria de segurança verificada:** `810/810` constantes válidas, **delta máximo de VE = `12,00%`** (estritamente ≤ ±12%), **mínimo de amostras = `15`** (`115` células alteradas, `21` limitadas ao teto de ±12%), **`advTable1` e `idleAdvValues` 100% inalteradas** (Regra #4).

---

## 2. Resumo Exato das 22 Constantes Alteradas no `Tune_proposto_v33.msq` (+3 no Sequencial)

### A) Combustível: `veTable`, `wueBins`/`wueRates`, `afrTable`/`lambdaTable`

1. **WUE (`wueBins` / `wueRates`):**
   - Atual: `[-10:119, 0:117, 10:115, 20:113, 30:111, 40:109, 60:106, 80:103, 100:100, 102:103]`
   - Proposto (`v33`): **`[-10:119, 0:117, 10:115, 20:113, 30:111, 40:109, 50:107, 60:105, 80:100, 100:100]`**
   - Zera o enriquecimento em `80 °C` e obedece ao Manual Speeduino p. 72 (*último bin na temperatura de trabalho = `100%`*, removendo o `103% @ 102 °C`).
2. **`afrTable` e `lambdaTable`:** substituída pela tabela coerente na base `8.6` (`0,988–1,000 λ` lenta/cruzeiro → `0,872 λ` em 90–100 kPa), eliminando o alvo perigoso de `0,977 λ` (`8,4 AFR`) em WOT de 2.700–3.000 RPM. *(Como `includeAFR = No`, alterar esta tabela não duplica a correção da VE — Manual p. 41.)*
3. **Destaque da `veTable` em Plena Carga (`90 kPa`, compensada para WUE 100%):**

| RPM | Amostras | λ Log (`v31`) | λ Alvo | `Gwarm` | VE `v31` | VE `CurrentTune` | VE Ideal | **VE `v33`** | Delta vs Atual |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1800 | 55 | 0,814 | 0,872 | 103% | 52 | 52 | 50,0 | **50** | `-3,8%` |
| 2000 | 57 | 0,884 | 0,872 | 103% | 56 | 53 | 58,4 | **58** | `+9,4%` |
| 2200 | 89 | 0,884 | 0,872 | 103% | 59 | 54 | 61,6 | **60** | `+11,1%` *(teto)* |
| 2400 | 150 | 0,884 | 0,872 | 103% | 56 | 50 | 58,4 | **56** | `+12,0%` *(teto)* |
| 2700 | 277 | 0,907 | 0,872 | 103% | 53 | 47 | 56,8 | **52** | `+10,6%` *(teto)* |
| 3000 | 457 | 0,907 | 0,872 | 103% | 53 | 47 | 56,8 | **52** | `+10,6%` *(teto)* |
| 3500 | 461 | 0,919 | 0,872 | 102% | 56 | 55 | 60,2 | **60** | `+9,1%` |
| 4000 | 683 | 0,884 | 0,872 | 102% | 67 | 67 | 69,3 | **69** | `+3,0%` |
| 5000 | 473 | 0,849 | 0,872 | 102% | 82 | 80 | 81,4 | **81** | `+1,2%` |
| 5500 | 332 | 0,837 | 0,872 | 103% | 86 | 82 | 85,0 | **85** | `+3,7%` |
| 6500 | 264 | 0,826 | 0,872 | 103% | 79 | 75 | 77,0 | **77** | `+2,7%` |

```text
DELTA VE PROPOSTA (v33) - CurrentTune.msq (MAP alto -> baixo; '.' = sem alteração)
MAP\RPM  600  800 1000 1300 1800 2000 2200 2400 2700 3000 3500 4000 5000 5500 6500 7500
100 kPa    .    .    .    .    .    .    .    .    .    .    .    .    .    .    .    .
 90 kPa    .    .    .   +4   -2   +5   +6   +6   +5   +5   +5   +2   +1   +3   +2    .
 80 kPa    .    .   +3   +2   -2   +4   +5   +5   +5   +5   +4   +2    .    .    .    .
 70 kPa    .    .   +2   +6   +1   +4   +3   +5   +1   +3   +2   +1    .    .    .    .
 66 kPa    .   -1   +2   +4   -5   +3   +5   +5   +2   +3   +3    .    .    .    .    .
 60 kPa    .    .    .   +2   -4   -1   +4   +4   +1   +1   +1   -4    .    .    .    .
 56 kPa    .    .   +5   +4   -1   -1   +2   +4    .   +4   +3   -5    .    .    .    .
 50 kPa    .    .   +4   +4   -2   -1    .    .    .   +1   -1    .    .    .    .    .
 46 kPa    .   -3   -1    .   -1   -1    .   +2   -1   -1   -2    .    .    .    .    .
 40 kPa   -1   -3   -1    .   -1   -1   -1   +2   +2    .   -4    .    .    .    .    .
 36 kPa   -2    .   -1   -2    .   -2   -2   +2   -2   -3   -5    .    .    .    .    .
 30 kPa   -2   -1    .   -3    .   -1   -1   +2   -3   -3   -5    .    .    .    .    .
 26 kPa    .   -2    .   -3   -1   +1   -1   +3    .    .    .    .    .    .    .    .
 20 kPa    .    .   +2    .   -2   +2    .    .   -3    .   -4    .    .    .    .    .
 10 kPa    .    .    .   -2   -2    .    .    .    .    .    .   -4    .    .    .    .
  0 kPa    .    .    .    .    .    .    .    .    .    .    .    .    .    .    .    .
```

### B) Corte de Giro por Temperatura (7.500 RPM pleno em `82–100 °C`) & 2-Step (`3.500 RPM` rápido + estouros)

| Parâmetro | `CurrentTune.msq` | **`Tune_proposto_v33.msq`** | Finalidade / Manual |
| :--- | :---: | :---: | :--- |
| `SoftRevLim` / `hardRevLim` | `7400` / `7000` | **`7300` / `7500`** | Aviso suave (`Soft`) 200 RPM antes do corte final |
| `coolantProtTemp` (°C) | `-10, 0, 60, 100, 110, 112` | **`10, 50, 75, 82, 100, 108`** | Protege até `75 °C` e libera 100% a partir de `82 °C` |
| `coolantProtRPM` (RPM) | `3500, 4000, 6500, 7500, 5500, 500` | **`3500, 5000, 6500, 7500, 7500, 3500`** | Platô `7.500 RPM` em `82–100 °C` + limp-home seguro (`> engineProtectMaxRPM 2600`) |
| `engineProtectType` / `hardCutType` | `Spark Only` / `Full` | **`Spark Only` / `Rolling`** | Corte só ignição + janela cadenciada muito mais rápida |
| `rollingProtRPMDelta` / `Cut%` | `-250.. -50` / `25..90%` | **`-150,-100,-50,-20` / `35,60,85,95%`** | Corte curto e seco colado no limite |
| `lnchSoftLim` / `lnchHardLim` | `4000` / `4100` | **`3100` / `3500`** | 2-Step em `3.500 RPM` com 400 RPM de atraso antes do corte |
| `lnchRetard` (absoluto) / `lnchFuelAdd` | `-12°` / `25%` | **`-10°` / `12%`** | Atraso absoluto forte sem afogar no etanol |
| `flatSArm` | `3200 RPM` | **`2500 RPM`** | Só arma Launch com embreagem pisada abaixo de `2.500 RPM` |

### C) 5 Correções de Conformidade com o Manual Oficial Speeduino (Novidade da Auditoria!)

| Parâmetro | `v32` / `CurrentTune` | **`Tune_proposto_v33.msq`** | Motivo Técnico (Manual + Logs) |
| :--- | :---: | :---: | :--- |
| `dutyLim` | `90%` | **`85%`** | Manual p. 40 + Regra #2 (pico real foi `68,3% @ 6.925 RPM`; protege os bicos) |
| `knock_mode` | `"Analog"` (`Pin 3`, `7.5 V`) | **`"Off"`** *(Power Cycle)* | Sem sensor físico — `Pin 3` na v0.4 é digital (`pinTrigger3`), puro lixo de EEPROM |
| `airConEnable` | `"On"` (`Pin 30` inv / `Pin 6`) | **`"Off"`** *(Power Cycle)* | Sem compressor A/C — no log `Pino solicitacao A/C` lia `1,0` fixo o tempo todo |
| `iacCLminValue` | `63` (`v32`) / `165` (`15/12`!) | **`30`** *(Power Cycle)* | Múltiplo exato de `idleRes=3`; destrava o IAC que ficava colado em `65` travando a lenta em 900 RPM |
| `iacCLmaxValue` | `345` (`v32`) / `99` (`15/12`!) | **`165`** *(Power Cycle)* | Múltiplo exato de `idleRes=3`; respeita `iacMaxSteps = 180` (Manual p. 80–82) e elimina a inversão `165 > 99` |

### D) Diferença Extra no `Teste_Sync_Sequencial_v33.msq` (apenas +3 constantes)
- `trigPatternSec`: `"Single tooth cam"` → **`"Poll level"`** *(Power Cycle)*
- `PollLevelPol`: `"Low"` → **`"High"`** *(validar no `Composite Logger`)*
- `injLayout`: `"Semi-Sequential"` → **`"Sequential"`** *(Power Cycle; mantém `divider = 2`, `Alternating`, `reqFuel = 13.0`, `inj4CylPairing = 1+3 & 2+4` e `injAng = 355°` exatamente conforme Manual p. 37–39!)*

---

## 3. Propostas de Ignição — **NÃO APLICADAS NO `v33`** (Aguardando Sua Aprovação — Regra #4)

### 3.1. `Idle Advance` (`idleAdvValues`) — Achado Real no Log `2026-05-09_12.55.21.mlg`
- Provamos no log que o **sentido (sinal)** do seu `idleAdvValues` está **CORRETO** no firmware `2024.02` (`Idle RPM Delta = Alvo - RPM`, conforme o texto do Manual p. 87 — atenção que a Fig. 59 p. 86 do manual tem imagem antiga invertida!).
- **Porém a amplitude atual `[-12, -5, -1, +1, +5, +12]` é exagerada:** quando a lenta cai para `500–600 RPM`, a ECU joga **`33°–34°` de ponto a 50–61 kPa** (passa do MBT, perde torque e dá gangorra na lenta!).
- **Proposta para aprovação na `v34`:** suavizar para **`[-6, -4, -2, +2, +4, +6]`** nos mesmos bins `[-200, -100, -50, +50, +100, +200 RPM]`.

### 3.2. Tabela Principal de Ponto (`advTable1`) — Para Aprovação na `v34`
Como `TrigAng = -132°` foi conferido na pistola estroboscópica, esta proposta:
1. Recua baixa/média WOT (`1.800–3.000 RPM`, `90–100 kPa`) de `26–29°` para **`21–27°`** (elimina a inversão onde WOT tinha mais ponto que `60–70 kPa`).
2. Avança `+1°` a `+2°` suaves em alta WOT (`4.000–7.500 RPM`: `29–32°`).
3. Suaviza cruzeiro/carga parcial (`50–80 kPa`, `2.000–2.700 RPM`).

```text
PROPOSTA advTable1 (graus APMS) — SOMENTE PARA APROVAÇÃO (não gravada no v33)
MAP\RPM  600  800 1000 1400 1800 2000 2200 2400 2700 3000 3500 4000 5000 5500 6000 7500
100 kPa   18   12   11   17   21   22   23   24   25   26   27   28   29   29   30   31
 90 kPa   19   13   12   18   22   23   24   25   26   27   28   29   30   30   30   32
 80 kPa   20   14   13   19   24   25   26   26   27   28   29   30   30   31   31   32
 70 kPa   21   15   14   21   25   26   27   28   28   29   30   31   31   31   31   33
 66 kPa   21   16   15   22   26   27   28   28   29   30   31   31   31   32   31   33
 60 kPa   21   17   16   22   27   28   28   29   29   30   31   31   31   32   31   33
 56 kPa   21   18   17   23   27   28   29   29   30   31   32   31   31   32   31   34
 50 kPa   22   19   18   23   28   29   30   30   31   31   32   31   31   32   31   34
 46 kPa   22   18   18   23   28   29   30   31   31   32   32   31   31   32   31   34
 40 kPa   22   18   17   23   29   30   31   31   32   32   32   31   31   32   31   34
 36 kPa   22   17   16   22   29   30   31   32   32   32   32   31   31   32   31   34
 30 kPa   22   16   15   22   29   30   31   32   32   32   32   31   31   32   31   34
```

---

## 4. Roadmap Técnico para a `v34` (Após o Log de Quarta-Feira)
1. **Compensação de Tensão dos Bicos (`brvBins` / `injBatRates`) + Partida a Frio (`crankingEnrichValues` / `primePulse`):** provamos no log que ao ligar a ventoinha a tensão cai de `13,7 V → 12,6 V` com **`Gbattery = 100%` (zero compensação!)**, e no arranque (`10 V`) o dead time do Bosch Green Giant só recebe `112%` (em vez de ~`160–175%`).
2. **Aceleração Rápida (`AE`):** encurtar `aeTime` (`260 ms` → `~150–180 ms`) e ajustar `taeRates` para eliminar excesso ao bombar o pedal.
3. **EGO Closed-Loop (quando VE estiver cravada):** corrigir os limites que hoje estão em escala de gasolina (`ego_min_afr = 10.0` / `1,16 λ`, `ego_max_afr = 17.0`, `egoMAPMax = 0`) para faixa de etanol (`6,8–10,0 AFR` = `0,79–1,16 λ`, `MAP ≤ 85 kPa`).
4. **Aplicação de `advTable1` + `idleAdvValues` (`±6°`)** após sua aprovação e validação da VE no log limpo.
