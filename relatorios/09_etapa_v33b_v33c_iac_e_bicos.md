# Etapa 09 — `v33b` / `v33c`: Restauração Integral do IAC (`v32`) e Teste Individual dos 4 Bicos

**Data:** 15/12/2026 (19:12–19:31) | **Snapshots:** [`v33b_seq_lenta.msq`](../historico_msq/v33b_seq_lenta.msq) \| [`v33c_seq_iac_v32.msq`](../historico_msq/v33c_seq_iac_v32.msq) \| [`v33_semiseq_diag_iac_v32.msq`](../historico_msq/v33_semiseq_diag_iac_v32.msq) \| [`v33_seq_rodando.msq`](../historico_msq/v33_seq_rodando.msq) | **Tag:** `v33c`

## Evolução & Diagnóstico Cirúrgico
1. **`v33b` → `v33c` (Restauração do IAC 100% idêntico ao `v32`):**
   - Após testar `Stepper Open Loop` em `v33b`, todas as constantes `iac*` foram restauradas **byte a byte iguais ao `v32`** (`Stepper Closed+Open loop`, `iacCLminValue = 63`, `iacCLmaxValue = 345`, `iacOLStepVal = [90, 87, 81, 75, 72, 66, 60, 60, 60, 66]`) — decisão definitiva mantida em todas as versões seguintes.
2. **Prova dos 4 canais de injeção individuais ([`teste bicos com carro ligado.mlg`](../datalogs/v33b_v33c_iac_e_bicos/teste%20bicos%20com%20carro%20ligado.mlg)):**
   - Desconectando cada bico individualmente (do 1º lado polias ao 4º lado câmbio) com o motor em lenta: **todos os 4 cortes derrubaram o giro e dispararam a sonda de `~1,06 → 1,337 λ` instantaneamente**, confirmando os 4 canais `INJ1–INJ4` operando de forma independente e correta em Full Sequential.
3. **Observação de mistura em [`test_rua.mlg`](../datalogs/v33b_v33c_iac_e_bicos/test_rua.mlg) (5,9 min em lenta quente `91 °C`):**
   - Motor ainda estava ~10% magro na transição inicial em sequencial, motivando o incremento controlado da `v33d`.

## DataLogs desta Etapa ([`datalogs/v33b_v33c_iac_e_bicos/`](../datalogs/v33b_v33c_iac_e_bicos/))
| Arquivo | Duração | RPM Máx | `CLT` Máx | Objetivo |
| :--- | :---: | :---: | :---: | :--- |
| `testev33iatv32.mlg` | `68,9 s` | `4.339` | `84 °C` | Validação do IAC restaurado 100% `v32` |
| `teste bicos com carro ligado.mlg` | `92,9 s` | `1.229` | `83 °C` | Teste individual de desconexão dos 4 bicos (`INJ1–INJ4`) |
| `test_rua.mlg` | `355,4 s` | `1.730` | `91 °C` | Lenta quente prolongada antes do incremento de VE |
