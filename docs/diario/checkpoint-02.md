# Diário agêntico — checkpoint 02

## Escopo e decisões humanas

Em 09/12/2026 a responsável aprovou o plano de preparação local. Determinou pesquisa documental para este checkpoint, validação futura com cinco participantes e teste de protótipo com pelo menos dois no checkpoint 03. Solicitou seguir o plano e deixar para depois a discussão específica sobre a identificação da ferramenta do agente. Aprovação do plano e revisão coletiva do conteúdo são etapas distintas.

## Trabalho realizado

O Codex inspecionou a árvore Git, as instruções, os artefatos do checkpoint 01, a automação e o template encontrado fora do repositório. A base local estava limpa em main, no merge 064490b associado à tag checkpoint-01. Criou a branch local feature/checkpoint-02. A validação inicial do script do checkpoint 01 informou estrutura documental OK.

Conferiu os originais e consolidou sete fichas no [discovery](../produto/discovery.md), incluindo tabelas e metodologia do Cetic.br, balanço da Febraban, estudo de usabilidade, alerta do CISC e documentação do Google. O endereço do AI Canvas redirecionou para a página da StartSe sem campos editáveis na consulta. O [conteúdo local](../produto/ai-canvas.md) está preparado para transposição.

Preparou MoSCoW, histórias e critérios, PRD v1 em revisão, atualização da hipótese e ajustes de coerência no README, Lean Canvas e instruções do repositório. Adaptou o validador, o job documental e o template de PR. A sequência de evidências, interpretação e decisão está registrada nas fichas e nas referências do PRD.

## Problemas e correções

| Observação | Tratamento |
| --- | --- |
| PR22 e comunicado apresentam percentuais diferentes. | Conferiu população, período e redação da base, incluindo a apresentação da pesquisa. A causa continua aberta e os percentuais divergentes ficaram fora da justificativa central. |
| PRD restringia um trecho a supostos familiares e abreviava a meta experimental. | Generalizou o escopo de pedidos, preservou o familiar como exemplo e alinhou a meta à hipótese. |
| Roteiro antigo previa entrevistas no checkpoint seguinte. | Identificou o roteiro como histórico e a pesquisa documental como método adotado. |
| README tinha links escapados, e instruções apontavam para endereços externos em lugar de arquivos do repositório. | Corrigiu índice, links e comandos. O template de revisão passou a existir dentro de .github. |

## Verificações e pendências

| Verificação executada em 09/12/2026 | Resultado |
| --- | --- |
| `python -B scripts/validar_entrega.py --checkpoint 01` | Estrutura documental OK na árvore atual. |
| `python -B scripts/validar_entrega.py --checkpoint 02` | Estrutura documental OK, incluindo referências locais, fichas e vínculos das histórias. |
| Controle negativo em memória no validador | Ao trocar um requisito por um ID inexistente na primeira história, foram detectadas a referência inválida e a divergência com a matriz. Os arquivos de produto ficaram intactos durante o controle. |
| `git diff --check` | Sem erros de espaços nos arquivos rastreados. O Git avisou sobre conversão LF/CRLF no Windows. |
| Leitura cruzada e estado do Git | Conferidos os seis pilares, nove RF, nove RNF, 14 histórias, 26 critérios, quatro categorias MoSCoW e sete fichas. A preparação documental foi publicada na branch `feature/checkpoint-02` e submetida à PR #3, que permanece aberta para revisão. A revisão independente, a aprovação e a integração à `main` ainda estão pendentes. A tag `checkpoint-01` continua associada ao merge anterior. |

As metas experimentais e a qualidade do produto aguardam validações futuras.

Separadamente, a coleta de respostas do formulário externo com voluntários está em andamento; as respostas e a síntese serão incorporadas em um próximo commit da PR #3. Essa atividade não é considerada concluída nesta versão.

## Revisão dos sete campos da StartSe — 09/12/2026

A responsável autorizou adequar o Canvas ao formulário e delimitou o trabalho à documentação de IA. O Codex reorganizou o [AI Canvas](../produto/ai-canvas.md), conferiu o fluxo e os indicadores contra PRD, hipótese e MoSCoW e reutilizou as evidências do discovery. Riscos, referências e registro externo ficaram após os campos copiáveis. A única mudança no validador foi a contagem de seções do Canvas, de quatro para sete.

A execução de `python -B scripts/validar_entrega.py --checkpoint 02` retornou `Checkpoint 02: estrutura documental OK.` A verificação incluiu destinos de links locais. Uma comparação adicional confirmou os sete títulos e sua ordem exata. A prova de conceito sem código e o experimento com usuários continuam como possibilidades futuras. O preenchimento e o salvamento na StartSe aguardam confirmação.

- [ ] Revisão por outro integrante

- [ ] Confirmação do preenchimento e salvamento externo do AI Canvas

- [x] CI remoto

- [ ] Merge com a main e tag checkpoint-02