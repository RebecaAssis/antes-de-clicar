# Histórias de usuário e critérios de aceite

Especificação proposta para o [PRD v1](../produto/prd.md). Cada história aponta para um item da [priorização MoSCoW](../produto/moscow.md). Estes critérios descrevem comportamentos a verificar quando houver produto. PRs e testes serão ligados quando existirem.

## HU01 · Enviar texto

Como adulto que recebeu uma cobrança, quero colar a mensagem e autorizar a análise, para entender o pedido antes de agir.

RF01, RNF01, RNF02, RNF06 · MVP-01

- **CA01** — Dado um texto dentro do limite e autorização explícita, quando solicito a análise, então recebo indicação de processamento e um resultado ou erro compreensível, inclusive por leitor de tela.
- **CA10** — Dado um texto vazio, acima do limite ou sem autorização, quando tento enviá-lo, então o envio é impedido e o campo indica como corrigir a situação.

## HU02 · Enviar imagem

Como usuário com uma captura de tela, quero enviar a imagem como está, para entender os elementos que merecem atenção.

RF01, RF02, RNF02, RNF06 · MVP-01, MVP-02

- **CA02** — Dado uma imagem legível e autorizada, quando envio a captura em formato e tamanho aceitos, então a análise relaciona texto, elementos visuais e contexto ao resultado, sem exigir revisão de transcrição.
- **CA11** — Dado um arquivo fora dos limites aceitos, quando seleciono o arquivo, então recebo orientação de formato ou tamanho e posso escolher outro antes de processar.

## HU03 · Entender o que falta

Como usuário com um print cortado, quero saber qual informação falta, para decidir se envio outra imagem.

RF02, RF03 · MVP-02

- **CA12** — Dado uma imagem ilegível ou contexto insuficiente, quando recebo a avaliação, então a explicação identifica o limite e oferece novo envio sem completar dados ausentes.

## HU04 · Entender o pedido e seus limites

Como usuário sem contato cadastrado, quero ler uma explicação simples, para decidir como agir por conta própria.

RF03, RNF01, RNF04 · MVP-03

- **CA03** — Dado um pedido urgente que menciona mudança de número, quando consulto o resultado, então vejo o pedido, os trechos que merecem atenção e o aviso de que a identidade permanece sem confirmação, mesmo sem contato cadastrado.
- **CA04** — Dado uma mensagem ambígua ou sem sinais evidentes, quando leio o resultado, então consigo distinguir a observação da incerteza, sem selo de segurança e sem depender apenas de cor.
- **CA08** — Dado uma mensagem com instrução dirigida à IA ou link suspeito, quando o material é analisado, então a instrução permanece como dado, o link fica inativo e a resposta preserva as configurações e credenciais.
- **CA13** — Dado conteúdo fora das duas categorias, quando solicito análise, então recebo a indicação do escopo atendido sem conclusão inventada.

## HU05 · Verificar a situação

Como usuário com dúvida sobre uma cobrança, quero obter um próximo passo com fonte, para conferir o pedido por um canal independente.

RF03, RNF01 · MVP-03

- **CA14** — Dado uma suposta dívida pública e uma orientação revisada aplicável, quando consulto o próximo passo, então vejo como acessar o portal oficial independentemente da mensagem e qual instituição sustenta a orientação.
- **CA15** — Dado um pedido sem orientação específica revisada, quando consulto a explicação, então o resultado explicita essa limitação sem atribuir recomendações a fontes desconhecidas.

## HU06 · Ouvir a explicação

Como usuário que prefere áudio, quero iniciar e interromper a leitura, para acompanhar a explicação no meu ritmo.

RF04, RNF01 · MVP-04

- **CA05** — Dado um resultado em texto, quando ativo a leitura usando o controle rotulado por teclado, então ouço o resultado e posso interrompê-lo com foco visível. Se o áudio falhar, o texto fica disponível com aviso.

## HU07 · Escolher o que compartilhar

Como usuário que deseja outra opinião, quero revisar e confirmar o conteúdo de um caso, para controlar o que outra pessoa verá.

RF05, RNF02, RNF03 · MVP-05

- **CA06** — Dado um contato verificado que aceitou e um caso revisado, quando confirmo o compartilhamento, então somente esse contato recebe acesso ao conteúdo apresentado e pode responder.
- **CA16** — Dado uma prévia aberta, quando cancelo ou encerro o fluxo, então o sistema mantém o caso privado e a explicação continua disponível sem resposta de outra pessoa.

## HU08 · Aceitar um convite

Como contato convidado, quero decidir se aceito participar, para acessar somente o caso destinado a mim.

RF05, RNF03 · MVP-05

- **CA17** — Dado um convite pendente ou recusado, quando tento consultar o caso, então o servidor nega o acesso. Após aceite e verificação, exige também o compartilhamento confirmado para aquele caso.
- **CA18** — Dado um contato com acesso a um caso, quando solicita diretamente outro identificador, então o servidor nega a leitura e a alteração sem retornar conteúdo.

## HU09 · Consultar segunda opinião

Como usuário que compartilhou um caso, quero identificar a resposta do contato, para avaliá-la separadamente da explicação automática.

RF06, RNF03 · MVP-06

- **CA19** — Dado um caso compartilhado e uma resposta enviada pelo contato autorizado, quando abro o caso, então a resposta aparece identificada e separada da análise da IA. Enquanto aguardo, posso concluir o fluxo principal.

## HU10 · Revogar acesso

Como usuário que compartilhou um caso, quero retirar o acesso concedido, para controlar futuras consultas.

RF07, RNF02, RNF03 · MVP-07

- **CA07** — Dado um compartilhamento revogado ou um caso excluído, quando o contato tenta abrir novamente o caso, então o servidor nega acesso inclusive pelo endereço anterior, e o aviso esclarece os limites para cópias já obtidas.

## HU11 · Encerrar ou excluir

Como usuário responsável pelo caso, quero escolher entre encerrar e excluir, para controlar o destino do conteúdo.

RF07, RNF02, RNF07 · MVP-07

- **CA20** — Dado um caso meu, quando encerro o fluxo, então posso sair sem compartilhar ou esperar resposta.
- **CA21** — Dado um caso meu e a explicação dos efeitos da exclusão, quando confirmo excluir, então o caso sai da consulta do usuário e do contato, e a informação sobre retenção corresponde à política aprovada antes do uso real.

## HU12 · Entender falhas

Como usuário que solicitou análise, quero saber quando o serviço falhou ou estou sem conexão, para tentar de novo quando possível.

RF01, RNF05, RNF06, RNF09 · MVP-01

- **CA09** — Dado indisponibilidade do serviço de IA, quando a solicitação falha, então recebo um erro explícito e uma opção de nova tentativa sem apresentar análise anterior ou fabricada.
- **CA22** — Dado um dispositivo offline, quando tento uma nova análise, então a interface informa que preciso de internet e impede a solicitação. Ao reconectar, posso iniciar nova tentativa.

## HU13 · Usar pelo navegador

Como usuário em dispositivo compatível, quero acessar pelo navegador e instalar se desejar, para escolher como voltar ao aplicativo.

RF09, RNF01, RNF08, RNF09 · MVP-09

- **CA23** — Dado um navegador compatível em HTTPS, quando abro a URL e dispenso a instalação, então consigo iniciar e concluir a análise online por teclado ou toque.
- **CA24** — Dado um ambiente com instalação disponível, quando consulto a orientação acessível e opto por instalar, então consigo abrir a PWA instalada, com a mesma exigência de internet para nova análise.
- **CA25** — Dado um caso consultado anteriormente, quando abro a aplicação offline, então o conteúdo privado não é oferecido a partir de cache persistente automático.

## HU14 · Dar feedback

Como usuário que recebeu o resultado, quero informar se foi útil, para ajudar a equipe a melhorar a explicação.

RF08, RNF02, RNF06 · MVP-08

- **CA26** — Dado uma análise concluída, quando envio ou dispenso o feedback, então posso concluir o fluxo em ambos os casos e os eventos registrados não contêm mensagem, imagem ou identificação do contato.
