# Pipeline de Automação — Conteúdo Digital (IA & Produtividade)

Objetivo: gerar e publicar conteúdo **sozinho**, todos os dias, e vender o pack de prompts.
Cada etapa abaixo é "tudo automático" depois de configurada uma vez.

---

## Visão geral do fluxo

```
[1] IDEIA      → escolhe o tema do dia (banco de ideias / tendências)
      ↓
[2] ROTEIRO    → IA (API do Claude/GPT) escreve gancho + narração + legendas
      ↓
[3] NARRAÇÃO   → Text-to-Speech transforma o roteiro em áudio (voz)
      ↓
[4] AVATAR/VÍDEO → avatar fala + b-roll + legendas queimadas (9:16)
      ↓
[5] EDIÇÃO     → junta áudio + vídeo + legenda + capa (ffmpeg)
      ↓
[6] PUBLICAÇÃO → sobe automático no TikTok / Reels / Shorts com legenda + link
      ↓
[7] VENDA      → link na bio → página do pack → checkout (Hotmart/Kiwify)
```

---

## Quem orquestra: 2 caminhos

### Caminho A — GitHub Actions (recomendado: grátis e 100% auto)
Um repositório no GitHub roda um **cron** (ex: todo dia às 9h) que executa o script do pipeline. Não precisa de servidor, não precisa de você no meio. É o caminho mais barato e confiável para "ligar e esquecer".

- Onde mora: GitHub (repositório privado).
- O que dispara: `.github/workflows/publish.yml` com `schedule: cron`.
- Custo: GitHub Actions é gratuito para uso pessoal nessa escala.

### Caminho B — n8n (visual, bom se você quer ver/editar o fluxo)
O n8n (que você já usa) é ótimo como painel visual: cada caixinha é uma etapa. Use se preferir arrastar-e-soltar e plugar muitos serviços. Dá pra disparar por **Schedule Trigger** e chamar as mesmas APIs.

> Recomendação: comece pelo **GitHub Actions** (mais simples de manter rodando sozinho) e use o n8n se quiser um painel visual ou integrar com outros apps.

---

## Ferramentas por etapa (com opções grátis e pagas)

| Etapa | Opção gratuita / barata | Opção premium |
|---|---|---|
| Roteiro | API do Claude ou OpenAI (centavos por vídeo) | — |
| Narração (TTS) | `edge-tts` (grátis, vozes PT-BR) | ElevenLabs (voz mais natural) |
| Avatar | Imagem fixa + animação simples; HeyGen (free tier) | Higgsfield / HeyGen / D-ID pago |
| Vídeo/edição | `ffmpeg` + `moviepy` (grátis) | Motion, CapCut API |
| Legendas | Whisper (grátis) gera legenda do áudio | — |
| Publicação | API oficial: TikTok Content Posting, YouTube Data API, Instagram Graph API | Buffer / Metricool (agendador) |
| Venda/checkout | Hotmart / Kiwify (grátis, cobram % da venda) | — |

> Importante (honestidade): a **publicação automática** exige **conectar suas contas** uma vez (tokens/credenciais das plataformas). TikTok e Instagram exigem conta de criador/empresa e aprovação de app. Isso é configuração única; depois roda sozinho.

---

## O que está pronto neste pacote

1. **Produto pra vender:** `Pack-40-Prompts-IA-Produtividade.pdf`
2. **Roteiro do vídeo #1** + banco de 5 próximos vídeos: `roteiro-video-01.md`
3. **Repositório inicial do pipeline** (pasta `pipeline-repo/`):
   - `gerar_conteudo.py` — gera roteiro (IA) → narração (TTS) → monta vídeo (ffmpeg)
   - `.github/workflows/publish.yml` — agenda diária via GitHub Actions
   - `requirements.txt` e `README.md` com o passo a passo
4. **Capa/cover do vídeo** (arte): `capa-video-01.png`

---

## Passo a passo para ligar a automação

1. Crie um repositório **privado** no GitHub e suba a pasta `pipeline-repo/`.
2. Em *Settings → Secrets and variables → Actions*, cadastre as chaves:
   `ANTHROPIC_API_KEY` (ou `OPENAI_API_KEY`), e depois os tokens de publicação
   (`TIKTOK_TOKEN`, `YOUTUBE_TOKEN`, `IG_TOKEN`) quando for plugar cada rede.
3. Rode o workflow manualmente uma vez (*Actions → Run workflow*) para testar a geração.
4. Crie a página de venda do pack na **Hotmart/Kiwify**, suba o PDF e pegue o link.
5. Coloque o link na bio das redes. O script já insere a chamada "link na bio" na legenda.
6. Deixe o `cron` ligado: a partir daí ele gera e publica um vídeo por dia sozinho.

---

## Etapas que exigem você (uma vez só)

- Aprovar/conectar contas de publicação (TikTok/IG exigem app aprovado).
- Cadastrar as chaves de API.
- Criar a página de checkout e definir preço.

Depois disso, o ciclo roteiro → narração → vídeo → publicação roda no automático.
```
```
