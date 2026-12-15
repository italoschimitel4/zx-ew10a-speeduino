# Checklist & Roteiro de Teste — Citroën ZX 2.0 16V EW10A (`v33` Auditado — TunerStudio MS Lite)

> **Guia revisado conforme o Manual Oficial Speeduino (Rev. 12/12/26) e 100% adaptado ao TunerStudio MS Lite (Gratuito).**
> Todos os arquivos estão em `.\`.
>
> **ATENÇÃO — NÃO USE `File → Compare Tune`!** Esse recurso só existe no TunerStudio pago. Use sempre o fluxo **MS Lite** abaixo (`Save Tune As` → `Work Offline` para conferir → `Load Tune (msq)` para gravar).
>
> **ALERTA NO `CurrentTune.msq` (15/12 às 13:00):** o `CurrentTune.msq` do projeto foi salvo hoje com os batentes do motor de passo **invertidos** (`Min = 165 > Max = 99`). **NÃO dê Burn no `CurrentTune.msq`!** Os mapas `v33` abaixo já corrigem isso para `Min = 30 / Max = 165`.

---

## PARTE 0 — Configuração Opcional no TunerStudio MS Lite (Exibir Tudo em Lambda `λ`)

*(Funciona 100% no MS Lite e **não altera nenhum valor do mapa** — Manual Oficial p. 22–23!)*
- [ ] **Ativar visualização em Lambda (`λ`)** *(seu projeto hoje está em `AFR` no `project.properties`)*:
  - Vá em **`File → Vehicle Projects → Project Properties → Settings`**
  - Em **`Lambda Display`**, troque de `AFR (Default)` para **`Lambda`** e clique em **OK**.
  - A partir daí, tabelas e mostradores passam a exibir **`λ`** direto!

---

## PARTE 1 — Conferência Antes de Ligar o Motor (**12 V Pós-Chave LIGADO**, Motor Parado)

*(Regra do Manual p. 172: sempre leia os sensores com a **chave na posição 12 V ligada**, nunca apenas alimentado pelo cabo USB!)*

- [ ] **1. Conferir o sensor `IAT` no painel do TunerStudio (OBRIGATÓRIO!):**
  - Se marcar temperatura ambiente normal (`~18 a 35 °C`) → siga normal.
  - **Se marcar `-40 °C` (sensor aberto/morto) ou `> 100 °C` (em curto):** antes de sair para rodar, abra **`Fuel → IAT density correction`**, coloque **todos os pontos em `100%`** e dê **Burn** *(evita a ECU somar `+13%` ou tirar `-9%` de combustível falso até você instalar o IAT novo; quando trocar o sensor, o resistor de bias padrão da placa v0.4 é **`2490 Ω`** — calibra em `Tools → Calibrate Temperature Sensors → Write to Controller`)*.
- [ ] **2. Conferir sensores parados (chave ligada, motor desligado):**
  - `TPS`: **`0%`** solto e **`~100%`** pé embaixo.
  - `MAP` / `Baro`: **`~91–93 kPa`** (pressão atmosférica local).
  - `CLT`: temperatura ambiente (~20–30 °C se frio).
  - `Battery V`: **`~12,0–12,6 V`**.
  - **Interruptor da embreagem (2-Step):** confirme que ativa ao pisar no pedal e desativa ao soltar.
- [ ] **3. Salvar backup de segurança do que está HOJE dentro da ECU:**
  - Conectado à Speeduino (Bluetooth `K-400` ou USB `COM3`), vá em **`File → Save Tune As`** e salve como:
    `.\backup_antes_v33.msq`
- [ ] **4. (Opcional) Revisar visualmente o `v33` no MS Lite ANTES de gravar na ECU:**
  - Marque **`File → Work Offline`** (`Ctrl+W`) → **`File → Load Tune (msq)`** (`Ctrl+O`) → abra o `.msq` da pasta `Mapas_Propostos\` e confira visualmente as tabelas (`VE Table`, `AFR/Lambda`, `WUE`, `Rev Limiter`, `Launch Control`, `Idle Settings`, `Trigger Settings`).
  - Depois desmarque **`File → Work Offline`** para reconectar na ECU.
- [ ] **5. Velas (opcional, se tiver tempo):**
  - Conferir código/grau térmico (anotar — ideal grau 6, ex.: NGK `LFR6B`) e ajustar o **gap para `0,75–0,80 mm`**.

---

## PARTE 2 — Teste de Sincronismo Sequencial no Composite Logger (SEM Combustível/Faísca!)

*Fazer isto ANTES de acertar a VE evita retrabalho (lenta e baixa carga mudam de Semi-Sequencial para Sequencial). O `Composite Logger` funciona 100% no TunerStudio MS Lite!*

- [ ] **1. Desligar fisicamente BICOS e BOBINA:**
  - Desconecte os conectores (ou retire fusível/relé de alimentação) dos **4 bicos** e da **bobina de Corsa** para não injetar combustível nem dar faísca durante o teste de arranque.
- [ ] **2. Carregar o mapa de teste Sequencial (Fluxo MS Lite):**
  - Conectado online à Speeduino, clique em **`File → Load Tune (msq)`** (`Ctrl+O`) e selecione:
    `historico_msq/Teste_Sync_Sequencial_v33.msq`
  - Confirme o envio para a ECU (se aparecer diálogo de diferença/envio, clique em **Send Current Tune** / **Yes**) e verifique se não ficou botão **Burn** pendente.
  - Ele contém as 22 melhorias do `v33` **+ apenas os 3 itens de fase**:
    - `Missing Tooth Secondary type`: **`Poll level`**
    - `Level for 1st phase`: **`High`** *(inicial — validaremos no `.csv` se precisa inverter para `Low`)*
    - `Injector Layout`: **`Sequential`** *(mantendo `Wasted Spark`, `divider = 2`, `Alternating`, `reqFuel = 13.0` e `advTable1` 100% intactos — exatamente conforme o Manual p. 37!)*
- [ ] **3. POWER CYCLE REAL OBRIGATÓRIO (ARMADILHA DO USB — Manual p. 70 e 92!):**
  - **Desligue a chave da ignição** **E**, **se estiver usando o cabo USB**, **DESCONECTE O CABO USB do notebook!**
  - *(Motivo do Manual: o cabo USB continua alimentando o Arduino Mega mesmo com a chave desligada — sem desconectar o USB, `Sequential`, `Poll level`, `knock_mode`, `airConEnable` e os limites do IAC **NÃO** reiniciam! Se estiver só via Bluetooth `K-400`, basta desligar a chave.)*
  - Aguarde **~5 segundos** (LEDs da placa apagados / TS *Offline*), reconecte o USB (se for o caso) e religue a chave.
- [ ] **4. Capturar o Composite Logger (`.csv`):**
  - No TunerStudio MS Lite, abra a aba **`Diagnostics & High Speed Loggers`**.
  - Em **`Logger Type`**, selecione **`Composite Logger`**.
  - Marque **`Capture to log file`** e salve como:
    `datalogs/composite_ew10a.csv`
  - Clique em **`Start`**, dê **partida no motor de arranque por ~3 a 5 segundos contínuos** (com bicos e bobina ainda desligados!) e clique em **`Stop`**.
- [ ] **5. Conferir e me enviar o `composite_ew10a.csv`:**
  - Anote se o indicador **Sync** ficou verde (`Full Sync`) sem `Sync Loss`, e me envie o `composite_ew10a.csv`.
  - **Conferir se não aparecer sinal de fase (verde/cam) no gráfico — Hardware Speeduino v0.4 (Manual p. 149–151):**
    - Na placa v0.4: **Crank = IDC pino 25 (VR1+ / D19)**; **Cam = IDC pino 24 (VR2+ / D18)**.
    - Jumpers típicos para Crank VR (60-2) + Cam Hall aterramento (open-collector): **`JP2 = VR/TSC`**, **`JP3 = Hall/Direct`**, **`JP4 = Off`**, **`JP5 = On`** *(pull-up 1k para +5V)*.
    - **ALERTA DE HARDWARE (Manual p. 150):** **NUNCA** mude `JP3` para `Hall/Direct` antes de confirmar com multímetro que o fio de sinal do sensor Hall não manda **12 V ativos**! Se mandar 0–12 V ativos, `JP3` deve ficar em **`VR/TSC`** (via condicionador) para não queimar o pino do Arduino Mega!
  - **Detalhe rápido para anotar:** quando conferiu o ponto `-132°` na pistola estroboscópica, a garra estava no cilindro do **lado da correia dentada** ou do **lado do volante/câmbio**? *(Na PSA o Cilindro 1 de fábrica é o do volante — junto com a ordem física `INJ1→Cil1, INJ2→Cil3, INJ3→Cil4, INJ4→Cil2` da Fig. 17 p. 28, validamos a fase 100%!)*

---

## PARTE 3 — Decisão: Rodar no Plano A (Sequencial) ou Plano B (Semi-Sequencial)

- **Plano A — Se o `composite_ew10a.csv` deu `Full Sync` limpo (`Sync Loss = 0`) e validamos `High`/`Low` + ordem dos 4 bicos (`1-3-4-2`):**
  1. Se eu indicar no `.csv` que sua placa inverte o sinal, altere apenas **`Level for 1st phase`** para **`Low`** → **Burn** → **Power Cycle REAL** (chave OFF + tirar USB se conectado).
  2. *(Nota técnica: como a ignição continua em `Wasted Spark`, o motor liga mesmo se `High`/`Low` estiver invertido em 360° — por isso validamos no `.csv` primeiro para injetar na fase certa!)*
  3. Reconecte **bicos e bobina**, salve como `.\zx-v33-seq.msq` (`File → Save Tune As`) e siga para a **PARTE 4** já rodando em **Sequencial**!
- **Plano B — Se não aparecer sinal de fase (jumper/fio pendente) ou preferir deixar Sequencial para outra hora:**
  1. Conectado à Speeduino, clique em **`File → Load Tune (msq)`** (`Ctrl+O`) e carregue:
     `historico_msq/Tune_proposto_v33.msq` (**Semi-Sequencial**).
  2. Confirme o envio (**Burn**) + **Power Cycle REAL** (chave OFF + desconectar cabo USB se conectado, aguardar ~5 s).
  3. Reconecte **bicos e bobina**, salve como `.\zx-v33.msq` (`File → Save Tune As`) e siga normalmente para a **PARTE 4**!

*(Lembrete obrigatório antes de rodar: se o `IAT` estava em `-40 °C` ou `>100 °C` na Parte 1, confirme novamente que `Fuel → IAT density correction` está tudo em **`100%`** com Burn — pois carregar um `.msq` novo restaura a curva original!)*

---

## PARTE 4 — Roteiro dos Logs `.mlg` para Gravar (Na Rua — 10 a 15 min)

*(No MS Lite, o log grava a ~15 Hz em `.mlg` dentro de `datalogs/` — **não precisa converter para `.csv`**!)*

### Log 1 (Opcional, mas muito útil) — Partida a Frio (`partida_v33.mlg`)
- [ ] Com motor frio e bicos/bobina reconectados, clique em **`Data Logging → Start Logging`** **ANTES de girar a chave**.
- [ ] Dê a partida normalmente até pegar e deixe gravar por mais **30 segundos em lenta**. Pare o log.

### Log 2 (Principal) — Rodagem Quente (`teste_v33.mlg`)
> **Aguarde o motor aquecer até `CLT entre 84 °C e 90 °C`** antes de iniciar as faixas de carga (`WUE = 100%` e corte `7.500 RPM` liberado).

- [ ] **Faixa A — Marcha Lenta (`600–1.000 RPM`, `30–40 kPa`):**
  - Carro parado em ponto morto por **30 a 60 segundos**, sem encostar no acelerador, pegando **1 ciclo da ventoinha ligando e desligando** *(vai validar nossos novos batentes do IAC `30–165`!)*.
- [ ] **Faixa B — Cruzeiro Constante (`25–55 kPa`):**
  - Em rua/estrada plana, mantenha o **pé paradinho por ~15 segundos** (sem bombar) em cada giro:
    - `2.000 RPM` | `2.500 RPM` | `3.000 RPM` *(prioridade)* | `3.500 RPM` *(prioridade)* | `4.000 RPM` *(em 2ª ou 3ª marcha)*
- [ ] **Faixa C — Carga Média / Subida Leve (`60–80 kPa`):**
  - Em 2ª ou 3ª marcha (subida leve), acelere progressivo com **meio pedal** de **`2.000` até `~5.000 RPM`**.
- [ ] **Faixa D — Plena Carga / WOT (`~90 kPa`, pé embaixo `TPS 100%`):**
  - Em local reto e seguro, faça **2 puxadas limpas**:
    1. **2ª marcha:** pé embaixo constante de **`2.000` até `7.200–7.500 RPM`**.
    2. **3ª marcha** *(se houver espaço seguro)*: pé embaixo constante de **`2.500` até `7.000–7.500 RPM`** *(gera o triplo de amostras limpas e permite calcular o Dinamômetro Virtual com precisão!)*.
- [ ] **Faixa E — Teste do 2-Step (`3.500 RPM`):**
  - Carro parado, motor quente (`84–90 °C`), em **lenta (`< 2.500 RPM`)**.
  - Pise na **embreagem** e pise firme no acelerador por **1,5 a 2 segundos** (1 ou 2 toques curtos — **nunca segure mais de 3 segundos seguidos**).
- [ ] **Finalizar:** clique em **`Data Logging → Stop`**.

---

## PARTE 5 — Cola de Segurança em Lambda (`λ`) no Painel

| Situação | Alvo Ideal (`λ`) | Esperado no `v33` |
| :--- | :---: | :---: |
| **Marcha Lenta** (`600–1.000 RPM`) | **`0,98 – 1,00 λ`** | `0,96 – 1,01 λ` *(pode variar um pouco na 1ª rodada em Sequencial)* |
| **Cruzeiro Constante** (`25–55 kPa`) | **`1,00 λ`** | `0,98 – 1,03 λ` |
| **Carga Média / Subida** (`60–80 kPa`) | **`0,91 – 0,96 λ`** | Enriquecendo conforme o MAP sobe |
| **WOT (`4.000–7.500 RPM`)** | **`0,85 – 0,88 λ`** *(alvo `0,87 λ`)* | `0,85 – 0,89 λ` |
| **WOT (`2.400–3.000 RPM`)** | **`0,87 λ`** | **`0,90 – 0,92 λ`** *(seguro; fecharemos em `0,87 λ` na `v34`)* |

- **Regra de segurança:** em pé embaixo (`WOT`), se a sonda ficar **acima de `0,95 λ` constante** por mais de meio segundo (fora do instante imediato após sair de cut-off), **tire o pé** e salve o log.
- **No 2-Step (`3.500 RPM`):** **ignore a leitura "pobre" na sonda** — cortar faísca manda oxigênio livre para o escape (100% normal!).
