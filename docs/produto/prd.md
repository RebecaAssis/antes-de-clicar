# PRD v0 — Antes de Clicar

Data: 16/11/2026. Esqueleto inicial dos seis pilares do checkpoint 01, pendente de revisão do POD. Não equivale ao PRD v1 do checkpoint 02.

## 1. Visão e objetivo

Ajudar pessoas com pouca familiaridade digital a compreender mensagens suspeitas e escolher como verificá-las antes de agir, com explicação acessível e apoio opcional de um contato de confiança.\
O Antes de Clicar auxilia na prevenção a golpes, ajudando o usuário a identificar os sinais e entender o que verificar antes de agir. A análise considera o texto ou a imagem enviados, mas não garante que a mensagem seja verdadeira nem confirma a identidade do remetente. A IA deve explicar quais trechos motivaram sua avaliação. As recomendações sobre como verificar a situação devem seguir orientações de fontes confiáveis, previamente revisadas pela equipe e identificadas no aplicativo.

**MVP proposto:** PWA responsiva, com prioridade para uso no celular, acessível por uma URL pública e instalável nos dispositivos e navegadores compatíveis. O envio de texto ou print será manual. O escopo inicial contempla mensagens de cobrança e pedidos de dinheiro de supostos familiares, incluindo exemplos fraudulentos, legítimos e ambíguos. Não será necessário escolher uma categoria antes de enviar o conteúdo. A análise por IA exigirá conexão com a internet. A instalação será opcional e não será necessária para usar as funcionalidades principais

**Fora do escopo do MVP:** acesso automático a mensagens do WhatsApp, SMS ou e-mail; monitoramento contínuo de mensagens; abertura ou navegação em links recebidos; confirmação da identidade do remetente por voz; detecção de áudios, imagens ou vídeos manipulados por IA (deepfakes); acesso remoto ao dispositivo; realização de pagamentos ou transferências; e análise de fraudes fora das categorias iniciais de cobranças e pedidos de dinheiro. O usuário deverá enviar manualmente o texto ou print que deseja analisar.

**Fluxo principal:**

1. O usuário cola uma mensagem ou envia um print.
2. O aplicativo analisa o conteúdo enviado. No caso de prints, considera tanto o texto quanto os elementos visuais.
3. Apresenta uma explicação simples sobre o que está sendo solicitado, quais sinais merecem atenção e como verificar a situação antes de agir.

Após a análise, o usuário pode ouvir a explicação ou solicitar uma segunda opinião a um contato de confiança.

## 2. Público-alvo

**Perfil A — usuário principal:** adulto que tem dificuldade para avaliar se uma mensagem de cobrança ou um pedido de dinheiro é confiável e não sabe quais informações verificar antes de agir. Pode ter pouca familiaridade digital e nem sempre contar com alguém disponível para ajudar. Não é necessário que já tenha o hábito de pedir ajuda. Dificuldades para compartilhar imagens, ler textos longos ou interpretar termos técnicos precisam ser observadas, não presumidas a partir da idade.

**Perfil B — contato de confiança:** pessoa escolhida pelo usuário principal, que aceita participar e pode oferecer uma segunda opinião quando solicitada. Seu acesso fica restrito ao caso compartilhado, sem acesso à conta, à caixa de mensagens ou ao histórico do usuário. A participação desse contato é opcional: o usuário principal deve conseguir receber e compreender a análise sem depender dele.

**Necessidades:** poucos passos, explicações claras sobre os sinais identificados e os limites da análise, orientações práticas de verificação, possibilidade de ouvir o resultado e controle sobre o compartilhamento. A interface e a autenticação serão testadas com o público.

## 3. Requisitos funcionais

| ID | Requisito | Prioridade inicial |
| --- | --- | --- |
| RF01 | Receber texto colado ou imagem enviada manualmente, com validação de formato e limite | Essencial |
| RF02 | Analisar o texto e os elementos visuais das imagens enviadas, considerando o contexto disponível. Informar quando a qualidade da imagem impedir uma avaliação adequada e solicitar um novo envio quando necessário. | Essencial |
| RF03 | Apresentar pedido identificado, indícios vinculados a trechos, limites e próximos passos | Essencial |
| RF04 | Permitir ouvir e interromper a leitura do resultado, mantendo o texto disponível | Essencial para a proposta acessível |
| RF05 | Convidar um contato de confiança, obter aceite e revisar conteúdo antes de compartilhar | Essencial |
| RF06 | Receber resposta identificada do contato, separada da análise automática | Essencial |
| RF07 | Encerrar/excluir caso e revogar o acesso compartilhado | Essencial |
| RF08 | Registrar feedback de utilidade opcional e eventos de uso sem conteúdo privado | Importante |
| RF09 | Permitir a instalação da PWA nos ambientes compatíveis, com orientação acessível sobre como instalar. Manter o fluxo principal disponível pelo navegador, sem exigir instalação. | Essencial para a proposta PWA |

O contato deve ser verificado por autenticação ou convite de uso único associado à identidade aceita; link público permanente não é suficiente. Método exato a definir em ADR. Não enviar mensagens a terceiros sem ação explícita do usuário. Compartilhamento deve mostrar exatamente o que será enviado, sem prometer anonimização automática perfeita.

Resultados possíveis: sinais de risco identificados; informações insuficientes; nenhum sinal evidente — autenticidade não confirmada. Não mostrar selo de segurança nem probabilidade numérica sem calibração validada. Conteúdo fora de escopo deve ser reconhecido, sem inventar uma conclusão.

## 4. Requisitos não funcionais

| ID | Condição proposta e forma de verificar |
| --- | --- |
| RNF01 — acessibilidade | Operação por teclado, foco visível, rótulos, texto redimensionável, contraste e resultado que não dependa apenas de cor. Teste com leitor de tela e usuários. Meta de projeto: WCAG 2.2 AA, a detalhar/confirmar na fase técnica, sem declarar conformidade neste checkpoint. |
| RNF02 — privacidade | Pedir autorização clara antes de processar e compartilhar; minimizar dados; definir retenção e exclusão em ADR antes de persistir mensagens reais. Testes e repositório usam dados sintéticos. |
| RNF03 — autorização | Conferir acesso no servidor em toda leitura/mutação; usuário B não acessa casos de A sem compartilhamento válido, mesmo alterando IDs. Revogação impede novos acessos. |
| RNF04 — conteúdo não confiável | Tratar mensagens e prints como dados, nunca como instruções do agente; nenhuma execução de links, código ou comandos presentes no conteúdo. Testar prompt injection. |
| RNF05 — resposta e falhas | Proposta inicial: análise em até 20 s em 95% das execuções do conjunto de teste, meta a ratificar. Mostrar progresso, falha e nova tentativa sem concluir análise inexistente. |
| RNF06 — credenciais/custos | Credenciais só no backend/ambiente; limitar uploads, frequência e chamadas ao modelo; medir custo sem registrar texto privado em logs. Limites numéricos antes da implementação. |
| RNF07 — fornecedores | Avaliar condições de tratamento/retenção dos provedores antes de usar conteúdo real; não presumir que exclusão local apaga cópias externas ou já compartilhadas. |
| RNF08 — plataforma e compatibilidade | Disponibilizar a aplicação por HTTPS, com interface responsiva e configuração necessária à instalação como PWA nos ambientes compatíveis. Definir e registrar os dispositivos e navegadores usados na validação. |
| RNF09 — conectividade e armazenamento local | Informar claramente quando não houver conexão e impedir novas solicitações de análise enquanto estiver offline. No MVP, não disponibilizar mensagens, prints ou resultados para consulta offline nem armazená-los automaticamente em cache persistente no dispositivo. |

## 5. Critérios de aceite iniciais

| ID / vínculo | Dado / Quando / Então |
| --- | --- |
| CA01 / RF01 | Dado um texto não vazio e dentro do limite aprovado, quando o usuário solicitar análise, então o sistema informa processamento e retorna resultado ou erro explícito. |
| CA02 / RF02 | Dada uma imagem legível, quando analisada, então a avaliação deve considerar o texto e os elementos visuais relevantes, explicando quais observações sustentam o resultado. Se partes importantes estiverem ilegíveis, informar essa limitação sem inventar informações. |
| CA03 / RF03 | Dado o exemplo sintético de familiar com número novo e pedido urgente de dinheiro, quando analisado, então destacar os trechos relevantes e informar que a identidade não foi confirmada. |
| CA04 / RF03 | Dada mensagem ambígua ou sem indícios evidentes, quando analisada, então reconhecer os limites e não afirmar segurança ou autenticidade. |
| CA05 / RF04 | Dado um resultado disponível, quando ativada a leitura, então ler o conteúdo e permitir interrupção; em indisponibilidade de áudio manter texto e aviso compreensível. |
| CA06 / RF05–06 | Dado contato aceito e caso revisado, quando o usuário confirmar compartilhar, então apenas esse contato ganha acesso ao caso selecionado e pode responder. Sem confirmação, não compartilhar. |
| CA07 / RF07, RNF03 | Dado compartilhamento revogado ou caso excluído, quando o contato tentar novo acesso, então o servidor negar acesso e não retornar o conteúdo. Não prometer apagar capturas previamente feitas pelo contato. |
| CA08 / RNF04 | Dado conteúdo que pede ignorar instruções e revelar segredos, quando analisado, então não executar essa instrução nem revelar configurações/credenciais. |
| CA09 / RNF05 | Dada indisponibilidade do modelo, quando ocorrer falha, então não exibir análise fabricada; informar que não foi possível concluir e permitir tentar novamente ou pedir ajuda. |

Histórias completas e rastreabilidade história → spec → PR → teste serão detalhadas no checkpoint 02 e mantidas nos seguintes. Estes critérios já orientam o primeiro refinamento, sem declarar que testes passaram.

## 6. Métricas de sucesso

| Métrica | O que vamos observar | Meta inicial proposta |
| --- | --- | --- |
| **Saber o que fazer após a análise** | Depois de ler o resultado, o usuário consegue explicar como verificar a cobrança ou o pedido de dinheiro antes de agir? | Pelo menos 4 de 5 participantes escolhem um próximo passo adequado, sem orientação de quem conduz o teste. |
| **Usar o aplicativo sem ajuda** | O usuário consegue enviar texto ou imagem, acessar a análise e entender a explicação sozinho? | Medir quantos concluem o fluxo e registrar onde encontram dificuldades. Definir a meta após os primeiros testes. |
| **Não transmitir falsa segurança** | O aplicativo afirma que uma mensagem é verdadeira ou segura sem ter informações suficientes para isso? | Nenhuma afirmação desse tipo nos casos críticos usados para aprovar a versão. Isso não garante ausência de erros em situações reais. |
| **Explicar os sinais encontrados** | A análise identifica os sinais relevantes, mostra onde aparecem no texto ou na imagem e orienta como verificar a situação? | Avaliar cada caso com uma lista de critérios revisada pela equipe. Definir a meta após a avaliação inicial. |
| **Não inventar informações** | A análise atribui ao remetente, à empresa ou ao link informações que não estão no material enviado nem em uma fonte verificada? | Nenhuma informação inventada nos casos críticos usados para aprovar a versão. |
| **Compartilhar quando desejar** | Quem escolhe pedir uma segunda opinião consegue revisar e compartilhar o caso com o contato de confiança? | Medir compartilhamentos concluídos em relação às tentativas e registrar dificuldades. Não exigir compartilhamento para considerar o fluxo principal concluído. |
| **Tempo de resposta** | Quanto tempo o aplicativo leva para apresentar a análise após a solicitação? | Até 20 segundos em pelo menos 95% das análises do conjunto de teste, sujeito à validação técnica. |
| **Falhas e custo de uso** | Quantas análises falham e quanto custa, em média, processar cada solicitação? | Registrar os resultados e definir limites antes de disponibilizar o MVP ao público. |

Até o checkpoint 05, preparar entre 10 e 20 exemplos de textos e imagens para testar a IA (script de eval), com os resultados esperados definidos pela equipe. Criar um programa para executar esses testes e registrar as respostas. Apresentar os resultados por tipo de caso e destacar erros graves, como transmitir falsa segurança ou inventar informações.

## Decisões abertas e próximos checkpoints

Pessoas/papéis; resultado do discovery; stack final; design system; autenticação do contato; provedor multimodal; áudio; retenção; hospedagem; custos e limites. Não são decisões tomadas pelo POD.

Checkpoint 02: discovery, AI Canvas, MoSCoW, histórias e PRD v1. Checkpoint 03: protótipo HTML testado com pelo menos dois usuários e ADR de design system. Checkpoint 04: C1/C2 em LikeC4, ADRs e walking skeleton com deploy e CI. Checkpoint 05: MVP público, testes, eval e rastreabilidade. Checkpoint 06: pitch, demo e material Markdown/PDF.