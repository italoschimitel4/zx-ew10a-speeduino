# Etapa 04 — `v29`: Recalibração Geral de VE/AFR, Eixo `1.300 RPM` e Ajuste de Ponto na Lenta

**Data:** 07/05/2026 | **Snapshot:** [`v29_ve_afr_e_ponto.msq`](../historico_msq/v29_ve_afr_e_ponto.msq) | **Tag:** `v29`

## Alterações Exatas (`v27` → `v29` — 5 tabelas/eixos)
- **Tabela VE (`veTable`):** recalibração completa das **`256` células** (enxugamento global do mapa excessivamente gordo: variação `-57` a `-2`, média **`-13,26`** pontos de VE).
- **Tabela Alvo (`afrTable` / `lambdaTable`):** `45` células reajustadas.
- **Eixo RPM VE (`rpmBins`):** bin intermediário de saída da lenta movido de `1.400` → **`1.300 RPM`**.
- **Tabela de Ignição (`advTable1` — 4 células na lenta):** `+1°` para estabilizar marcha lenta:
  - `30 kPa × 800 RPM`: `15° → 16°` \| `30 kPa × 1.000 RPM`: `14° → 15°`
  - `36 kPa × 800 RPM`: `16° → 17°` \| `36 kPa × 1.000 RPM`: `15° → 16°`

## DataLogs de Validação (07–08/05/2026 — 3 arquivos)
| Arquivo | Duração | RPM Máx | `CLT` Máx | `Sync Loss` |
| :--- | :---: | :---: | :---: | :---: |
| `2026-05-07_23.04.03.mlg` | `3,4 min` | `4.147` | `91 °C` | `0 → 0` |
| `2026-05-07_23.52.22.mlg` | `9,0 min` | **`6.628`** | `87 °C` | `1 → 1` |
| `2026-05-08_00.01.25.mlg` | `4,5 min` | `3.044` | `83 °C` | `1 → 1` |
