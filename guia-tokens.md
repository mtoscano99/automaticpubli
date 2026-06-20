# Guia de tokens — ligar a publicação automática

Você só precisa fazer isto **uma vez**. Depois é só colar cada valor em
**GitHub → seu repositório → Settings → Secrets and variables → Actions → New repository secret**.

> Dica: comece pelo **YouTube** (mais fácil e sem aprovação de app). TikTok e Instagram
> exigem cadastro de app e aprovação — pode levar alguns dias.

---

## 0. ANTHROPIC_API_KEY (gera o roteiro) — obrigatório

1. Acesse https://console.anthropic.com → **API Keys** → **Create Key**.
2. Copie a chave (começa com `sk-ant-...`).
3. Crie o secret: **`ANTHROPIC_API_KEY`** = sua chave.

(Se preferir OpenAI: pegue em https://platform.openai.com/api-keys e ajuste o `gerar_conteudo.py`.)

---

## 1. YouTube Shorts (YouTube Data API v3)

Precisa de 3 secrets: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.

1. Acesse https://console.cloud.google.com → crie um projeto.
2. **APIs e serviços → Biblioteca** → ative **YouTube Data API v3**.
3. **Tela de consentimento OAuth** → tipo *Externo* → preencha o básico → adicione seu e-mail em "usuários de teste".
4. **Credenciais → Criar credenciais → ID do cliente OAuth → App para computador**.
   - Copie o **Client ID** (`YT_CLIENT_ID`) e **Client Secret** (`YT_CLIENT_SECRET`).
5. Gerar o **refresh token** (uma vez), rodando localmente no seu PC:
   ```bash
   pip install google-auth-oauthlib
   ```
   ```python
   from google_auth_oauthlib.flow import InstalledAppFlow
   flow = InstalledAppFlow.from_client_config(
       {"installed":{"client_id":"SEU_CLIENT_ID","client_secret":"SEU_CLIENT_SECRET",
        "auth_uri":"https://accounts.google.com/o/oauth2/auth",
        "token_uri":"https://oauth2.googleapis.com/token",
        "redirect_uris":["http://localhost"]}},
       scopes=["https://www.googleapis.com/auth/youtube.upload"])
   creds = flow.run_local_server(port=0)
   print("YT_REFRESH_TOKEN =", creds.refresh_token)
   ```
   - Faça login com a conta do canal. Copie o valor impresso → secret **`YT_REFRESH_TOKEN`**.

✅ Com esses 3 secrets, o YouTube já publica sozinho.

---

## 2. TikTok (Content Posting API)

Precisa de 1 secret: `TIKTOK_ACCESS_TOKEN`. (Exige app aprovado — parte mais burocrática.)

1. Acesse https://developers.tiktok.com → **Manage apps → Create app**.
2. Adicione o produto **Content Posting API** e solicite o escopo `video.publish`.
   - Enquanto o app não é aprovado, ele funciona só com contas de teste/sandbox.
3. Configure o login (OAuth) e gere o **access token** do usuário da sua conta de criador.
4. Crie o secret **`TIKTOK_ACCESS_TOKEN`** = o access token.

> Observação: a TikTok exige conta **de criador/empresa** e revisão do app antes de
> postar em produção. O `publicar.py` envia o vídeo; a publicação final segue as regras do app.

---

## 3. Instagram Reels (Instagram Graph API)

Precisa de 3 secrets: `IG_USER_ID`, `IG_ACCESS_TOKEN`, `VIDEO_PUBLIC_URL`.

1. A conta do Instagram precisa ser **Profissional (Criador/Empresa)** e estar **vinculada a uma Página do Facebook**.
2. Acesse https://developers.facebook.com → **Create App** (tipo *Business*).
3. Adicione **Instagram Graph API** e gere um **access token** com as permissões
   `instagram_content_publish`, `instagram_basic`, `pages_show_list`.
4. Pegue o **IG User ID** (ID da conta profissional) via Graph API Explorer.
5. Crie os secrets:
   - **`IG_USER_ID`** = id da conta
   - **`IG_ACCESS_TOKEN`** = token (gere um de longa duração, ~60 dias)
   - **`VIDEO_PUBLIC_URL`** = URL pública do vídeo (o IG não aceita upload direto).

> Como gerar a URL pública: o jeito mais simples é o workflow publicar o vídeo como
> **release/asset do próprio GitHub** e usar esse link. Posso adaptar o `publicar.py`
> para fazer isso automaticamente, se quiser.

---

## Resumo dos secrets

| Secret | Para quê | Obrigatório |
|---|---|---|
| `ANTHROPIC_API_KEY` | gerar roteiro | Sim |
| `YT_CLIENT_ID` / `YT_CLIENT_SECRET` / `YT_REFRESH_TOKEN` | YouTube Shorts | Para YouTube |
| `TIKTOK_ACCESS_TOKEN` | TikTok | Para TikTok |
| `IG_USER_ID` / `IG_ACCESS_TOKEN` / `VIDEO_PUBLIC_URL` | Instagram Reels | Para Instagram |

Cadastrou os secrets de uma rede → ela passa a publicar sozinha no próximo ciclo.
Não cadastrou → o `publicar.py` simplesmente pula aquela rede, sem erro.
