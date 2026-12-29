# Xviewer

Skill para agentes de IA (Antigravity, Claude Code e outros que leem
`SKILL.md`) lerem conteúdo público do X/Twitter a partir de um link —
**vídeos, artigos longos (X Articles), threads e posts** — usando o
navegador, legendas e amostragem visual, em vez de resumirem só pelo
título do post.

## Como usar no Antigravity

Opção 1 — só neste projeto: copie a pasta `.agents/` para a raiz do
seu projeto. O Antigravity descobre a skill automaticamente.

Opção 2 — em todos os projetos: copie a pasta da skill para a pasta
global de skills:

```bash
cp -R .agents/skills/xviewer ~/.gemini/config/skills/
```

Depois é só mandar o link e pedir, por exemplo:
"assiste esse vídeo e me passa o passo a passo: <url>",
"lê esse artigo e resume: <url>" ou invocar direto com
`/xviewer <url>`.

## O que a skill faz

- **Vídeo:** abre no navegador do agente, ativa legendas, percorre a
  timeline amostrando cenas e registra timestamps, textos na tela e
  falas/legendas.
- **Artigo/thread:** expande o texto, rola até o fim carregando tudo,
  mapeia a estrutura (título, seções, imagens, links) e separa o texto
  do autor de citações e comentários.
- **Resposta:** separa o que foi observado do que foi inferido e avisa
  quando a leitura foi parcial (login, paywall, truncamento).
- **Idioma:** responde e traduz para o idioma do usuário (pt-BR por
  padrão para quem escreve em português, ou o idioma que ele pedir),
  traduzindo título, textos na tela e falas, sem traduzir comandos,
  código, hashtags e nomes de ferramentas.

## Fluxo reserva de vídeo (opcional)

Se o vídeo não tocar no navegador ou a transcrição literal importar,
a skill pode rodar `scripts/extrair_video.py`, que usa yt-dlp + ffmpeg
para extrair frames/áudio e faster-whisper para transcrever:

```bash
pip install yt-dlp faster-whisper   # ffmpeg precisa estar no sistema
python .agents/skills/xviewer/scripts/extrair_video.py <url>
```

### Cobalt (opcional)

O script também sabe baixar pela API do [Cobalt](https://cobalt.tools/),
que é open source e pode ser chamado por agentes via HTTP. Para isso,
hospede sua própria instância (ou peça acesso ao dono de uma) e defina:

```bash
export COBALT_API_URL=http://localhost:9000   # sua instância
export COBALT_API_KEY=...                     # se ela exigir chave
python .agents/skills/xviewer/scripts/extrair_video.py <url>
```

Com `COBALT_API_URL` definida, o script tenta o Cobalt primeiro e cai
para o yt-dlp se falhar. Atenção: a instância pública
`api.cobalt.tools` tem proteção anti-bot e, segundo a documentação do
projeto, não deve ser usada por outros projetos/agentes sem permissão
explícita — por isso a skill não aponta para ela.

## Limites

Só conteúdo público ou próprio. Nada de burlar login/paywall, nada de
baixar para redistribuir ou reproduzir artigo inteiro: o download do
fluxo reserva é temporário e deve ser apagado após a análise. Respeite
os termos de cada plataforma.
