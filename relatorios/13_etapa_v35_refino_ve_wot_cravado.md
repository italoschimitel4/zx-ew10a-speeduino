# Análise de Rua com Puxadas (`v34-seq`) & Proposta `v35-seq` — Citroën ZX 2.0 16V EW10A

**Data:** 15/12/2026 | **Log analisado:** [2026-12-15_21.48.07.mlg](../datalogs/v34_validacao_rua/2026-12-15_21.48.07.mlg) (10,60 min | 8.391 amostras | Full Sequential `Poll level = High`)
**Arquivos gerados (separados — [CurrentTune.msq](../tune/ZX_EW10A_Speeduino.msq) 100% intacto):**
- Mapa proposto `v35-seq`: [Tune_proposto_v35_seq.msq](../historico_msq/v35_seq_refino_ve.msq)
- Tabela VE `v35-seq`: [sugestao_VE_v35_seq.csv](../tabelas_ve/sugestao_VE_v35_seq.csv)
- Auditoria célula a célula: [sugestao_VE_v35_seq_detalhado.csv](../tabelas_ve/sugestao_VE_v35_seq_detalhado.csv)

---

## 1. Saúde do Motor (`v34-seq` — 10,60 min, 15 puxadas até 7.271 RPM)

| Indicador | Medido no `2026-12-15_21.48.07.mlg` | Status |
| :--- | :---: | :---: |
| **Sincronismo (`Full Sync`)** | `Sync status = 2` (100% do log), **`0 Sync Loss`** (`0 → 0`) | **PERFEITO** |
| **Rotação Máxima** | **`7.271 RPM`** (limpo, sem falhas) | **PERFEITO** |
| **Duty Cycle Máximo** | **`62,9%`** @ `7.253 RPM` (`89 kPa`, `PW = 10,40 ms`, `0,860 λ`) | **MUITO SEGURO** *(teto `85%`)* |
| **Bateria (`Battery V`)** | Mediana **`13,80 V`** (`13,30–13,90 V`) | **IMPECÁVEL** |
| **Temperatura Água (`CLT`) / `Gwarm`** | `79–91 °C` / `100–101%` | **PERFEITO** |
| **Temperatura Ar (`IAT`)** | **`57–67 °C`** *(sensor ativo; aspirando ar quente do cofre sem filtro)* | **ATENÇÃO** *(perde ~6–9 cv)* |
| **WOT (`90 kPa`, `5.000–7.500 RPM`)** | **`0,860–0,884 λ`** *(erro de `0,0%` a `±1,3%` vs alvo `0,872 λ`)* | **CRAVADO!** |
| **2-Step / Launch (`3.500 RPM`)** | **`0` acionamentos** neste log (`Hard Launch = 0`, `Hard Limiter = 0`) | **PENDENTE TESTE** |

> [!NOTE]
> Todos os raros picos breves de sonda acima de `0,96 λ` na entrada de WOT ocorreram imediatamente após troca de marcha com **DFCO ativo** (`TPS = 0%` e `PW = 0,00 ms` nas amostras anteriores). Em carga plena estabilizada houve **zero falta de combustível**.

---

## 2. Resultado de WOT (`90 kPa`) — Alta Rotação 100% Cravada

| Bin RPM (`90 kPa`) | Amostras (`n`) | Lambda Medido (`v34`) | Lambda Alvo | Erro (%) | VE `v34` → `v35` | Situação |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `3.000` | `11` *(abaixo de 15)* | `0,907 λ` | `0,872 λ` | `+4,0%` | `64 → 64` | Mantida (`n < 15`) |
| **`3.500`** | **`39`** | `0,919 λ` | `0,872 λ` | `+5,3%` | **`68 → 72`** (`+5,9%`) | Refinada na `v35` |
| **`4.000`** | **`87`** | `0,895 λ` | `0,872 λ` | `+2,7%` | **`78 → 80`** (`+2,6%`) | Refinada na `v35` |
| **`5.000`** | **`192`** | **`0,872 λ`** | `0,872 λ` | **`0,0%`** | `90 → 90` | **CRAVADA** |
| **`5.500`** | **`217`** | **`0,860 λ`** | `0,872 λ` | **`-1,3%`** | `93 → 93` | **CRAVADA** |
| **`6.500`** | **`191`** | **`0,884 λ`** | `0,872 λ` | **`+1,3%`** | `82 → 82` | **CRAVADA** |
| **`7.500`** | **`37`** | **`0,860 λ`** | `0,872 λ` | **`-1,3%`** | `77 → 77` | **CRAVADA** |

### Resumo das Principais Puxadas em WOT (`MAP ≥ 85 kPa`, `TPS ≥ 75%`)
- **Puxada #2** (`t = 132,8–134,8 s`): `3.882 → 6.593 RPM` | Mediana **`0,860 λ`** (`0,849–0,884 λ`) | `DC max 58,6%`
- **Puxada #3** (`t = 135,6–143,3 s`): `3.872 → 6.778 RPM` | Mediana **`0,872 λ`** (`0,849–0,919 λ`) | `DC max 59,8%`
- **Puxada #5** (`t = 170,2–181,2 s`): `3.584 → 5.903 RPM` | Mediana **`0,872 λ`** (`0,849–0,919 λ`) | `DC max 55,9%`
- **Puxada #6** (`t = 321,2–322,8 s`): `5.025 → 7.191 RPM` | Mediana **`0,872 λ`** (`0,849–0,884 λ`) | `DC max 61,6%`
- **Puxada #9** (`t = 416,6–423,3 s`): `4.102 → 7.271 RPM` | Mediana **`0,884 λ`** (`0,849–0,919 λ`) | `DC max 62,9%`
- **Puxada #14** (`t = 477,0–484,9 s`): `3.947 → 7.239 RPM` | Mediana **`0,860 λ`** (`0,849–0,907 λ`) | `DC max 61,6%`

---

## 3. Diagnóstico da Aceleração Rápida (Tip-in / "Cabeçada") — Curada!

Na `v33e`, abrir o TBI em baixa rotação disparava `AE = 142%` por `260 ms` (`PW = 9,75–11,68 ms`), afogando a sonda no fundo de escala (`0,686–0,709 λ`) e derrubando o giro (`1.065 → 735 RPM`).

Com o novo acerto da `v34` (`aeTime = 150 ms`, `taeRates = [10, 22, 32, 38%]`), nas **8 retomadas/saídas reais sem DFCO prévio**:

| Tempo | Rotação (`início → fim`) | Abertura `TPS` | `AE` Máx | `PW` Máx | Faixa Lambda | Resultado |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `9,7 s` | `1.153 → 2.076 RPM` | `27,0%` | `116%` | `7,60 ms` | `0,884–0,977 λ` | Limpo |
| `20,5 s` | `1.188 → 2.191 RPM` | `14,0%` | `112%` | `6,01 ms` | `0,779–1,035 λ` | Limpo |
| `96,5 s` | `1.207 → 1.744 RPM` | `14,5%` | `114%` | `6,85 ms` | `0,884–1,047 λ` | Limpo |
| `128,7 s` | `1.188 → 2.378 RPM` | `24,0%` | `124%` | `8,77 ms` | `0,767–1,012 λ` | Limpo |
| `314,0 s` | `1.171 → 2.948 RPM` | `27,0%` | `128%` | `9,02 ms` | `0,733–1,128 λ` | Retomada forte, sem afogar |
| `457,4 s` | `1.175 → 2.895 RPM` | `13,5%` | `122%` | `9,49 ms` | `0,767–1,081 λ` | Limpo |

**Conclusão:** A cabeçada por afogamento foi eliminada — `aeTime` e `taeRates` da `v34` ficam mantidos intactos na `v35`.

---

## 4. O Que Muda no `Tune_proposto_v35_seq.msq` (Ajuste Fino de VE)

**Auditoria automática aprovada:**
- **Constantes alteradas:** **APENAS `veTable`** (`49` células refinadas dentre `75` células válidas com `n ≥ 15`; células com erro `< 1,5%` foram preservadas).
- **Limite de segurança:** Delta máximo efetivo = **`11,43%`** (`≤ 12%` rigorosamente respeitado; apenas `3` células em `30 kPa` foram limitadas ao teto).
- **Intocadas:** `IAC` **100% idêntico ao `v32`**, **`advTable1` e `idleAdvValues` 100% intocadas**, `2-Step`, `AE` e partida a frio da `v34` preservados.
- **Power Cycle:** **NÃO é necessário** (apenas tabela `veTable` alterada).

### Onde a `v35` atua:
1. **Entrada de WOT (`90 kPa × 3.500–4.000 RPM`):** `+4` (`68 → 72`) em `3.500 RPM` e `+2` (`78 → 80`) em `4.000 RPM`, fechando o WOT inteiro de `3.500` a `7.500 RPM` em `0,87 λ`.
2. **Cruzeiro leve (`30–36 kPa × 1.300–2.700 RPM`):** a `v34` ainda rodou magra (`1,06–1,21 λ`) porque havia atingido o teto de `+12%` na primeira passada. A `v35` adiciona mais `+3` a `+4` pontos (`+8%` a `+11,4%`), trazendo o cruzeiro para `~1,00 λ` (melhor suavidade e resposta com pé leve).
3. **Transição de carga média (`46–66 kPa × 1.000–4.000 RPM`):** acertos finos de `-5` a `+5` pontos para zerar pequenas ondulações (`0,93–1,09 λ → 0,97–1,00 λ`).

---

## 5. Como Carregar no TunerStudio MS Lite & Próximos Passos

1. Abra o projeto no TunerStudio MS Lite conectado à ECU (motor desligado, ignição ligada).
2. **`File → Load Tune (msq)` (`Ctrl+O`)** → selecione [Tune_proposto_v35_seq.msq](../historico_msq/v35_seq_refino_ve.msq) → **`Burn`** *(não precisa Power Cycle)*.
3. **Testes pendentes recomendados:**
   - **Testar o 2-Step em `3.500 RPM`** (com o carro parado, motor quente `CLT > 80 °C`, embreagem pisada no fundo, acelere até o corte — não houve acionamento neste último log).
   - **Avaliar a 1ª partida fria da manhã no etanol** com o novo enriquecimento da `v34` (`crankingEnrichValues` + `injBatRates`).
   - **Próximo ganho de potência seguro (aguardando sua aprovação):** com a VE agora praticamente cravada em WOT (`0,86–0,88 λ`), já estamos prontos para aplicar a proposta de **ponto de ignição (`advTable1` + `idleAdvValues ±6°`)** descrita na [02_proposta_v33.md](./07_etapa_v33_proposta_seq.md) — gerada em um arquivo separado (`v35_com_ponto.msq`) assim que você autorizar!
   - **Melhoria mecânica de alto retorno:** vedar a pequena entrada de ar falsa da admissão (para a lenta estabilizar nos `~850 RPM`) e instalar filtro + captação de ar frio (`IAT` caiu de `~63 °C` para `~32 °C` rende **+6 a +9 cv** gratuitos).
