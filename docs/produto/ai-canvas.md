# AI Canvas — Antes de Clicar

## 1. Problema

Ao receber uma cobrança ou um pedido de dinheiro por mensagem, um adulto pode perceber algo estranho e ainda assim não saber o que conferir antes de agir. O CISC documentou falsas cobranças com aparência oficial e recomendou consultar o débito diretamente no portal do órgão. Esse achado sustenta a escolha do problema. O interesse na PWA e sua utilidade continuam em aberto.

## 2. Indicadores de sucesso

Medir quantas pessoas concluem o fluxo sem ajuda e escolhem e explicam um próximo passo adequado. Avaliar se cada sinal apontado tem apoio no texto ou na imagem, contar casos de falsa segurança ou informação inventada e acompanhar tempo de resposta e custo por análise. No experimento futuro, a meta proposta é que 4 de 5 participantes escolham e expliquem um passo adequado em pelo menos 2 de 3 cenários e que a proporção de respostas adequadas aumente em relação à etapa sem a ferramenta.

## 3. Como resolver SEM AI

Uma orientação educativa já disponível é entrar no portal oficial por um caminho independente para conferir a cobrança. Um checklist ou perguntas guiadas podem ajudar: “O que estão pedindo?” e “Onde você pode confirmar esse pedido?”. Também é possível consultar alguém de confiança, se houver alguém disponível. Essas opções oferecem um próximo passo, mas cabe à pessoa aplicar a orientação ao caso. Ainda precisamos observar quais alternativas o público usa e onde encontra dificuldade.

## 4. Como resolver COM AI

Na PWA, a pessoa envia manualmente um texto ou uma imagem. Com internet, a IA interpreta o conteúdo e, nas imagens, considera texto, elementos visuais e contexto sem exigir conferência de transcrição. A explicação descreve o pedido em linguagem simples, aponta os sinais observados, esclarece o que permanece incerto e indica como verificar a situação com base em fontes revisadas. A pessoa pode ouvir a explicação ou pedir uma segunda opinião. O benefício a avaliar é se adaptar a orientação ao caso ajuda a decidir. A análise não comprova identidade ou autenticidade.

## 5. Para quem?

O usuário principal é o adulto que tem dificuldade para avaliar cobranças e pedidos de dinheiro. Precisa compreender o pedido e escolher o próximo passo mesmo sem alguém disponível. Idade e hábito de pedir ajuda não determinam esse perfil. O usuário de apoio é o contato de confiança que aceita participar. Precisa ver apenas o caso compartilhado com ele e poder responder com uma opinião identificada, separada da análise automática.

## 6. Dados

O texto ou a imagem que a pessoa autoriza enviar servem para analisar aquele caso. Orientações de instituições identificadas e revisadas pelo POD sustentam os próximos passos. Exemplos sintéticos e critérios definidos pela equipe servem para avaliar as respostas. Os estudos do discovery fundamentam decisões de produto. Coletar apenas o necessário, manter conteúdo privado fora dos logs e definir retenção, exclusão e tratamento pelo fornecedor antes de usar dados reais. O uso padrão não inclui treinamento com mensagens dos usuários.

## 7. Ferramentas

Ferramentas prontas podem atender partes do fluxo, como interpretar texto e imagem ou ler a explicação em áudio. É possível explorar uma prova de conceito sem código com exemplos sintéticos. Antes de escolher uma ferramenta, o POD precisa verificar análise visual, privacidade, acesso por caso e custo. O MVP exige um modelo multimodal, leitura em áudio, PWA acessível pelo navegador com instalação opcional e backend com autenticação, armazenamento controlado, compartilhamento e revogação. O Codex apoia o desenvolvimento. A seleção do modelo e dos fornecedores do produto permanece aberta.

## Riscos e cuidados

Complemento do projeto aos sete campos da ferramenta.

| Risco | Controle proposto |
| --- | --- |
| Interpretação incorreta, falsa segurança ou informações inventadas | Exigir apoio para cada sinal no material recebido, explicitar partes ilegíveis e avaliar casos legítimos, ambíguos e fraudulentos. |
| Viés por linguagem ou apresentação visual | Variar os exemplos e observar se pessoas com diferentes experiências compreendem a explicação. |
| Exposição de dados | Minimizar o envio, revisar a prévia de compartilhamento e restringir o acesso ao contato verificado que aceitou participar. |
| Instruções maliciosas em texto ou imagem | Tratar o material como dado, manter links suspeitos inativos e impedir ações externas induzidas pela mensagem. |
| Serviço indisponível ou orientação desatualizada | Informar a falha e permitir nova tentativa controlada. Registrar fonte e data de revisão e sinalizar quando faltar orientação aplicável. |

## Fontes e documentos relacionados

- [Discovery documental e limitações das evidências](discovery.md) e [levantamento inicial](evidencias-iniciais.md). A EVD-06 fundamenta o exemplo de consulta independente. [Alerta original do CISC](https://www.gov.br/cisc/pt-br/alertas-de-golpes-digitais/golpistas-enviam-mensagens-no-whatsapp-se-passando-por-entidades-do-governo)
- [PRD v1 — requisitos, critérios e métricas](prd.md) e [hipótese de valor — protocolo futuro e classificação das respostas](hipotese.md).
- [MoSCoW do MVP — prioridades e justificativas](moscow.md). Áudio e segunda opinião constam na proposta de implementação e são facultativos para quem usa a aplicação.

## Registro do preenchimento externo

-  Ferramenta utilizada: <https://ai-canva.startse.com/>
- Data do preenchimento: 09/12/2026
  - Responsável pelo preenchimento: Rebeca Oliveira Assis Santos
- Link compartilhável: <https://ai-canvas.startse.com/?projectId=6b19f528bdfc080edc094fcc>