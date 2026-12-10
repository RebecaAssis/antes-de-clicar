# Lean Canvas — Antes de Clicar

Versão 0 — 16/11/2026. Hipóteses iniciais para revisão do POD. Ainda não houve validação de mercado.

## 1. Problema

1. Pessoas com pouca familiaridade digital podem ter dificuldade para avaliar mensagens de cobrança e pedidos de dinheiro.
2. Mesmo quando desconfiam, nem sempre sabem quais informações conferir ou como verificar a situação por um caminho confiável.
3. Nem sempre existe alguém disponível para ajudar, o que pode levar a decisões tomadas sem orientação suficiente.

**Alternativas existentes:** consultar canais oficiais, pesquisar na internet, pedir ajuda a conhecidos, usar assistentes de IA ou ferramentas de proteção digital.

O [discovery documental do checkpoint 02](discovery.md) identifica alternativas disponíveis. A investigação futura com usuários deverá identificar quais dessas alternativas já são utilizadas e quais dificuldades permanecem.

## 2. Segmentos de clientes

**Usuário principal:** adulto com dificuldade para avaliar a confiabilidade de cobranças e pedidos de dinheiro recebidos por mensagem. Pode ter pouca familiaridade digital e não saber o que verificar antes de agir. Não precisa ter o hábito de pedir ajuda nem possuir um contato disponível.

**Usuário de apoio:** contato de confiança escolhido pelo usuário principal, que aceita participar e pode oferecer uma segunda opinião quando solicitado. Sua participação é opcional.

**Primeiros participantes para validação:** pessoas da rede de conhecidos do POD que apresentem essas dificuldades. Os testes do fluxo principal deverão incluir pessoas sem auxílio de um contato de confiança. O compartilhamento será avaliado separadamente, com participantes que desejem utilizar esse recurso.

A idade não será utilizada como sinônimo de pouca habilidade digital.

**Possíveis pagantes:** o próprio usuário ou alguém interessado em oferecer o serviço a uma pessoa próxima. A disposição para pagar ainda precisa ser investigada.

## 3. Proposta única de valor

> Entenda uma cobrança ou pedido de dinheiro e saiba o que verificar antes de agir, com explicações simples por texto ou áudio.

O aplicativo oferece orientação mesmo quando não há alguém disponível para ajudar. Se desejar, o usuário pode solicitar uma segunda opinião a um contato de confiança.

## 4. Solução

PWA acessível pelo navegador do celular ou computador, com instalação opcional nos ambientes compatíveis.

O usuário cola uma mensagem ou envia um print. A aplicação:

- Analisa o conteúdo enviado, considerando texto e elementos visuais no caso das imagens.
- Explica o que está sendo solicitado e quais sinais merecem atenção.
- Mostra quais trechos ou elementos da imagem sustentam a avaliação.
- Informa o que não foi possível confirmar.
- Orienta como verificar a situação, com recomendações de fontes confiáveis revisadas pela equipe.
- Permite ouvir a explicação.
- Oferece compartilhamento opcional com um contato de confiança, mediante revisão e confirmação do usuário.

**Escopo inicial:** cobranças e pedidos de dinheiro, incluindo mensagens fraudulentas, legítimas e ambíguas.

A análise exige internet. O aplicativo não confirma a identidade do remetente nem garante a autenticidade de uma mensagem apenas pelo texto ou pela imagem.

**Papel da IA:** interpretar diferentes formas de apresentar uma cobrança ou pedido de dinheiro e transformar essa avaliação em uma explicação acessível. A qualidade será verificada com exemplos de teste e critérios definidos pela equipe.

## 5. Canais

**Para validação:** convites individuais a pessoas com o perfil do público e testes acompanhados, presenciais ou remotos.

**Para aquisição futura:** investigar indicações entre conhecidos, conteúdos educativos sobre segurança digital e parcerias com iniciativas de inclusão digital.

O acesso inicial poderá ocorrer por um link, sem exigir instalação. Nenhuma parceria está firmada.

## 6. Fontes de receita

**Hipótese inicial:** oferecer uma versão básica gratuita e uma opção paga com benefícios ainda a definir após entrevistas e testes.

Investigar se existe interesse em contratação individual ou familiar, sem tornar a presença de um familiar obrigatória para usar o produto.

Preço, limites de uso e disposição para pagar permanecem em aberto. O MVP acadêmico não terá cobrança nem publicidade direcionada com base nas mensagens enviadas.

## 7. Estrutura de custos

- Processamento de textos e imagens pela IA.
- Recurso de leitura em áudio, conforme a tecnologia escolhida.
- Hospedagem da aplicação e do backend.
- Banco de dados e armazenamento de imagens e casos, conforme a política de retenção.
- Autenticação e recursos de compartilhamento.
- Monitoramento de falhas, desempenho e consumo.
- Revisão das orientações e manutenção dos casos de teste.
- Desenvolvimento, manutenção e suporte.

O POD deverá medir o custo por análise e definir limites de uso. Ainda não há orçamento aprovado.

## 8. Métricas-chave

| Métrica | O que queremos descobrir |
| --- | --- |
| **Próximo passo adequado** | Após a análise, o usuário sabe como verificar a situação antes de agir? |
| **Uso sem ajuda** | Consegue enviar o conteúdo e compreender o resultado sem orientação de outra pessoa? |
| **Qualidade da análise** | A IA identifica sinais relevantes no texto ou na imagem e explica sua avaliação com base no conteúdo? |
| **Falsa segurança e informações inventadas** | A IA afirma que algo é seguro sem comprovação ou apresenta informações sem suporte? |
| **Compartilhamento opcional** | Quem deseja uma segunda opinião consegue compartilhar o caso e consultar a resposta? |
| **Desempenho e custo** | Quanto tempo a análise demora, quantas solicitações falham e qual é o custo por análise? |

As metas e formas de medição serão detalhadas no PRD e no documento de hipótese. Não há resultados de testes neste momento.

A ausência de compartilhamento não será tratada como falha: o usuário pode concluir sua avaliação sem pedir uma segunda opinião.

## 9. Vantagem difícil de copiar

Ainda não demonstrada.

Possíveis vantagens a construir ao longo do tempo:

- Conhecimento das dificuldades do público, obtido em testes contínuos.
- Conjunto de casos de avaliação em português, com textos, imagens e critérios revisados.
- Experiência acessível cuja utilidade seja demonstrada com usuários reais.
- Relações de confiança com comunidades e iniciativas de inclusão digital.

O uso de IA e o compartilhamento com contatos, isoladamente, não constituem uma vantagem difícil de copiar. Mensagens privadas não serão reutilizadas para treinamento ou criação de bases sem autorização apropriada.

## Riscos de negócio a investigar

- Frequência com que o público enfrenta esse problema.
- Facilidade para copiar mensagens ou enviar prints.
- Capacidade de compreender a análise e agir sem ajuda.
- Percepção de valor diante de alternativas existentes.
- Confiança excessiva na resposta da IA.
- Disposição para enviar conteúdos que podem conter dados pessoais.
- Interesse em pagar e viabilidade dos custos de operação.
- Utilidade do contato de confiança e disponibilidade para responder, quando esse recurso for utilizado.
