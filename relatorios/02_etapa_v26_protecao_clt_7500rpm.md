# Etapa 02 — `v26`: Corte por Temperatura (`Coolant based`), Eixo VE até `7.500 RPM` e 2-Step `4.000 RPM`

**Data:** 30/04/2026 | **Snapshot:** [`v26_corte_clt_e_rpm7500.msq`](../historico_msq/v26_corte_clt_e_rpm7500.msq) | **Tag:** `v26`

## Alterações Exatas (`v25` → `v26` — 15 constantes)
- **Proteção térmica de giro (`hardRevMode`):** alterado de `Fixed` → **`Coolant based`** (`coolantProtTemp = [0, 60, 100, 102, 108, 116 °C]`, `coolantProtRPM = [4000, 5500, 7500, 5500, 2500, 500 RPM]`), elevando `SoftRevLim` para `7.400 RPM` (`SoftLimMax = 0,5 s`) e `hardRevLim` para `7.200 RPM`.
- **Expansão da tabela VE para alta rotação (`rpmBins`):** últimos dois bins ampliados de `6.000 / 7.000` → **`6.500 / 7.500 RPM`**, com **`83` células** da `veTable` ajustadas (variação `-6` a `+36`, média `+5,22`).
- **2-Step / Launch Control:** elevado de `3.100 / 3.200` → **`3.800 / 4.000 RPM`**.
- **Ignição / Arrefecimento / IAC (testes):** `dwellrun` `3,0 → 2,8 ms`, `fanHyster` `6 → 8 °C`, `engineProtectMaxRPM` `2.600 → 2.500`, `iacCLminValue` `63 → 189` e `iacCLmaxValue` `345 → 267`.
