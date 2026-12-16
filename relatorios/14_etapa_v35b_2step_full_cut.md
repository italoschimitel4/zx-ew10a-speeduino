# Etapa 14 — `v35b`: 2-Step Mais Agressivo (`Full` Cut, `-9°`, `+25%` Combustível)

**Data:** 16/12/2026 | **Snapshot:** [`v35b_seq_2step_full.msq`](../historico_msq/v35b_seq_2step_full.msq) | **Tag:** `v35b`

## Diagnóstico do Teste Prático em Vídeo (`v34`)
- A **cabeçada ao abrir o TBI** foi confirmada como **100% resolvida** na prática.
- O **2-Step em `3.500 RPM`** subiu rápido e encostou com folga no corte, gerando pipocos médios e som contínuo tipo metralhadora devido ao corte `Rolling` (`-4°` / `+15%`).
- Decisão conjunta de manter o **mapa de ponto (`advTable1` / `idleAdvValues`) 100% intocado** até coletar o próximo log de rua completo com a VE refinada da `v35/v35b` *(já mapeado um vale invertido em `2.000–2.700 RPM × 55–80 kPa` com `23–24°` para a etapa seguinte de ignição)*.

## Alterações Exatas (`v35` → `v35b` — apenas 3 constantes de 2-Step)

| Constante | `v34 / v35` | **`v35b`** | Objetivo Técnico |
| :--- | :---: | :---: | :--- |
| **`hardCutType`** | `"Rolling"` | **`"Full"`** *(igual ao `v32`)* | Corta a faísca dos **4 cilindros simultaneamente** mantendo os bicos ativos (`Spark Only`), enviando volume cheio de mistura crua ao coletor 4x1 inox |
| **`lnchRetard`** | `-4,0°` | **`-9,0°`** *(igual ao `v32`)* | Dispara a faísca 9° DPMS na janela curta (`3.400–3.500 RPM`), jogando a frente de chama na abertura da válvula de escape sem travar a subida |
| **`lnchFuelAdd`** | `15,0%` | **`25,0%`** | Enriquece o corte para `~0,75–0,78 λ`, maximizando a detonação sonora no escapamento inox 2,5" direto sem encharcar velas `FQR7ME` |

## Auditoria
- **VE:** 100% idêntica à `v35`.
- **Ignição (`advTable1` / `idleAdvValues`):** 100% intocada.
- **Marcha lenta (`IAC`):** 100% idêntica ao `v32`.
- **Power Cycle:** não necessário (`File → Load Tune` → `Burn`).
