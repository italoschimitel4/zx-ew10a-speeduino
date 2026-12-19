# Etapa 15 — Validação `v35b` em Cold Start, Testes de 2-Step e `20,23 min` de Rua (`16.198` Amostras)

**Datas:** 16/12/2026 e 19/12/2026 | **Tag:** `v35b-validado`

## Resumo dos 5 DataLogs desta Etapa ([`datalogs/v35b_validacao_rua/`](../datalogs/v35b_validacao_rua/))

| Arquivo | Data | Duração | RPM Máx | Principais Achados |
| :--- | :---: | :---: | :---: | :--- |
| [`v35b frio coldstart.mlg`](../datalogs/v35b_validacao_rua/v35b%20frio%20coldstart.mlg) | 16/12 | `2,0 min` | `3.183` | Partida a frio E100 pegou em `1,7 s`; provado que o "looping infinito" aos `62 s` (`CLT = 50 °C`) foi `DFCO` ciclando `44×` por stepper fora de `Home` |
| [`2026-12-16_18.31_v35b.mlg`](../datalogs/v35b_validacao_rua/2026-12-16_18.31_v35b.mlg) | 16/12 | `5,6 min` | `7.082` | Power Cycle + 4 s meia-chave resolveu o surto; identificada trava de histerese (`iacStepHyster = 6`) mantendo `IAC = 68` até toque no pedal (`68 → 65` baixou `-250 RPM`) |
| [`18 dps quebugou.mlg`](../datalogs/v35b_validacao_rua/18%20dps%20quebugou.mlg) | 16/12 | `3,6 min` | `6.693` | Prova A/B de `Home` (mesmo `IAC = 66` caiu de `1.838 → 1.045 RPM`, estabilizando em **`955 RPM`** com `IAC = 65`); 3 testes 2-Step em `Full` cut `-10°` presos em `3.479 RPM` |
| [`coldstar v35b.mlg`](../datalogs/v35b_validacao_rua/coldstar%20v35b.mlg) | 19/12 | `5,1 min` | `3.137` | Mesmo após Power Cycle, `IAC = 68` frio ficou em `~2.000 RPM` e só assentou quente na rua → indica êmbolo do motor de passo agarrando no frio (recomendada limpeza) |
| [`2026-12-19_teste_rua_v35b.mlg`](../datalogs/v35b_validacao_rua/2026-12-19_teste_rua_v35b.mlg) | 19/12 | **`20,2 min`** | **`7.146`** | **`0 Sync Loss` rodando** (`2 → 2`), **`DC max = 60,9%`**, `Battery = 13,90 V`, **`77%` (`75/98`) das células VE dentro de `±5%`** e WOT `3.000–7.500 RPM` cravado em **`0,860–0,884 λ`**! |

## Descoberta Definitiva do 2-Step
Tanto em `-10°` quanto em `-6°` com **`hardCutType = "Full"`**, o motor aspirado perdia aceleração no `Soft Limit (3.400 RPM)` e oscilava entre **`3.398` e `3.479 RPM`** sem alcançar o `Hard Limit (3.500 RPM)` (`Hard Launch = 0`) — explicando por que não pipocou em `Full` cut, enquanto pipocou continuamente na `v34` com `Rolling` cut (que já inicia corte ativo em `3.400 RPM`)!
