# Priorização MoSCoW do MVP

Proposta para revisão pelo POD. Must have reúne os compromissos obrigatórios da versão. Should have indica algo importante e negociável. Could have reserva opções dependentes de capacidade. Won’t have this time identifica exclusões desta versão. A prioridade descreve a implementação. Cada usuário decide se instala a PWA, ouve o resultado ou pede outra opinião.

| ID e funcionalidade | Prioridade | Justificativa | Requisitos e histórias | Apoio |
| --- | --- | --- | --- | --- |
| MVP-01 · Entrada manual e falhas de envio | Must have | É a entrada do fluxo e requer autorização, limites e conexão. | RF01 · HU01, HU02, HU12 | EVD-04 |
| MVP-02 · Interpretação de imagem e contexto insuficiente | Must have | Uma transcrição isolada perde sinais visuais. Explicitar partes ilegíveis evita invenções. | RF02 · HU02, HU03 | EVD-05, EVD-06 |
| MVP-03 · Pedido, sinais, limites e como verificar | Must have | A decisão depende de uma explicação fundamentada e de orientação revisada. | RF03 · HU04, HU05 | EVD-05, EVD-06 |
| MVP-04 · Leitura em áudio com alternativa textual | Must have | Compromisso de acessibilidade do PRD. Utilidade do áudio ainda será avaliada. | RF04 · HU06 | Hipótese |
| MVP-05 · Convite, aceite e compartilhamento confirmado | Must have | Acesso por caso depende de autorização e revisão da prévia. | RF05 · HU07, HU08 | Decisão de escopo |
| MVP-06 · Segunda opinião identificada | Must have | Quem opta por compartilhar precisa distinguir a resposta humana da automática. | RF06 · HU09 | Decisão de escopo |
| MVP-07 · Encerramento, exclusão e revogação | Must have | O usuário controla o caso e os acessos futuros. | RF07 · HU10, HU11 | Decisão de privacidade |
| MVP-08 · Feedback facultativo e eventos mínimos | Should have | Ajuda a investigar utilidade após o lançamento, com coleta mínima. | RF08 · HU14 | Hipótese |
| MVP-09 · Navegador e instalação facultativa | Must have | Acesso independente de instalação preserva o fluxo escolhido. | RF09 · HU13 | Decisão de plataforma |
| MVP-10 · Leitura automática de conversas, abertura de links, pagamentos, deepfakes e outras categorias | Won’t have this time | Estão fora do recorte de privacidade e segurança aprovado para o trabalho. | Limites do PRD e RNF04. Sem história de implementação. | Decisão de escopo |

**Could have.** Nenhuma funcionalidade adicional foi selecionada para essa faixa. A equipe pode preservá-la vazia sem inventar uma demanda.

**Capacidade.** Convite verificado, autorização por caso, resposta separada e revogação exigem trabalho conjunto. Se houver restrição, implementar primeiro o fluxo independente e depois o compartilhamento completo é uma opção de sequência. Retirar a segunda opinião da versão exigiria deliberação do POD. Os RNF transversais e critérios aplicáveis estão em cada [história](../specs/historias-usuario.md) e no [PRD](prd.md). Os números EVD remetem ao [discovery](discovery.md).
