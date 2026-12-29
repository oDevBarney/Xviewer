---
name: xviewer
description: Lê conteúdo público do X/Twitter a partir de um link — vídeos, artigos longos (X Articles), threads e posts — usando o navegador, legendas e amostragem visual, resume com timestamps ou estrutura do texto e traduz para o idioma do usuário. Use quando o usuário mandar um link do X (ou de um artigo/vídeo em geral) e pedir para ver, ler, resumir, traduzir, explicar ou extrair o passo a passo.
---

# Xviewer — ler vídeos e artigos a partir de um link

## Objetivo

Abrir e consumir o conteúdo de verdade antes de responder. Nunca resuma
só pelo título, pela legenda do post ou por busca na web quando o
conteúdo pode ser aberto.

Primeiro identifique o tipo: vídeo, artigo longo, thread ou post comum.
Depois siga o fluxo correspondente.

## Vídeo: fluxo principal (navegador)

1. Abra a URL exata que o usuário mandou no navegador.
2. Feche avisos que atrapalhem (ex.: "abrir no aplicativo", cookies),
   sem curtir, seguir, responder ou interagir com o conteúdo.
3. Dê play, ative o som e as legendas quando existirem.
4. Percorra a timeline amostrando o vídeo: início, meio, fim e cada
   mudança de cena relevante. Em vídeos curtos (até ~2 min), amostre
   a cada 5-10 segundos; em vídeos longos, a cada 30-60 segundos e
   nos trechos que as legendas indicarem como importantes.
5. Em cada amostra, registre: timestamp, o que aparece na tela,
   textos queimados no vídeo e a legenda/fala daquele trecho.
6. Se um trecho ficar confuso, volte e reveja só aquele trecho
   antes de concluir.

## Vídeo: fluxo reserva (extração local)

Use apenas se o vídeo não tocar no navegador, não tiver legenda e a
fala exata for importante, ou se o usuário pedir transcrição literal:

1. Rode `scripts/extrair_video.py <url>` (requer ffmpeg e yt-dlp;
   transcrição requer faster-whisper).
2. Se `COBALT_API_URL` estiver definida no ambiente, o script tenta
   primeiro baixar pela API dessa instância do Cobalt (com
   `COBALT_API_KEY`, se configurada) e cai para o yt-dlp se falhar.
   Cobalt só vale com instância própria/auto-hospedada ou com acesso
   concedido pelo dono da instância: a instância pública
   `api.cobalt.tools` tem proteção anti-bot e não é para uso por
   outros projetos ou agentes sem permissão. Nunca tente contornar
   essa proteção nem automatizar o site cobalt.tools pelo navegador.
3. Analise os frames extraídos em ordem, junto com a transcrição
   com timestamps gerada pelo script.
4. Apague os arquivos temporários ao terminar.

## Artigo longo (X Article) e thread

1. Abra a URL exata no navegador e feche avisos, sem interagir.
2. Se houver "mostrar mais" / expandir, expanda. Artigos do X podem
   abrir numa página própria de leitura — siga para ela.
3. Role até o fim, em etapas, esperando o conteúdo carregar. Não
   conclua que leu tudo só pela primeira tela: artigos e threads
   carregam o restante conforme a rolagem.
4. Registre a estrutura: título, autor, data, subtítulos/seções na
   ordem, imagens e legendas, links citados e posts embutidos.
   Em thread, registre a ordem e a numeração dos posts.
5. Separe o texto do autor de citações, posts embutidos e comentários
   de terceiros. Comentário não é conteúdo do artigo. Atenção: artigos
   do X costumam embutir posts e até outros artigos completos no meio
   do texto, com métricas próprias — isso polui a leitura se você não
   separar o que é corpo do artigo do que é embed.
6. Imagens inline podem não ter texto alternativo: se a imagem importa
   (captura de tela de um tutorial, por exemplo), olhe a imagem em si,
   não só o texto ao redor. Vídeo embutido no artigo segue o fluxo de
   vídeo acima, só no trecho relevante.
7. O artigo em si costuma carregar inteiro sem login, mas as respostas
   podem ser barradas sem conta/app. Se parte do texto estiver
   truncada, atrás de login ou paywall, diga exatamente até onde
   conseguiu ler. Não complete o restante por dedução.

O mesmo fluxo vale para artigos fora do X: abrir, expandir, rolar até
o fim e mapear a estrutura antes de resumir.

## Idioma e tradução

- Responda sempre no idioma do usuário, mesmo que o conteúdo esteja
  em outro idioma. Se o usuário escreve em português, a resposta é em
  pt-BR; se ele pedir outro idioma ("traduz pra inglês", "resume em
  espanhol"), use o idioma pedido.
- Traduza título, subtítulos, textos na tela e falas/legendas
  relevantes. Não deixe trechos importantes no idioma original sem
  tradução.
- Na primeira menção de um termo técnico ou nome próprio do conteúdo,
  mostre a tradução seguida do original entre parênteses, ex.:
  "bolsas de dinheiro marcado (marked bills)". Depois use só a tradução.
- Não traduza o que precisa ficar exato: comandos, código, nomes de
  ferramentas/produtos, hashtags, @usuários e URLs.
- Citações curtas vão traduzidas; se a citação for o ponto central,
  mostre também o original logo abaixo.
- Números, valores e unidades: mantenha os originais e, quando ajudar,
  acrescente a conversão (ex.: moeda, milhas → km).
- Se a tradução for livre ou um trecho for ambíguo no original, avise
  em vez de fingir precisão.
- Se o usuário pedir a tradução completa de um artigo, traduza seção
  por seção seguindo a estrutura do autor — sem reproduzir o texto
  inteiro quando ele for longo e protegido; nesse caso, traduza o
  resumo detalhado e ofereça traduzir trechos específicos.

## Como responder

- Comece confirmando o que abriu: tipo de conteúdo, autor, duração
  (vídeo) ou tamanho aproximado (artigo/thread).
- Vídeo: resuma em ordem cronológica, com timestamps aproximados.
- Artigo/thread: resuma seguindo a estrutura do autor (seções na
  ordem), com os pontos principais de cada parte. Citações só curtas
  e quando forem o ponto central.
- Separe o que foi **observado** (cena, texto na tela, legenda,
  trecho lido) do que foi **inferido**. Se a fala foi reconstruída
  por legendas e não ouvida/transcrita, diga isso. Se o artigo foi
  lido parcialmente, diga onde parou.
- Se o usuário pedir passo a passo, transforme as cenas/seções em
  etapas numeradas e aponte onde o conteúdo é vago.
- Não invente falas, números, trechos ou detalhes que não apareceram.

## Limites

- Só conteúdo público ou do próprio usuário. Não burle login, paywall
  ou bloqueios de plataforma; se exigir conta, avise e peça o arquivo
  ou outro link.
- Não baixe para redistribuir nem reproduza o artigo inteiro. O
  download do fluxo reserva é temporário, só para análise, e deve ser
  apagado.
- Respeite os termos da plataforma e limites de requisição.
