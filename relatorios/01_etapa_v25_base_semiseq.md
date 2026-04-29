# Etapa 01 — `v25`: Mapa Base Inicial Semi-Sequencial (EW10A E100)

**Data:** 29/04/2026 | **Snapshot:** [`v25_base_semiseq.msq`](../historico_msq/v25_base_semiseq.msq) | **Tag:** `v25`

## Configuração Base Registrada
Primeiro mapa salvo do projeto do Citroën ZX 2.0 16V (EW10A aspirado no etanol hidratado) rodando em Speeduino v0.4 (Firmware 2024.02):

| Parâmetro | Valor em `v25` |
| :--- | :--- |
| **Injeção (`injLayout`)** | `Semi-Sequential` |
| **Ignição (`sparkMode`)** | `Wasted Spark` |
| **Sensor Secundário (`trigPatternSec`)** | `Single tooth cam` (`PollLevelPol = Low`) |
| **Estequiometria / ReqFuel** | `stoich = 8,6` \| `reqFuel = 13,0 ms` (bicos Bosch 42 lb/h @ 3,5 bar) |
| **Corte de Giro (`hardRevMode` / `hardRevLim`)** | `Fixed` \| `Soft = 6.800 RPM` \| `Hard = 7.000 RPM` (`Full` cut, `Spark Only`) |
| **2-Step / Launch Control** | `Soft = 3.100 RPM` \| `Hard = 3.200 RPM` \| `Retard = -10°` \| `FuelAdd = +8%` |
| **Marcha Lenta (`IAC`)** | `Stepper Closed+Open loop` (`Min = 63`, `Max = 345`) |
| **Aceleração Rápida (`AE`)** | `aeTime = 260 ms` \| `taeRates = [19, 57, 72, 70%]` |
| **Eixo RPM VE (`rpmBins`)** | `600` até `7.000 RPM` |

## Observações
- Baseline inicial de partida e funcionamento do motor EW10A no cofre do ZX, ainda com limite de giro conservador em `7.000 RPM` e corte fixo.
