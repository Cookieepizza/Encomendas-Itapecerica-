# Bot: quem comenta recebe um direct automático

**Como funciona:** a pessoa comenta **EU VOU** no post → em segundos recebe um direct de vocês com os detalhes do festival → e uma resposta pública curta aparece no comentário dela ("te mandei no direct 💌"). Isso também gera mais comentários, que o Instagram valoriza.

## As regras do Instagram (valem para qualquer bot)
- **1 direct automático por comentário**, enviado em até 7 dias depois do comentário.
- Depois disso, o bot só pode mandar outra mensagem **até 24 h depois de a pessoa responder**.
- Por isso **não dá para mandar um lembrete automático no sábado** para quem comentou na terça. O lembrete vem de duas formas: o link do direct, que coloca o evento com alerta no calendário do celular da pessoa (página `/festival/` do site), e a figurinha de contagem regressiva nos stories.
- A conta precisa ser **profissional** (empresa ou criador), o que vocês já têm.

## Caminho recomendado: ferramenta pronta (funciona hoje, sem programar)
Ferramentas oficiais parceiras da Meta fazem exatamente isso, como **ManyChat** e similares (Komently, InstantDM, ReplyRush…).
Preços pesquisados em dez/2026 (confirmem no site antes de assinar):
- **ManyChat:** plano grátis com **25 contatos por mês** (dá para testar, mas não aguenta o festival); plano pago a partir de cerca de **US$ 14/mês para 250 contatos**.
- **Alternativas** anunciam planos grátis com **500 a 1.000 directs por mês**, o que provavelmente cobre o festival sem custo.

### Passo a passo (igual em quase todas)
1. Criar a conta na ferramenta e clicar em **Conectar Instagram** (login com a conta @cookienpizza_ e permissão para mensagens).
2. No app do Instagram: **Configurações → Mensagens e respostas a stories → Controles de mensagem → Ferramentas conectadas → permitir acesso às mensagens** (o nome do menu pode variar).
3. Criar a automação **"Comentário no post"**:
   - Post: o carrossel do festival (ou "qualquer post" se quiserem usar também nos reels da semana)
   - Palavras-chave: `EU VOU`, `eu vou`, `euvou`, `vou`
   - Resposta pública (sorteada entre 3 para não parecer robô): textos abaixo
   - Direct: texto abaixo
4. **Testar:** comentar EU VOU de outra conta e ver se o direct chega.
5. Ligar a mesma automação nos posts de quarta, quinta e sexta.

## Textos

**Respostas públicas no comentário (alternar):**
```
Te mandei tudo no direct 💌🍪
```
```
Ebaaa, olha seu direct 🤩
```
```
Já tá no seu direct, te esperamos sábado 🫶🏼
```

**Direct automático:**
```
Oiii, que bom que você vem! 🤩🍪🍨

📅 Sábado, 12/12 | 13h às 17h
📍 Rua Carlos Gomes 741, loja 3, centro de Limeira

🍪 cookie (tradicional, red ou trio black) + sorvete de leite em pó + cobertura (nutella, bueno, pistache, ovomaltine ou leitinho) por R$31,50

⏰ Coloca o lembrete no seu celular (1 toque):
https://gmourocastro-stack.github.io/Cookietone-Encomendas-/festival/

Qual combinação você vai querer? Me conta! 👀
```
A pergunta no final é de propósito: se a pessoa responder, abre a janela de 24 h e vocês (ou o bot) podem conversar com ela.

## Alternativa: um bot próprio (só se quiserem não depender de ferramenta paga)
Dá para eu programar um bot que usa a API oficial do Instagram (comentário → resposta privada). Mas ele exige:
- criar um app de desenvolvedor na Meta e **passar pela revisão de permissões**, o que pode levar dias ou semanas;
- um servidor ligado 24 h para receber os avisos de comentário (de US$ 5 a 12/mês ou gratuito com limite);
- manutenção quando a Meta muda a API.

**Não fica pronto até sábado.** Para o festival, usem a ferramenta pronta. Se depois quiserem o bot próprio para usar sempre (ex.: "comenta EU QUERO" nos cookietones), eu monto.
