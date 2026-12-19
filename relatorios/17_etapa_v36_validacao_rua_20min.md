# Etapa 17 — Validação de Rua `v36` (Novo Mapa de Ponto + 2-Step Rolling — `19,87 min`)

**Data:** 19/12/2026 | **Tag:** `v36-validado` | **Mapa ativo:** [`v36_com_ponto_seq.msq`](../historico_msq/v36_com_ponto_seq.msq)

## DataLogs Validados ([`datalogs/v36_validacao_ponto/`](../datalogs/v36_validacao_ponto/))

| Arquivo | Duração | Amostras | RPM Máx | `DC` Máx | Destaques |
| :--- | :---: | :---: | :---: | :---: | :--- |
| [`v36ponto.mlg`](../datalogs/v36_validacao_ponto/v36ponto.mlg) | `10,48 min` | `7.854` | **`7.039`** | **`60,3%`** | `0` Sync Loss rodando, 7 puxadas WOT (`0,860–0,884 λ`, `27–32°`), carro perceptivelmente mais suave nas retomadas |
| [`teste 2 dps de desligar e ficar doido.mlg`](../datalogs/v36_validacao_ponto/teste%202%20dps%20de%20desligar%20e%20ficar%20doido.mlg) | `9,39 min` | `10.786` | `6.553` | `57,5%` | `0` Sync Loss rodando, lenta mediana **`1.024 RPM`** (`0,988 λ`), **2-Step `Rolling` ativo (`39` cortes `Hard Launch` em `5,04 s` a `-8°`)** |

## Resultados Consolidados (`18.640` Linhas)
- **Precisão Global da VE (`124` células `n ≥ 15`):** **`87%` (`108/124`) dentro de `±5%`** e **`60%` (`75/124`) dentro de `±3%`**.
- **WOT (`90 kPa`) — 5 colunas com `0,0%` de erro exato (`0,872 λ`):**
  - `2.200 RPM`: `0,872 λ` (`0,0%`) | `2.400 RPM`: `0,872 λ` (`0,0%`) | `2.700 RPM`: `0,884 λ` (`+1,3%`)
  - `3.500 RPM`: `0,872 λ` (`0,0%`) | `4.000 RPM`: `0,860 λ` (`-1,3%`) | `5.000 RPM`: `0,872 λ` (`0,0%`)
  - `5.500 RPM`: `0,872 λ` (`0,0%`) | `6.500 RPM`: `0,884 λ` (`+1,3%`)
- **Diagnóstico para a próxima iteração (`v37`):** identificada ligeira cabeçada de `0% → 10–15% TPS` causada por leve falta (`1,10–1,337 λ`) devido a `taeThresh = 58 %/s` alto para aberturas suaves, `aeTime = 150 ms` curto na subida inicial de MAP e `DFCO` atuando cedo em `1.800 RPM` / `0,2 s` no trânsito.
