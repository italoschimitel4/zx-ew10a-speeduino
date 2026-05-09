# Etapa 05 — `v31`: Refino de VE em Rua (`86` células) e Bateria de Logs até `6.993 RPM`

**Data:** 09/05/2026 | **Snapshot:** [`v31_refino_ve_rua.msq`](../historico_msq/v31_refino_ve_rua.msq) | **Tag:** `v31`

## Alterações Exatas (`v29` → `v31` — 3 tabelas)
- **`veTable`:** `86` células refinadas com base nos logs de 07–08/05 (variação `-22` a `+6`, média `-1,60`).
- **`afrTable` / `lambdaTable`:** `18` células ajustadas.

## Bateria de DataLogs (09/05/2026 — 7 arquivos em [`datalogs/v31_v32_semiseq/`](../datalogs/v31_v32_semiseq/))
| Arquivo | Duração | RPM Máx | `CLT` Máx | `Sync Loss` | Destaque |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `partida.mlg` | `3,3 min` | `2.317` | `43 °C` | `0 → 9` | Partida a frio E100 (cranking longo) |
| `teste v31.mlg` | `3,0 min` | `6.856` | `84 °C` | `9 → 9` | Puxadas de validação `v31` |
| `2026-05-09_09.27.09.mlg` | `2,6 min` | `6.925` | `85 °C` | `9 → 9` | Puxadas em alta rotação |
| `2026-05-09_09.33.23.mlg` | `11,0 min` | `4.576` | `91 °C` | `9 → 0` | Trânsito/cruzeiro quente |
| `2026-05-09_12.41.56.mlg` | `1,4 min` | **`6.993`** | `85 °C` | `2 → 2` | Puxada até o corte de `7.000 RPM` |
| `2026-05-09_12.43.22.mlg` | `4,6 min` | `6.646` | `89 °C` | `2 → 2` | Retomadas e carga plena |
| `2026-05-09_12.55.21.mlg` | `14,3 min` | `6.053` | `91 °C` | `2 → 2` | Log longo de rua (base do Diagnóstico v1) |
