# Etapa 08 — `v33-seq`: Validação ao Vivo do Full Sequential (`Poll level = High`, 4 Canais)

**Data:** 15/12/2026 (18:44–19:09) | **Snapshot:** [`v33_seq_live_v1.msq`](../historico_msq/v33_seq_live_v1.msq) | **Tag:** `v33-seq`

## Marco Histórico do Projeto — Full Sequential Comprovado no Motor!
Como o **TunerStudio MS Lite 3.3 (Free)** não libera a aba `Diagnostics & High Speed Loggers` (Composite Logger), validamos o sensor de fase Hall original do EW10A (3 dentes assimétricos / 720°) via DataLogs `.mlg` regulares (`Sync status`, `Sync Loss #` e `PW1–PW4`):

1. **Prova do sinal físico de fase no Pino 18 (`teste_fase_vivo.mlg`):** em teste de partida com `Single tooth cam`, a ECU saltou de `Sync status = 1` (`Half Sync`, 2 canais) para **`Sync status = 2` (`Full Sync`, 4 canais `PW1=PW2=PW3=PW4`)** com **`0` Sync Loss**!
2. **Prova A/B de polaridade `PollLevelPol` (com motor ligado):**
   - **[`teste_iac63_high.mlg`](../datalogs/v33_validacao_sequencial/teste_iac63_high.mlg) (`PollLevelPol = High`):** marcha lenta limpa e regular, sem cheiro de etanol cru → **POLARIDADE CORRETA CONFIRMADA!**
   - **[`teste_iac63_low.mlg`](../datalogs/v33_validacao_sequencial/teste_iac63_low.mlg) (`PollLevelPol = Low`):** fase invertida em 360°, motor "quadrado", cheiro forte de etanol cru e oscilação violenta (`1.010 ↔ 1.970 RPM`) → **DESCARTADA!**
3. **Lição aprendida sobre `IAC`:** o teste de reduzir `iacCLminValue` de `63 → 30` elevou o giro da lenta de forma indesejada (corrigido definitivamente na etapa `v33c`, restaurando 100% do IAC do `v32`).

## DataLogs desta Etapa ([`datalogs/v33_validacao_sequencial/`](../datalogs/v33_validacao_sequencial/))
| Arquivo | Objetivo | RPM Máx | `Sync status` | `PW3` Máx |
| :--- | :--- | :---: | :---: | :---: |
| `teste_sync_seq.mlg` | Teste inicial de partida sem bicos/bobina | `272` | `[0, 2]` | `12,4 ms` |
| `teste_fase_vivo.mlg` | Prova de pulso real do sensor de fase no Pino 18 | `4.034` | `[0, 1, 2]` | `12,4 ms` |
| `partida teste v33.mlg` | Primeira partida real em Full Sequential | `3.911` | `[0, 2]` | `20,8 ms` |
| `teste_iac63_high.mlg` | Teste A/B: **`PollLevelPol = High` (APROVADO)** | `3.907` | `[0, 2]` | `14,4 ms` |
| `teste_iac63_low.mlg` | Teste A/B: `PollLevelPol = Low` (reprovado — 360° invertido) | `4.476` | `[0, 2]` | `14,9 ms` |
| `2026-12-15_19.08.07.mlg` | Aquecimento inicial em Full Sequential (`CLT 79 °C`) | `4.119` | `[0, 2]` | `12,6 ms` |
