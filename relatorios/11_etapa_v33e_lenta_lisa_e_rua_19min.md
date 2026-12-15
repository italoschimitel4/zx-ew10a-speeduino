# Etapa 11 — `v33e`: `idleAdvRPM = 2.200`, Suavização da Lenta, Diagnóstico de Vácuo e `19,1 min` de Rua (`7.303 RPM`)

**Data:** 15/12/2026 (19:50–20:45) | **Snapshot:** [`v33e_seq_lisa.msq`](../historico_msq/v33e_seq_lisa.msq) | **Tag:** `v33e`

## Alterações Exatas (`v33d` → `v33e` — apenas 2 ajustes cirúrgicos)
- **`idleAdvRPM`:** elevado de `1.300` → **`2.200 RPM`** *(mantendo `idleAdvTPS = 3,0%`)* → eliminou o travamento de giro em `1.700–1.900 RPM`.
- **`veTable` (`20` células na zona de lenta):** suavizado o degrau de `+17` pontos entre `46 kPa` e `50 kPa`, eliminando a oscilação `1.015 ↔ 1.400 RPM`.

## Descobertas nos DataLogs desta Etapa
1. **Diagnóstico mecânico de entrada falsa de ar ([`teste vedacao tbi.mlg`](../datalogs/v33d_v33e_lenta_e_rua/teste%20vedacao%20tbi.mlg)):**
   - Ao tampar manualmente o canal do motor de passo, o `MAP` caiu de `46 → 33–34 kPa`, rotação desceu para `710–730 RPM` e a sonda cravou **`1,000 λ`** — provando pequena entrada de ar falsa física na admissão (causa da lenta quente ficar em `~1.070–1.150 RPM` sem necessidade de "mascarar" mapa).
2. **Teste longo de rua (`19,1 min`, `14.926` amostras — [`teste rua.mlg`](../datalogs/v33d_v33e_lenta_e_rua/teste%20rua.mlg)):**
   - **`0` Sync Loss rodando** até **`7.303 RPM`**, `Duty Cycle` máx `67,3%`, `Battery V` mediana `13,70 V`.
   - Expôs exatamente os 3 alvos da `v34`: (a) WOT `3.000–5.000 RPM` magro em `0,92–0,94 λ`; (b) cabeçada na abertura do TBI causada por **afogamento severo de AE** (`142%` / `11,68 ms` / `0,686 λ`); (c) 2-Step travando em `3.015–3.199 RPM` (`Hard Launch = 0`) por `-10°` entrando cedo demais em `3.000–3.100 RPM`.
