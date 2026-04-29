# Ficha Técnica Consolidada — Citroën ZX 2.0 16V (Swap Mecânica C4 EW10A)

*Última atualização: 14/12/2026 — Referência oficial para todas as iterações de calibração Speeduino.*

---

## 1. Veículo, Peso e Transmissão
- **Carroceria:** Citroën ZX
- **Bancos / Interior:** Bancos concha + volante esportivo; caixa de grave ~15 kg (2x Zetta L8); sem outros alívios de peso.
- **Peso estimado em ordem de marcha (c/ motorista):** ~1.220–1.250 kg *(a refinar se passar em balança)*.
- **Pneus e Rodas:** **`195/50 R15`** (diâmetro externo teórico `576 mm`, circunferência `1,810 m` — ~9,7% mais curto que o conjunto original do C4 `205/55 R16`, favorecendo arrancadas e retomadas!).
- **Acionamento do 2-Step (Launch Control):** **Interruptor no pedal da embreagem** (`flatSArm = 2500 RPM`, `flatSEnable = No`, `lnchCtrlTPS = 15%` — só arma 2-Step ao pisar na embreagem abaixo de 2.500 RPM; trocas de marcha acima de 2.500 RPM não interferem).
- **Câmbio / Semi-eixos / Freios dianteiros:** Conjunto completo original do **Citroën C4 2.0 16V Flex 2010/2011** (caixa manual **PSA BE4/5**, 5 marchas).
  - Relações de referência BE4 C4 2.0: `1ª ~3,42 | 2ª ~1,86 | 3ª ~1,32 | 4ª ~0,97 | 5ª ~0,77` (diferencial curto BR ~4,29–4,53; confirmar código na carcaça se desejar Dinamômetro Virtual exato).
- **Acessórios acionados pelo motor:** Alternador + bomba de direção hidráulica. **Sem compressor de A/C no momento** (embora `airConEnable = On` na ECU, sem uso ativo).

## 2. Motor, Admissão e Escape
- **Motor:** PSA **EW10A** (1.997 cc, 4 cilindros, 16V, originário de C4 2.0 Flex 2010/11).
- **Taxa de compressão:** **10,8:1 original** (cabeçote nunca sofreu passe).
- **Arrefecimento:** Radiador e mangueiras originais do C4 2.0 (faixa de trabalho saudável `84–90 °C`, ventoinha liga em `90 °C` e desliga em `84 °C`).
- **VVT:** **Desligado no momento** (fase do comando ainda não mapeada na Speeduino — upgrade futuro excelente para torque em baixa/média).
- **Admissão / Lenta:** TBI menor a cabo (Xsara Picasso 2.0 EW10 gasolina) + motor de passo IAC original Xsara Picasso. **Atualmente sem filtro de ar** *(recomenda-se fortemente instalar filtro com captação de ar frio para proteção dos cilindros)*.
- **Escape:** Coletor 4x1 original Xsara Picasso EW10 gasolina (sem catalisador) + escape direto inox 2,5" sem abafadores.

## 3. ECU, Sensores e Atuadores
- **ECU:** Speeduino v0.4 (Firmware `Speeduino 2024.02`, **TunerStudio MS Lite 3.3.01 Free**, conexão Bluetooth `K-400` ou USB `COM3` 115200 bps).
  - *Restrições MS Lite:* sem `Compare Tune`, sem `VE Analyze Live (AutoTune)`, logging a ~15 Hz; **`Composite Logger` e `Project Properties → Lambda Display` funcionam normalmente**.
  - *Power Cycle (Manual p. 70/92):* se estiver conectado via **cabo USB**, precisa **desconectar o USB** além de desligar a chave por ~5 s (USB mantém o Mega alimentado!). Via Bluetooth, desligar a chave basta.
- **Roda Fônica / Trigger:** 60-2 no virabrequim (`TrigAng = -132°` **conferido na pistola estroboscópica**, 0 perdas rodando nos 18 logs) + **sensor de fase (CMP) Hall do comando de admissão JÁ LIGADO no chicote da Speeduino** (3 ressaltos assimétricos a cada 720°; compatível com `Poll level` enquanto VVT estiver desligado/travado).
  - *Jumpers v0.4 (Manual p. 149–151):* Crank = IDC 25 (VR1+ / D19), Cam = IDC 24 (VR2+ / D18). Para VR Crank + Hall Cam open-collector: `JP2=VR/TSC`, `JP3=Hall/Direct`, `JP4=Off`, `JP5=On` (1k pullup). **NUNCA usar `JP3=Hall/Direct` se o Hall enviar 0–12 V ativos** (usar `VR/TSC`!).
- **Sensor MAP:** Interno da placa Speeduino (`3–416 kPa`, 4 bar — `multiplyMAP = Baro`, baro local ~92 kPa).
- **Sensor IAT:** **MORTO / DESLIGADO atualmente!** *(Verificar leitura atual no painel do TS com 12 V ligado antes de rodar — travar `airDenRates` em `100%` se marcar `-40 °C` ou `>100 °C`. Resistor de bias padrão da placa v0.4 para calibrar sensor novo: **`2490 Ω`** — Manual p. 106–108.)*
- **Wideband:** Bosch LSU 4.9 a ~20 cm após o 4x1 + condicionador custom calibrado na ECU (`stoich = 8.6`, `0–5 V = 5,85–11,70 AFR` = `0,680–1,360 λ`, `includeAFR = No`). **Painel usado em Lambda (`λ`)**.
  - *Nota EGO futuro:* `egoAlgorithm = No correction` (correto durante acerto VE); limites hoje em escala gasolina (`ego_min_afr = 10.0` / `1,16 λ`, `egoMAPMax = 0`) — corrigir antes de ativar malha fechada!
- **Knock & A/C:** **Sem sensor de knock** (era `"Analog"` no pino digital 3 = lixo EEPROM → corrigido para **`"Off"`** no `v33`) e **sem compressor de A/C** (era `"On"` com `Pino solicitacao A/C = 1` travado no log → corrigido para **`"Off"`** no `v33`).
- **Injeção:** Semi-sequencial (`1+3 & 2+4`, migrando para `Sequential` mantendo `divider=2`, `Alternating`, `reqFuel=13.0`, `injAng=355°` conforme Manual p. 37–39), bicos **Bosch Green Giant 42 lb/h Volvo (`0280155968`)** a **3,5 bar base** (~45,3 lb/h / ~475 cc/min efetivos), `dutyLim` ajustado para **`85%`** no `v33` (Manual p. 40), bomba **Dinâmica GTI**.
  - *Nota técnica comprovada em log:* `injOpen = 0,9 ms` está coerente para 13,8 V, porém `brvBins`/`injBatRates` mantém **`Gbattery = 100%` mesmo quando a bateria cai para `12,6 V` na ventoinha** e apenas `112%` nos `10 V` do arranque (planejado corrigir na `v34`).
- **Marcha Lenta (IAC + Idle Advance):** Motor de passo Xsara Picasso (`Stepper Closed+Open loop`, `iacStepHome=351`, `iacMaxSteps=180`, `idleRes=3`). No `v32` tinha `Min=63 > OL=60` e `Max=345 > 180` (travando o IAC em `65` e a lenta em 900 RPM); no `CurrentTune` salvo em 15/12 ficou invertido (`Min=165 > Max=99`). Corrigido no `v33` para **`Min=30 / Max=165`**. `Idle Advance` provado em log com sinal **correto**, porém amplitude excessiva (`±12°` jogando `33–34°` a 500 RPM → proposta de `±6°` para `v34`).
- **Ignição:** Centelha perdida (`Wasted Spark`) com **bobina de Corsa** (`dwellrun = 3,0 ms`, `dwellcrank = 4,5 ms`, `dwellLim = 8,0 ms` — em conformidade com Manual p. 65 `>= dwellcrank + 3 ms`) + **velas originais EW10A** *(conferir grau térmico e ajustar gap para `0,75–0,80 mm`)*.
- **Partida a Frio:** Sem tanquinho ativo no momento (parte direto no etanol hidratado).

## 4. Sintomas Relatados & Objetivo
- **Objetivo principal:** **Rua forte e usável**, priorizando **dirigibilidade e segurança** equilibradas com ganho real de força. *(Futuro turbo a longo prazo — ignorar por ora).*
- **Sintomas atuais mapeados:**
  1. **Partida fria ruim (1ª partida do dia):** gira ~15 s engasopando até pegar; após pegar a 1ª vez, liga perfeito em todas as outras. *(Causa principal: `crankingEnrichValues` baixo demais — 130–150% para etanol puro sem tanquinho — somado ao `injBatRates` subcompensado nos 10 V do arranque e `CrankAng = 7°`).*
  2. **Queda momentânea na lenta ao ligar ventoinha** *(causada por `injBatRates` subcompensado na queda de tensão + `idleAdvValues ±12°` agressivo + `iacCLminValue = 63` acima do open-loop `60`).*
  3. **Excesso ao bombar acelerador repetidamente** *(AE `260 ms` PW Adder somando combustível em toques consecutivos).*
  4. **Zero batida de pino ouvida.**
- **Checklist de quarta-feira (antes de dar Burn e sair com o `v33`):**
  - [x] Aro das rodas confirmado: `195/50 R15` (`576 mm`).
  - [x] Acionamento do 2-Step confirmado: interruptor no pedal da embreagem.
  - [ ] Conferir temperatura de **IAT** no TunerStudio (chave ligada, motor desligado) — se estiver em `-40 °C` ou `> 100 °C`, travar `airDenRates` em `100%` ou trocar o sensor antes de rodar!
  - [ ] *(Opcional)* Conferir grau térmico e ajustar gap das velas para `0,75–0,80 mm`.
