# Citroën ZX 2.0 16V (EW10A) — Calibração Speeduino v0.4 (Etanol E100)

Repositório de versionamento e documentação técnica completa da calibração de injeção eletrônica programável **Speeduino v0.4 (Firmware 2024.02)** via **TunerStudio MS Lite 3.3** em um **Citroën ZX** com conjunto mecânico completo do **Citroën C4 2.0 16V Flex (motor PSA EW10A aspirado, taxa 10,8:1 original)**.

> **Estágio atual:** `v36-validado` — 19,9 min de rua com novo ponto (`87%` VE em `±5%`, 5 colunas WOT com `0,0%` erro, 2-Step `Rolling` com `39` cortes)

---

## Resumo do Setup

| Item | Especificação |
| :--- | :--- |
| **Veículo / Motor** | Citroën ZX com mecânica completa C4 2.0 16V Flex (**PSA EW10A**, 100% original, aspirado) |
| **Injeção / Firmware** | **Speeduino v0.4** (Firmware `2024.02`) — migrado de Semi-Sequencial → **Full Sequential (4 canais)** |
| **Ignição / Velas** | `Wasted Spark` (bobina Corsa) + velas originais **Bosch `FQR7ME`** |
| **Bicos / Combustível** | **Bosch Green Giant 42 lb/h** @ 3,5 bar (~45,3 lb/h efetivos) — **Etanol hidratado (E100, `stoich = 8,6`)** |
| **Sonda Wideband** | **Bosch LSU 4.9** (condicionador `0–5 V = 5,85–11,70 AFR` = `0,680–1,360 λ`) |
| **Admissão / Lenta** | TBI a cabo + motor de passo (IAC) Xsara Picasso EW10 (`Stepper Closed+Open loop`) |
| **Escape** | Coletor 4x1 Xsara Picasso + inox 2,5" direto sem catalisador/abafadores |
| **VVT / Limite de Giro** | VVT desligado no momento \| Corte final **`7.500 RPM`** (`Coolant based`) \| 2-Step **`3.500 RPM`** |

Ficha técnica completa: [relatorios/00_ficha_tecnica_ZX_EW10A.md](relatorios/00_ficha_tecnica_ZX_EW10A.md)

---

## Estrutura do Repositório

- [`tune/ZX_EW10A_Speeduino.msq`](tune/ZX_EW10A_Speeduino.msq) — Mapa ativo que evolui a cada commit (use `git log -p tune/ZX_EW10A_Speeduino.msq` para inspecionar o diff exato entre qualquer versão).
- [`historico_msq/`](historico_msq/) — Snapshots `.msq` nomeados de todas as versões (`v25` → `v36`), prontos para carregar no TunerStudio.
- [`relatorios/`](relatorios/) — Relatório técnico detalhado de cada etapa de evolução.
- [`tabelas_ve/`](tabelas_ve/) — Tabelas VE propostas (`.csv`) e auditorias célula a célula.
- [`datalogs/`](datalogs/) — Todos os 42 DataLogs `.mlg` gravados no carro, organizados por etapa.
- [`tunerstudio/`](tunerstudio/) — Definição oficial `mainController.ini` (Speeduino 2024.02) e atributos do veículo (`vehicle.properties`).
- [`scripts/analisar_log.py`](scripts/analisar_log.py) — Script Python para diagnóstico automático de saúde do motor, análise de VE e auditoria de mapas `.msq`.

---

## Linha do Tempo da Evolução (Commits & Tags)

| Tag | Data | Modo | Resumo da Etapa | Relatório | Mapa |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `v25` | 29/04/2026 | Semi-Seq | Mapa base inicial EW10A E100 (`7.000 RPM`, `2-Step 3.200`) | [01_etapa_v25](relatorios/01_etapa_v25_base_semiseq.md) | [v25](historico_msq/v25_base_semiseq.msq) |
| `v26` | 30/04/2026 | Semi-Seq | Corte por `CLT`, eixo VE até `7.500 RPM` (`83` cél.) e 2-Step `4.000` | [02_etapa_v26](relatorios/02_etapa_v26_protecao_clt_7500rpm.md) | [v26](historico_msq/v26_corte_clt_e_rpm7500.msq) |
| `v27` | 01/05/2026 | Semi-Seq | IAC `63–345`, dwell `3,0 ms`, 2-Step `3.800/3.900 (-9°)` + 8 logs rua | [03_etapa_v27](relatorios/03_etapa_v27_iac_e_2step_3900.md) | [v27](historico_msq/v27_iac_e_2step_3900.msq) |
| `v29` | 07/05/2026 | Semi-Seq | Recalibração global VE (`256` cél.), AFR (`45` cél.), `+1°` lenta + 3 logs (`6.628 RPM`) | [04_etapa_v29](relatorios/04_etapa_v29_ve_afr_ponto_e_logs_maio.md) | [v29](historico_msq/v29_ve_afr_e_ponto.msq) |
| `v31` | 09/05/2026 | Semi-Seq | Refino VE (`86` cél.) e AFR (`18` cél.) + 7 logs de rua (`6.993 RPM`) | [05_etapa_v31](relatorios/05_etapa_v31_refino_ve_rua.md) | [v31](historico_msq/v31_refino_ve_rua.msq) |
| `v32` | 13/05/2026 | Semi-Seq | Consolidação `v32` (referência IAC) + script `analisar_log.py` e Diagnóstico v1 | [06_etapa_v32](relatorios/06_etapa_v32_diagnostico_v1.md) | [v32](historico_msq/v32_base_calibracao_ia.msq) |
| `v33-proposta` | 15/12/2026 | Full Seq *(proj.)* | Proposta `v33` (`Poll level`, higiene manual oficial, platô `7.500 RPM`) + checklist | [07_etapa_v33](relatorios/07_etapa_v33_proposta_seq.md) | [v33](historico_msq/v33_proposta_seq.msq) |
| `v33-seq` | 15/12/2026 | **Full Seq** | **Marco:** Full Sequential comprovado no motor (`Poll level = High`, A/B + 6 logs) | [08_etapa_v33_seq](relatorios/08_etapa_v33_validacao_sequencial.md) | [v33_seq](historico_msq/v33_seq_live_v1.msq) |
| `v33c` | 15/12/2026 | Full Seq | Restauração IAC 100% `v32` + prova individual dos 4 bicos (`INJ1–INJ4`) | [09_etapa_v33c](relatorios/09_etapa_v33b_v33c_iac_e_bicos.md) | [v33c](historico_msq/v33c_seq_iac_v32.msq) |
| `v33d` | 15/12/2026 | Full Seq | `+10% VE` margem de rua + 1ª puxada Full Sequential até `7.052 RPM` | [10_etapa_v33d](relatorios/10_etapa_v33d_primeiro_teste_rua.md) | [v33d](historico_msq/v33d_seq_rua.msq) |
| `v33e` | 15/12/2026 | Full Seq | `idleAdvRPM 2.200`, lenta lisa, diagnóstico vácuo + **19,1 min rua (`7.303 RPM`, `0` Sync Loss)** | [11_etapa_v33e](relatorios/11_etapa_v33e_lenta_lisa_e_rua_19min.md) | [v33e](historico_msq/v33e_seq_lisa.msq) |
| `v34` | 15/12/2026 | Full Seq | **Cura da cabeçada (`AE`)**, VE rua (`82` cél.), 2-Step `3.400/3.500`, partida frio E100 + 2 logs | [12_etapa_v34](relatorios/12_etapa_v34_tipin_2step_frio.md) | [v34](historico_msq/v34_seq_tipin_2step_frio.msq) |
| `v35` | 15/12/2026 | Full Seq | Ajuste fino VE (`49` cél. `≤ 11,43%`): fecha WOT `3.500–4.000` e cruzeiro `30–36 kPa` | [13_etapa_v35](relatorios/13_etapa_v35_refino_ve_wot_cravado.md) | [v35](historico_msq/v35_seq_refino_ve.msq) |
| `v35b` | 16/12/2026 | Full Seq | **Atual:** VE `v35` + **2-Step mais forte** (`Full` cut, `-9°`, `+25% fuel`), ponto intocado | [14_etapa_v35b](relatorios/14_etapa_v35b_2step_full_cut.md) | [v35b](historico_msq/v35b_seq_2step_full.msq) |

| `v35b-validado` | 19/12/2026 | Full Seq | 5 novos logs (**20,2 min rua**, `7.146 RPM`, `0` Sync Loss, WOT `3.000–7.500` cravado) | [15_etapa_v35b_rua](relatorios/15_etapa_v35b_validacao_rua_20min.md) | [v35b](historico_msq/v35b_seq_2step_full.msq) |

| `v36` | 19/12/2026 | **Full Seq** | **Atual:** VE rua (`60` cél.), **novo mapa de ponto** (`advTable1` + `idleAdv ±6°`) e **2-Step Rolling agressivo** (`-8°`, `+25%`, `65–100%`) | [16_etapa_v36](relatorios/16_etapa_v36_ignicao_ve_e_2step_rolling.md) | [v36](historico_msq/v36_com_ponto_seq.msq) |

| `v36-validado` | 19/12/2026 | **Full Seq** | **Atual:** 2 logs de rua `v36` (`19,9 min`, **`87%` VE em `±5%`**, 5 faixas WOT em `0,0%`, 2-Step `39` cortes) | [17_etapa_v36_val](relatorios/17_etapa_v36_validacao_rua_20min.md) | [v36](historico_msq/v36_com_ponto_seq.msq) |

---

## Regras de Segurança Adotadas na Calibração

1. **Saúde primeiro:** todo log é auditado quanto a `Sync Loss`, `Battery V`, `CLT`/`IAT`, mistura pobre em WOT (`> 0,95 λ`) e `Duty Cycle` (`< 85%`).
2. **Controle rigoroso de VE:** alterações automáticas limitadas a no máximo **`±12%` por iteração** e apenas em células com **`n ≥ 15` amostras** estáveis.
3. **Ponto de ignição (`advTable1` / `idleAdvValues`):** nunca alterado automaticamente sem validação prévia de VE e aprovação explícita.
4. **Reprodutibilidade:** cada versão possui tag Git, snapshot `.msq`, relatório técnico e DataLogs `.mlg` correspondentes.
