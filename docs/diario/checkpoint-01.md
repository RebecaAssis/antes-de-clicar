# Diário agêntico — checkpoint 01

**Data:** 16/11/2026.\
**POD:** Antes de Clicar — Grupo 11.\
**Status:** checkpoint 01 consolidado e integrado à `main` por meio da PR #1, aprovada por dois integrantes e mesclada em 17/11/2026. Commit de merge: `064490ba05de8f290ec1502c8e10b9d5ec0d0b51`. A confirmação da proteção da branch `main` e do acesso do professor permanece pendente.

## Contexto e decisões de produto

Após explorar alternativas, a responsável pelo projeto escolheu desenvolver o **Antes de Clicar**, voltado a adultos com dificuldade para avaliar mensagens suspeitas.

Durante a revisão, foram definidas as seguintes orientações:

- O MVP será uma **PWA**, acessível pelo navegador e instalável nos ambientes compatíveis.
- A instalação será opcional e a análise por IA exigirá conexão com a internet.
- O escopo inicial será **cobranças e pedidos de dinheiro**.
- O usuário enviará manualmente texto ou imagem.
- A análise das imagens considerará **texto, elementos visuais e contexto disponível**, sem se limitar à extração de texto.
- O resultado explicará os sinais de atenção, os limites da análise e como verificar a situação.
- A leitura em áudio será opcional.
- O contato de confiança oferecerá uma **segunda opinião opcional**. O fluxo principal não dependerá de sua participação.

Essas definições foram expressas na conversa. Sua consolidação nos arquivos e aprovação coletiva pelo POD ainda precisam ser registradas.

## Contribuição do assistente

Na preparação inicial, o assistente consultou a apresentação, pesquisou evidências documentais e preparou:

- README e estrutura inicial de pastas.
- Lean Canvas, hipótese de valor e PRD v0.
- AGENTS.md v0.
- Diário inicial, roteiro de entrega e template de PR.
- Workflow do GitHub Actions e script de validação estrutural dos documentos.

Durante a revisão, o assistente:

- Reformulou o público-alvo e o fluxo para permitir uso independente de familiares.
- Ajustou a proposta para PWA e análise de imagens.
- Simplificou requisitos, critérios de aceite, métricas e explicações.
- Revisou Lean Canvas, hipótese de valor, AGENTS.md e README.
- Explicou o funcionamento das avaliações da IA, do GitHub Actions e da execução do script Python.
- Conferiu o script apresentado e constatou que ele já não exigia o arquivo `COMECE_AQUI.md`.
- Forneceu uma versão do script com comentários e mensagens mais claros, preservando as verificações.
- Orientou os próximos passos de revisão, PR, CI, merge e tag.

O assistente não implementou a aplicação, não realizou entrevistas ou testes com usuários e não executou procedimentos no GitHub.

## Erros e correções identificados

| Problema identificado | Intervenção humana e correção |
| --- | --- |
| O público foi limitado a pessoas que já pedem ajuda a familiares. | A responsável esclareceu que o produto deve atender quem não sabe avaliar a situação, inclusive sem alguém disponível para ajudar. O público foi reformulado. |
| O compartilhamento parecia obrigatório. | O contato de confiança passou a ser descrito como uma segunda opinião opcional, separada do fluxo principal. |
| O fluxo exigia conferir texto extraído do print. | A responsável solicitou análise da imagem como um todo. Foram revisados o fluxo e as propostas de RF02 e CA02. |
| A plataforma estava descrita apenas como aplicação web responsiva. | A responsável definiu PWA, com instalação opcional e análise dependente de internet. |
| Fluxos, métricas e explicações estavam confusos. | A responsável pediu simplificação. Os textos foram reorganizados e as tabelas foram corrigidas. |
| O experimento exigia cinco duplas de usuários e contatos. | Foi proposto testar o uso independente com cinco usuários e avaliar o compartilhamento separadamente. O experimento ainda depende de aprovação do POD. |
| Uma reformulação ampla não correspondeu ao formato desejado. | A responsável preferiu manter a estrutura anterior e revisar os documentos por partes. |
| Dados sobre canais de golpes divergiram entre um comunicado do Cetic.br e a tabela detalhada. | A divergência foi apontada sem atribuir uma causa não comprovada. O registro em `evidencias-iniciais.md` ainda deverá ser conferido pelo POD. |
| O roteiro de entrega poderia ser interpretado como obrigatório. | Foi esclarecido que `COMECE_AQUI.md` era um guia sugerido pelo assistente. Sua retirada foi encaminhada, incluindo a remoção do link no README. |
| Foi levantada a possibilidade de o script exigir o roteiro. | Ao conferir o código fornecido, constatou-se que `COMECE_AQUI.md` já não estava na lista de arquivos obrigatórios. Um link para ele ainda causaria erro caso o arquivo fosse excluído. |
| A branch sugerida poderia ser confundida com exigência do professor. | Foi esclarecido que `entrega/checkpoint-01` era uma sugestão. A responsável aceitou `feature/checkpoint-01` como nome para organizar as alterações documentais. A tag da entrega permanece `checkpoint-01`. |

## Organização da entrega

**Tag da entrega:** `checkpoint-01`, associada ao commit de merge `064490ba05de8f290ec1502c8e10b9d5ec0d0b51`.

O workflow apresentado inicialmente contém uma regra de `push` para `entrega/checkpoint-01`. Essa configuração deverá ser alinhada à branch escolhida, caso se queira executar a validação a cada envio de commits para ela. A regra de validação dos PRs destinados à `main` já consta no YAML apresentado.

O nome da branch é uma escolha de organização do grupo, não uma exigência do professor.

## Propostas ainda não ratificadas pelo POD

- Stack Angular, Node.js e PostgreSQL.
- Meta de pelo menos quatro dos cinco participantes escolherem um passo adequado em pelo menos dois dos três cenários.
- Procedimento de comparação do desempenho com e sem a ferramenta.
- Meta de análise em até 20 segundos em 95% das execuções do conjunto de teste.
- Autenticação e convite do contato de confiança.
- Retenção e exclusão de dados.
- Provedor de IA e implementação do áudio.
- Dispositivos e navegadores prioritários para teste.
- Modelo de receita, preço e limites de uso.

Esses pontos são propostas de trabalho, não resultados de validação nem decisões coletivas já confirmadas.

## Revisão humana e evidências de execução

A responsável revisou criticamente as propostas do assistente e solicitou as correções registradas neste diário. Essa participação não substitui a revisão de outro integrante no PR.

| Campo | Registro |
| --- | --- |
| Papéis informados no README | Product Owner: Thabata Leite de Souza Munhoz. Tech Lead: Juan Pablo Alves Almeida. Quality & Ops: Rebeca Oliveira Assis Santos. |
| Operador e participantes do mob | A registrar. Os papéis informados não comprovam participação em uma sessão de mob. |
| Documentos revisados na conversa | PRD, Lean Canvas, hipótese de valor, diário agêntico, AGENTS.md e README. |
| Documentos efetivamente atualizados no repositório | Documentos consolidados na branch `feature/checkpoint-01` e integrados à `main` pela PR #1 em 17/11/2026. |
| Execução local do script | A responsável informou que executou o script de validação na própria máquina. |
| Comando utilizado e resultado | A execução local foi informada pela responsável; o workflow de CI da PR #1 concluiu com sucesso. |
| Decisões aprovadas ou rejeitadas coletivamente pelo POD | A registrar, com justificativas. |
| Branch `feature/checkpoint-01` | Branch utilizada para abrir a PR #1. |
| PR e revisão de outro integrante | PR #1 aprovada por dois integrantes e mesclada em 17/11/2026. |
| Execução de CI | Workflow da PR #1 concluído com sucesso. |
| Proteção da `main` e acesso do professor | Permanecem pendentes de confirmação. |
| Commit da entrega | Merge commit: `064490ba05de8f290ec1502c8e10b9d5ec0d0b51`. |
| Tag `checkpoint-01` | Associada ao merge commit `064490ba05de8f290ec1502c8e10b9d5ec0d0b51`. |

## Pendências para concluir o checkpoint

- [x] Confirmar que as versões revisadas estão salvas nos arquivos do projeto.
- [x] Conferir a consistência entre público, escopo, análise de imagens e compartilhamento opcional.
- [x] Confirmar a retirada do roteiro de entrega e de seu link no README, conforme a decisão tomada.
- [x] Alinhar a configuração do workflow à branch escolhida.
- [x] Registrar a validação documental e corrigir eventuais falhas.
- [x] Revisar os documentos e as propostas com o POD.
- [x] Enviar as alterações, abrir a PR #1 e obter aprovação de dois integrantes.
- [x] Conferir o CI e integrar a PR #1 à `main`.
- [x] Registrar a tag `checkpoint-01` associada ao merge commit.
- [ ] Confirmar a proteção da branch `main`.
- [ ] Confirmar o acesso do professor ao repositório.
- [x] Completar o diário com as evidências efetivamente obtidas.

A validação estrutural dos documentos não comprova o funcionamento da aplicação, a qualidade das respostas da IA ou a execução das configurações no GitHub. Não registrar como concluídos procedimentos apenas planejados.