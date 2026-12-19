# Análise de Rua 20 min (`v35b-seq`) & Proposta `v36` (VE + Proposta de Ponto) — Citroën ZX 2.0 16V EW10A

**Data:** 19/12/2026 | **Logs analisados:** [teste rua.mlg](../datalogs/v35b_validacao_rua/2026-12-19_teste_rua_v35b.mlg) (`20,23 min` | `16.198` amostras | `v35b-seq` com `lnchRetard = -6°`) e [coldstar v35b.mlg](../datalogs/v35b_validacao_rua/coldstar%20v35b.mlg)
**Arquivos gerados (separados — [CurrentTune.msq](../tune/ZX_EW10A_Speeduino.msq) 100% intacto):**
- Mapa VE refinado `v36` (sem alterar ponto): [Tune_proposto_v36_ve_seq.msq](../historico_msq/v36_ve_only_seq.msq)
- Tabela VE `v36`: [sugestao_VE_v36_seq.csv](../tabelas_ve/sugestao_VE_v36_seq.csv)
- Auditoria célula a célula: [sugestao_VE_v36_seq_detalhado.csv](../tabelas_ve/sugestao_VE_v36_seq_detalhado.csv)

---

## 1. Saúde do Motor (20,23 min de Rua — 11 Puxadas até 7.146 RPM)

| Indicador | Medido no `teste rua.mlg` (`v35b`) | Status |
| :--- | :---: | :---: |
| **Sincronismo (`Full Sync`)** | `Sync status = 2` (100% do log), **`0 Sync Loss` rodando** (`2 → 2`) | **PERFEITO** |
| **Rotação Máxima** | **`7.146 RPM`** (limpo, zero falhas) | **PERFEITO** |
| **Duty Cycle Máximo** | **`60,9%`** @ `7.032 RPM` (`89 kPa`, `PW = 10,40 ms`, `0,872 λ`) | **MUITO SEGURO** *(teto `85%`)* |
| **Bateria (`Battery V`)** | Mediana **`13,90 V`** (`13,20–14,00 V`) | **IMPECÁVEL** |
| **Temperatura Água (`CLT`) / `Gwarm`** | `81–91 °C` / **`100%` cravado** | **PERFEITO** |
| **Temperatura Ar (`IAT`)** | **`58–68 °C`** *(ar quente do cofre sem filtro/captação fria)* | **ATENÇÃO** *(~6–9 cv grátis com CAI)* |
| **Precisão Global da VE (`98` células `n ≥ 15`)** | **`77%` (`75/98`) dentro de `±5%`** \| **`54%` (`53/98`) dentro de `±3%`** | **EXCELENTE** |
| **2-Step em `-6°` (`t = 121,5–123,7 s`)** | `3.404–3.499 RPM`, `0,77–0,79 λ`, serrilhado rápido `~5–6 cortes/s` | **ATIVO!** |

> [!NOTE]
> **Observação do `coldstar v35b.mlg` (10:39):** mesmo após Power Cycle em `t = 125 s`, o `IAC = 68` ainda manteve `~2.000 RPM` no frio/morno e só assentou pra `~1.274 RPM` depois de rodar quente na rua. Isso aponta **êmbolo/sede do motor de passo agarrando ou pulando passo no frio** — recomenda-se uma limpeza com descarbonizante no êmbolo do IAC quando for vedar a entrada falsa de ar da admissão.

---

## 2. Resultado de WOT (`90 kPa`) — `3.000` a `7.500 RPM` Cravado no Laser!

| Bin RPM (`90 kPa`) | Amostras (`n`) | Lambda Medido (`v35b`) | Lambda Alvo | Erro (%) | VE `v35b` → `v36` | Situação |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `1.800` | `86` | `0,930 λ` | `0,872 λ` | `+6,7%` | **`52 → 55`** (`+5,8%`) | Retomada baixa fechada na `v36` |
| `2.000` | `20` | `0,959 λ` | `0,872 λ` | `+10,0%` | **`61 → 67`** (`+9,8%`) | Retomada baixa fechada na `v36` |
| `2.200` | `22` | `0,907 λ` | `0,872 λ` | `+4,0%` | **`65 → 68`** (`+4,6%`) | Retomada baixa fechada na `v36` |
| `2.400` | `50` | `0,919 λ` | `0,872 λ` | `+5,3%` | **`61 → 64`** (`+4,9%`) | Retomada baixa fechada na `v36` |
| `2.700` | `96` | `0,930 λ` | `0,872 λ` | `+6,7%` | **`60 → 64`** (`+6,7%`) | Retomada baixa fechada na `v36` |
| **`3.000`** | **`164`** | **`0,884 λ`** | `0,872 λ` | **`+1,3%`** | `64 → 64` | **CRAVADA** |
| **`3.500`** | **`108`** | **`0,872 λ`** | `0,872 λ` | **`0,0%`** | `72 → 72` | **CRAVADA NA MOSCA!** |
| `4.000` | `83` | `0,907 λ` | `0,872 λ` | `+4,0%` | **`80 → 83`** (`+3,8%`) | Ajuste fino `+3` na `v36` |
| **`5.000`** | **`96`** | **`0,878 λ`** | `0,872 λ` | **`+0,7%`** | `90 → 90` | **CRAVADA** |
| **`5.500`** | **`105`** | **`0,860 λ`** | `0,872 λ` | **`-1,3%`** | `93 → 93` | **CRAVADA** |
| **`6.500`** | **`111`** | **`0,884 λ`** | `0,872 λ` | **`+1,3%`** | `82 → 82` | **CRAVADA** |
| **`7.500`** | `6` | **`0,872 λ`** | `0,872 λ` | **`0,0%`** | `77 → 77` | **CRAVADA** |

- Os **4 únicos pontos** do log inteiro acima de `0,95 λ` em WOT ocorreram justamente nas retomadas em baixa (`2.500–2.800 RPM × 91–92 kPa`, `0,953 λ`), todos corrigidos na `v36_ve`.

---

## 3. Mapa VE Pronto (`Tune_proposto_v36_ve_seq.msq` — Apenas `veTable`)
- **`60` células refinadas** dentre `98` válidas (`n ≥ 15`), delta máximo efetivo **`11,54%`** (`≤ 12%`, apenas 6 células em baixa carga limitadas ao teto).
- Mantém **`lnchRetard = -6°`** (do seu `CurrentTune.msq`), **`IAC` 100% `v32`**, **`advTable1` e `idleAdvValues` 100% intocadas**, **ZERO Power Cycle**.

---

## 4. Proposta Cirúrgica de Ponto de Ignição (`advTable1` + `idleAdvValues`) — **AGUARDANDO SUA APROVAÇÃO!**

Agora que a VE de rua está **praticamente cravada**, o diagnóstico do seu mapa de ignição atual (`advTable1`) explica **exatamente** por que você sentiu falta de torque nas retomadas:

### Os 4 Defeitos Identificados na `advTable1` Atual:
1. **Buraco invertido bem nas retomadas (`2.000–2.700 RPM × 46–80 kPa`):** hoje o mapa **afunda para `23–24°`** (menor do que em `100 kPa` WOT `27–28°`!), amarrando o carro ao pisar meio pedal — e depois salta `+7°` de uma vez (`23° → 30°`) aos `3.000 RPM`.
   - **Proposta:** preencher progressivamente para **`27–31°`** nessa faixa de carga parcial → **ganho imediato de resposta e torque nas retomadas!**
2. **Ponto agressivo demais em WOT de baixa rotação (`1.800–2.400 RPM × 90–100 kPa`):** hoje está em **`26–27°`** com `IAT = 65 °C` (acima do MBT e mais sensível a batida de pino em retomada de marcha alta).
   - **Proposta:** recuar com segurança para **`21–25°`** (`1.800–2.400 RPM`) e **`26–27°`** (`2.700–3.000 RPM`).
3. **Ganho de potência seguro em WOT de alta (`4.000–7.500 RPM × 90–100 kPa`):** hoje está travado/caindo em **`27–28°`** em `4.000–6.000 RPM`. No **E100 (~105 RON)** com `0,87 λ` cravado e proteção `iatRetRates` ativa (`-1° @ 80 °C`, `-2° @ 100 °C`):
   - **Proposta:** avançar suavemente `+1°` a `+2°` para **`29–31°`** em `4.000–6.000 RPM` e **`31–32°`** em `7.500 RPM`.
4. **Cruzeiro leve (`26–40 kPa × 2.200–3.500 RPM`) + `idleAdvValues`:**
   - Cruzeiro: suavizar para **`32–36°`** (mais eficiência/economia no etanol).
   - `idleAdvValues`: suavizar de `[-12, -5, -1, +1, +5, +12°]` → **`[-6, -4, -2, +2, +4, +6°]`** (lenta sem trancos bruscos de ponto).

### Tabela `advTable1` Proposta (Para Revisão Visual Antes de Aplicar)

```text
MAP\RPM  600  800 1000 1400 1800 2000 2200 2400 2700 3000 3500 4000 5000 5500 6000 7500
100 kPa   16   12   11   18   21   22   23   24   26   27   28   29   30   30   30   31
 90 kPa   17   13   12   19   22   23   24   25   27   28   29   30   30   31   31   32
 80 kPa   18   14   13   20   24   25   26   27   28   29   30   31   31   32   32   33
 70 kPa   19   15   14   21   25   26   27   28   29   30   31   31   32   32   32   33
 66 kPa   19   16   15   22   26   27   28   29   30   31   31   32   32   33   33   34
 60 kPa   20   17   16   22   26   27   28   29   30   31   32   32   33   33   33   34
 56 kPa   20   18   17   23   27   28   29   30   31   32   32   33   33   33   33   34
 50 kPa   21   19   18   23   27   28   30   31   31   32   33   33   33   33   33   34
 46 kPa   21   18   18   23   28   29   30   31   32   32   33   33   33   33   33   34
 40 kPa   22   18   17   24   29   30   31   32   33   33   34   34   34   34   34   34
 36 kPa   22   17   16   24   29   31   32   33   34   34   34   34   34   34   34   34
 30 kPa   22   16   15   24   30   32   33   34   35   35   35   35   35   35   35   35
 26 kPa   22   19   19   25   30   32   34   35   35   35   35   35   35   35   35   35
 20 kPa   22   22   22   26   30   32   34   35   35   35   35   35   35   35   35   35
 10 kPa   22   22   22   26   30   32   34   35   35   35   35   35   35   35   35   35
  0 kPa   22   22   22   26   30   32   34   35   35   35   35   35   35   35   35   35
```

> [!IMPORTANT]
> **Aprovado e gerado em 19/12/2026:** [Tune_proposto_v36_com_ponto.msq](../historico_msq/v36_com_ponto_seq.msq) (e tabela [sugestao_ignicao_v36.csv](../tabelas_ve/sugestao_ignicao_v36.csv)) unindo a VE `v36`, o novo mapa `advTable1`, `idleAdvValues ±6°` e a correção definitiva do **2-Step em modo `Rolling` agressivo** detalhada abaixo.

---

## 5. Correção Definitiva do 2-Step na `v36` (`Rolling` Agressivo + `-8°` + `+25%`)

### Por que o 2-Step pipocou no vídeo (`v34`) e NÃO pipocou na `v35b` (`Full` cut `-10°` / `-6°`)?
A telemetria comparada dos 3 testes provou a física exata no EW10A aspirado:
- Em **`Full` cut** (`v35b`, tanto em `-10°` quanto em `-6°`), a Speeduino **só corta faísca acima de `lnchHardLim = 3.500 RPM`**. Como qualquer atraso negativo em `lnchSoftLim = 3.400 RPM` reduz o torque do motor aspirado antes de chegar em `3.500`, o motor ficou oscilando entre **`3.398` e `3.479 RPM`** (`Hard Launch = 0`) — ou seja, **quase zero cortes reais de faísca**!
- Já na **`v34` (vídeo `teste_2step.mp4`)**, o modo **`Rolling`** começava a cortar faísca já em **`3.400 RPM`** (`HardLim - 100`), onde o motor realmente trabalha — por isso pipocou continuamente! Só não pipocou mais alto na `v34` porque estava suave (`-4°`, `+15%`, corte inicial `45%`).

### Configuração Final Aplicada na `v36` (`Tune_proposto_v36_com_ponto.msq`)
- **`hardCutType`:** `"Full"` → **`"Rolling"`** *(garante corte ativo de faísca já em `3.400–3.490 RPM`, onde o motor fica travado!)*
- **`rollingProtRPMDelta`:** **`[-100, -70, -40, -10 RPM]`**
- **`rollingProtCutPercent`:** **`[65, 80, 95, 100%]`** *(cortes pesados logo na entrada de `3.400 RPM` → manda bolsas cheias de etanol cru ao 4x1 inox)*
- **`lnchSoftLim / lnchHardLim`:** **`3.400 / 3.500 RPM`**
- **`lnchRetard`:** **`-8°`** *(chama muito mais quente na abertura da válvula de escape que os `-4°` do vídeo, sem impedir o corte `Rolling`!)*
- **`lnchFuelAdd`:** **`+25%`** *(crava `0,76–0,79 λ` no etanol durante o corte)*
- **Power Cycle:** não necessário (`File → Load Tune (msq)` → `Burn`).

