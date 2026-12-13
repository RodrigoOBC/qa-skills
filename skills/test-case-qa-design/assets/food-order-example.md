# Exemplo: pedir comida

## Critérios de aceite

- **CA1:** A tela de comidas abre com a lista de pratos disponíveis, sem seleção inicial.
- **CA2:** Ao clicar em um prato, o cliente vê qual prato está selecionado.
- **CA3:** Ao clicar em **Enviar** com um prato disponível selecionado, o cliente recebe a confirmação com o número do pedido e o nome do prato.
- **CA4:** Ao clicar em **Enviar** sem selecionar um prato, o cliente recebe uma orientação para escolher um prato em vez da confirmação.

## Criação

### CT-01 — Cenário: pedir comida

**Origem:** CA1, CA2 e CA3.

**Dado de teste:** lasanha disponível no cardápio.

| Passo | Resultado esperado |
| --- | --- |
| 1. Entro na tela de comidas. | A lista de pratos disponíveis inclui a lasanha. |
| 2. Clico na lasanha. | A lasanha aparece como o prato selecionado. |
| 3. Clico no botão **Enviar**. | A confirmação exibe o número do pedido e identifica a lasanha como prato escolhido. |

### CT-02 — Cenário: tentar enviar um pedido sem selecionar um prato

**Origem:** CA1 e CA4.

| Passo | Resultado esperado |
| --- | --- |
| 1. Entro na tela de comidas. | A lista de pratos disponíveis é apresentada sem seleção. |
| 2. Clico no botão **Enviar**. | Recebo uma orientação para escolher um prato. Nenhuma confirmação de pedido é exibida. |

**Pergunta em aberto — CA3:** O que deve acontecer se o prato ficar indisponível entre a seleção e o envio?

## Revisão

**Entrada:** outra suíte para os mesmos critérios. O único caso, CT-10, abre a lista e seleciona a lasanha nos passos 1 e 2. No passo 3, clica em **Enviar** e espera “Pedido realizado com sucesso”.

| Achado | Critério | CT / passo | Evidência e impacto |
| --- | --- | --- | --- |
| Cobertura parcial | CA3 | CT-10 / 3 | “Pedido realizado com sucesso” não verifica se a confirmação contém o número do pedido e o nome do prato selecionado. |
| Cobertura ausente | CA4 | Nenhum | A suíte só envia pedidos com um prato selecionado. Falta verificar a orientação e a ausência de confirmação ao enviar sem seleção. |
