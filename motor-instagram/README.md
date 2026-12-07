# Motor de conteúdo da @cookienpizza_ (Cookietones)

> **Comece por `analise/relatorio-instagram.md`**: é o raio-x dos 72 posts de 02/11 a 07/12/2026,
> com o que funciona, o que não funciona e as recomendações. As instruções do projeto
> (`instrucoes-projeto.md`) já foram ajustadas a esse estilo e a esses dados.

Adaptação, para a Cookietones, do "motor de conteúdo no Claude" mostrado no vídeo
(@brusantanna.ai). No vídeo ela descreve 6 rotinas. Aqui está cada uma, já pronta
para o seu negócio:

| # | O que ela faz no vídeo | Como fica na Cookietones | Arquivo |
|---|---|---|---|
| 1 | Todo dia às 8h30 o Claude abre vendas e anúncios e conta quanto vendeu ontem, como foram os anúncios e cruza com o que ela postou | Relatório da manhã: você registra os pedidos do WhatsApp na planilha e o Claude cruza com os posts | `rotinas.md` → Rotina 1 · `registro-diario.csv` |
| 2 | Pauta que ela não procura: banco com 180 ideias tirado das aulas dela + pesquisa do que está bombando no nicho, em vários países | Banco de ideias pronto (100 ideias) + prompt de pesquisa de tendências em confeitaria/cookies | `banco-de-ideias.md` · Rotina 2 |
| 3 | Se um reel vai mal, compara os 3 primeiros segundos com os que deram certo, troca a abertura e monta uma versão nova para teste | Prompt "reel flopou" com 10 aberturas testadas para cookie | Rotina 3 |
| 4 | Com o vídeo pronto, adapta a legenda para Instagram, TikTok, YouTube e Threads e agenda tudo | Prompt de legenda multiplataforma no tom da marca | Rotina 4 |
| 5 | Toda quarta escreve a newsletter, monta os stories, e quando alguém responde a enquete devolve a lista de quem chamar no direct | Quarta = abertura da pré-venda: stories + enquete + mensagem da lista de transmissão do WhatsApp + lista de quem chamar no direct | Rotina 5 |
| 6 | Ela aprova tudo; nada sai sem o OK dela | Regra fixa nas instruções do projeto | `instrucoes-projeto.md` |

## Como ligar o motor (15 minutos, sem código)

1. No claude.ai, crie um **Projeto** chamado `Motor Cookietones`.
2. Em **Instruções do projeto**, cole todo o conteúdo de `instrucoes-projeto.md`.
3. Em **Arquivos do projeto**, suba: `banco-de-ideias.md`, `rotinas.md` e `registro-diario.csv`.
4. A partir daí, cada rotina é só abrir uma conversa no projeto e colar o prompt dela
   (estão em `rotinas.md`). Ex.: toda manhã, cole a Rotina 1 com os números de ontem.
5. Para agendar os posts, use o **Meta Business Suite** (gratuito, agenda Instagram e
   Facebook) e o agendador do próprio TikTok/YouTube. O Claude entrega texto, roteiro e
   legenda; quem publica é você, depois de aprovar.

### O que o vídeo não mostra (e vale saber)

- O vídeo termina com "comenta MOTOR que eu te mando o link": é chamada para o produto
  dela, então ele não ensina a configuração. O que está aqui foi montado a partir do
  que ela descreve.
- Para o Claude **abrir sozinho** plataforma de vendas e gerenciador de anúncios, é
  preciso conectar essas contas ao Claude (conectores). Seus pedidos chegam pelo
  WhatsApp, que não tem esse acesso, por isso a Rotina 1 usa a planilha
  `registro-diario.csv` (1 minuto por dia preenchendo).
- O Claude não publica no Instagram por conta própria; o agendamento é feito por você.
- Para repetir a análise do perfil (Rotina 3 com números reais), exporte os dados do
  Instagram Insights ou peça ao Claude Code para coletar os posts públicos de novo.

## Rotina semanal sugerida (casada com a pré-venda)

| Dia | Rotina | Tempo seu |
|---|---|---|
| Todo dia, 8h30 | Rotina 1: relatório da manhã | 2 min |
| Segunda | Rotina 2: escolher 4 ideias da semana + pesquisa de tendências | 10 min |
| Segunda/terça | Gravar os vídeos da semana (roteiros vêm da Rotina 2) | — |
| Terça | Rotina 4: legendas e agendamento | 10 min |
| **Quarta** | **Rotina 5: abre a pré-venda** (stories, enquete, transmissão, directs) | 15 min |
| Quinta/sexta | Rotina 3 em qualquer reel abaixo da média | 5 min |
| Sexta | Último dia de pedidos: story de urgência (Rotina 5, bloco "fechamento") | 5 min |
