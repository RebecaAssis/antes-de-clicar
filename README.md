# Antes de Clicar

Entenda uma cobrança ou pedido de dinheiro e saiba o que verificar antes de agir.

O Antes de Clicar é uma PWA voltada a adultos com dificuldade para avaliar mensagens suspeitas. O usuário envia um texto ou uma imagem, e a aplicação explica, em linguagem simples, o que está sendo solicitado, quais sinais merecem atenção e como verificar a situação.

A análise das imagens considera tanto o texto quanto os elementos visuais e o contexto disponível.

Se desejar, o usuário pode ouvir a explicação ou solicitar uma segunda opinião a um contato de confiança. O fluxo principal funciona sem depender da participação de outra pessoa.

## Status

Checkpoint 01 — Inception: definição inicial do produto e preparação da documentação.

Proposta preparada em 16/11/2026, com revisões realizadas durante sua elaboração e pendente de aprovação coletiva do POD.

Nesta etapa, não há aplicação implementada, entrevistas realizadas, deploy ou resultados de avaliação registrados. O nome do produto é provisório, sem verificação de marca.

## POD e papéis

**Nome do POD:** Antes de Clicar — Grupo 11.

| Papel | Integrante | Responsabilidade principal |
| --- | --- | --- |
| Product Owner | Thabata Leite de Souza Munhoz | Lean Canvas, PRD, histórias e validação com usuários. |
| Tech Lead | Juan Pablo Alves Almeida | AGENTS.md, arquitetura e decisões técnicas. |
| Quality & Ops | Rebeca Oliveira Assis Santos | CI, testes, avaliações da IA, deploy e métricas. |

Todos operam agentes, participam das decisões e revisam PRs de outros integrantes. Os papéis indicam a responsabilidade pelos artefatos, sem impedir a colaboração nas demais atividades.

## Problema e público

Pessoas com pouca familiaridade digital podem ter dificuldade para avaliar cobranças e pedidos de dinheiro recebidos por mensagem. Mesmo quando desconfiam, nem sempre sabem quais informações conferir ou como confirmar a situação por um caminho confiável.

**Usuário principal:** adulto com dificuldade para avaliar essas mensagens, independentemente de já pedir ajuda ou ter alguém disponível. A idade não será utilizada como indicador de habilidade digital.

**Contato de confiança:** pessoa escolhida pelo usuário, que aceita participar e pode oferecer uma segunda opinião. Seu acesso fica restrito aos casos compartilhados com ela.

As dificuldades, os hábitos e a percepção de valor da solução ainda precisam ser investigados com o público.

## Proposta e fluxo inicial

1. O usuário cola uma mensagem ou envia uma imagem.
2. A aplicação analisa o conteúdo. Nas imagens, considera texto, elementos visuais e contexto disponível.
3. Apresenta uma explicação simples sobre o pedido, os sinais de atenção, os limites da análise e como verificar a situação antes de agir.

Após receber o resultado, o usuário pode:

- Ouvir a explicação.
- Revisar e compartilhar o caso com um contato de confiança.
- Consultar a segunda opinião quando estiver disponível.
- Encerrar ou excluir o caso.

O compartilhamento é opcional. Não é necessário aguardar uma segunda opinião para concluir o fluxo principal.

### Papel da IA

Interpretar o conteúdo enviado e explicar sua avaliação com base em trechos e elementos visuais observados.

A IA não comprova a identidade do remetente nem garante a autenticidade de uma mensagem apenas pelo texto ou pela imagem. As orientações de verificação devem seguir fontes identificadas e previamente revisadas pela equipe.

### Escopo inicial

Cobranças e pedidos de dinheiro. Os testes incluirão mensagens fraudulentas, legítimas e ambíguas.

Ficam fora do MVP: leitura automática de WhatsApp, SMS ou e-mail; monitoramento de conversas; abertura de links suspeitos; confirmação de identidade por voz; detecção de deepfakes; acesso remoto; pagamentos e transferências; e cobertura de todas as categorias de fraude.

## Plataforma

O produto será uma **PWA responsiva**, com prioridade para uso no celular.

- Acesso pelo navegador, por uma URL pública.
- Instalação opcional nos dispositivos e navegadores compatíveis.
- Funcionalidades principais disponíveis sem exigir instalação.
- Análise por IA dependente de conexão com a internet.

A instalação da PWA não significa que a análise funcione offline.

## Documentos

- \[Lean Canvas\](docs/produto/lean-canvas.md)
- \[Hipótese de valor\](docs/produto/hipotese.md)
- \[PRD v0\](docs/produto/prd.md)
- \[Evidências e fontes iniciais\](docs/produto/evidencias-iniciais.md)
- \[Instruções para agentes de desenvolvimento\](AGENTS.md)
- \[Diário agêntico do checkpoint 01\](docs/diario/checkpoint-01.md)

## Organização do repositório

| Caminho | Finalidade |
| --- | --- |
| docs/produto/ | Lean Canvas, hipótese, PRD e evidências. |
| docs/specs/ | Especificações, histórias e critérios detalhados, a evoluir a partir do checkpoint 02. |
| docs/adr/ | Decisões técnicas, justificativas e alternativas consideradas. |
| docs/diario/ | Registro das contribuições da IA e intervenções humanas por checkpoint. |
| docs/pitch/ | Material da apresentação final, PDF exportado e roteiro da demonstração. |
| architecture/ | Arquitetura como código em LikeC4, com C1/C2 no checkpoint 04. |
| prototype/ | Protótipo HTML para validação no checkpoint 03. |
| evals/ | Casos e script de avaliação da IA até o checkpoint 05. |
| src/ | Código da aplicação nas próximas etapas. |
| .github/ | Configuração de CI e template de PR. |
| scripts/ | Verificações automatizadas da entrega documental. |

Pastas reservadas para etapas futuras podem conter apenas um arquivo .gitkeep. Sua existência não representa uma entrega concluída.

## Stack proposta

As tecnologias abaixo são sugestões, ainda pendentes de aprovação do POD:

| Componente | Proposta |
| --- | --- |
| Frontend | Angular e TypeScript. |
| Backend | Node.js e TypeScript. |
| Banco de dados | PostgreSQL. |
| Análise de texto e imagens | Modelo multimodal externo, acessado pelo backend. |

Provedor de IA, versões, hospedagem, autenticação, implementação de áudio e limites de custo ainda precisam ser definidos.

As escolhas técnicas deverão ser registradas em docs/adr/ antes da implementação correspondente. O design system será escolhido após a validação do fluxo do protótipo.

## URL do produto

**URL pública:** ainda não disponível.

O planejamento prevê uma primeira versão mínima integrada e publicada no checkpoint 04 e o MVP com o fluxo principal completo no checkpoint 05.

## Regras de colaboração

- Proteger a branch main e realizar alterações por PR, com revisão de outro integrante e CI aprovado antes do merge.
- Conferir as configurações no GitHub antes de afirmar que essas proteções estão ativas.
- Manter no máximo dois PRs abertos ao mesmo tempo.
- Em aula, trabalhar em mob, com uma tela e um agente, alternando o operador a cada 15–20 minutos.
- Entre aulas, colaborar de forma assíncrona por PR.
- Seguir o ciclo: agente propõe o plano → POD aprova → agente executa → POD revisa e valida.
- Registrar contribuições da IA, erros e correções humanas no diário agêntico.
- Publicar a tag checkpoint-01 até 22h40 do encontro correspondente, após concluir a revisão da entrega.
- Confirmar o usuário GitHub do professor e adicioná-lo como colaborador.

A descrição dessas regras não comprova que as configurações e ações já foram executadas. As evidências deverão ser registradas no diário.

## Validação documental

Workflow previsto no pacote inicial: **checkpoint-docs**, com o job **validar-documentos**.

A verificação confere a presença e a estrutura dos arquivos exigidos pelo script, incluindo o preenchimento dos integrantes no README.

Ela não testa:

- O funcionamento da aplicação.
- A qualidade das respostas da IA.
- A veracidade das pesquisas.
- As configurações de proteção do GitHub.

Para executar localmente, na raiz do repositório:

`python scripts/validar_entrega.py`

No Windows, se necessário:

`py scripts/validar_entrega.py`

Os nomes dos integrantes já estão preenchidos neste README. Ainda é necessário executar a validação e conferir seu resultado, pois outros requisitos estruturais podem estar pendentes.

As verificações serão ampliadas conforme a aplicação for desenvolvida.