# Etapa 10 — `v33d`: Incremento de Segurança `+10% VE` e Primeiro Teste de Rua até `7.052 RPM`

**Data:** 15/12/2026 (19:32–19:48) | **Snapshot:** [`v33d_seq_rua.msq`](../historico_msq/v33d_seq_rua.msq) | **Tag:** `v33d`

## Alterações Exatas (`v33c` → `v33d`)
- **`veTable`:** incremento de margem segura (`+10%`, `155` células) para a primeira saída de rua em Full Sequential.
- **`IAC`:** mantido 100% idêntico ao `v32`.

## Achados dos DataLogs ([`v33drua.mlg`](../datalogs/v33d_v33e_lenta_e_rua/v33drua.mlg) & [`teste idle.mlg`](../datalogs/v33d_v33e_lenta_e_rua/teste%20idle.mlg))
- **Alta rotação em Full Sequential:** motor subiu limpo até **`7.052 RPM`** já na primeira volta!
- **Diagnóstico do "idle hang" (`1.700–1.900 RPM` preso após acelerar):** identificado que `idleAdvRPM = 1.300 RPM` desligava a correção de avanço de marcha lenta assim que o giro passava de `1.300 RPM`, aliado a um degrau abrupto de `+17` pontos na `veTable` entre `46 kPa (38)` e `50 kPa (55)` — ambos corrigidos imediatamente na `v33e`.
