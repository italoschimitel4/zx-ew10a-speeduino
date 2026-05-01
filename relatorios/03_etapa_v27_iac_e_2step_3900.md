# Etapa 03 — `v27`: Restauração da Faixa IAC (`63–345`), Dwell `3,0 ms` e 2-Step `3.800/3.900 RPM`

**Data:** 01/05/2026 (DataLogs de rua em 06/05/2026) | **Snapshot:** [`v27_iac_e_2step_3900.msq`](../historico_msq/v27_iac_e_2step_3900.msq) | **Tag:** `v27`

## Alterações Exatas (`v26` → `v27` — 13 constantes)
- **Marcha lenta (IAC):** restaurada a janela funcional comprovada do motor de passo Xsara Picasso: `iacCLminValue = 63` e `iacCLmaxValue = 345`.
- **Ignição / Arrefecimento:** restaurado `dwellrun = 3,0 ms`, `fanHyster = 6 °C`, `SoftLimMax = 1,0 s`, `SoftLimRetard = 9°`, `engineProtectMaxRPM = 2.600`.
- **Curva `Coolant based`:** ajustada para `[-10, 0, 60, 100, 110, 112 °C]` → `[3500, 4000, 6500, 7500, 5500, 500 RPM]`.
- **2-Step:** refinado para janela curta de `100 RPM` (**`3.800 / 3.900 RPM`**), `lnchRetard = -9°` e `lnchFuelAdd = 10%`.

## DataLogs de Rua Gravados (06/05/2026 — 8 arquivos em [`datalogs/v27_v29_semiseq/`](../datalogs/v27_v29_semiseq/))
| Arquivo | Duração | RPM Máx | `CLT` Máx | `Sync Loss` |
| :--- | :---: | :---: | :---: | :---: |
| `2026-05-06_18.33.46.mlg` | `20,5 min` | `5.187` | `91 °C` | `4 → 8` |
| `2026-05-06_22.04.52.mlg` | `4,7 min` | `4.614` | `85 °C` | `2 → 2` |
| `2026-05-06_22.09.37.mlg` | `1,2 min` | `4.802` | `82 °C` | `2 → 4` |
| `2026-05-06_22.10.58.mlg` | `3,4 min` | `5.274` | `85 °C` | `4 → 4` |
| `2026-05-06_22.14.31.mlg` | `0,8 min` | `5.459` | `83 °C` | `4 → 4` |
| `2026-05-06_22.15.31.mlg` | `1,4 min` | `4.514` | `86 °C` | `4 → 4` |
| `2026-05-06_22.17.02.mlg` | `2,8 min` | `5.165` | `87 °C` | `4 → 4` |
| `2026-05-06_22.19.58.mlg` | `2,0 min` | `5.312` | `85 °C` | `4 → 4` |
