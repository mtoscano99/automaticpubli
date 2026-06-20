# Pipeline automático de conteúdo — IA & Produtividade

Gera 1 vídeo curto por dia **sozinho** (roteiro → narração → vídeo) e prepara
para publicar nas redes. Roda de graça no **GitHub Actions**.

## O que cada arquivo faz
- `gerar_conteudo.py` — escolhe o tema, gera roteiro com IA, narra (TTS grátis) e monta o vídeo 9:16.
- `.github/workflows/publish.yml` — agenda diária (cron) que roda tudo no GitHub.
- `requirements.txt` — dependências Python.

## Como ligar (uma vez só)
1. Crie um repositório **privado** no GitHub e suba estes arquivos.
2. Em **Settings → Secrets and variables → Actions → New repository secret**, crie:
   - `ANTHROPIC_API_KEY` — sua chave da API do Claude (gera o roteiro). 
     (Pode trocar por `OPENAI_API_KEY` ajustando `gerar_conteudo.py`.)
3. Vá em **Actions**, selecione o workflow e clique **Run workflow** para testar.
   O vídeo aparece em *Artifacts → video-do-dia*.
4. Deixe o cron ligado: a partir daí ele gera 1 vídeo por dia automaticamente.

## Publicação automática (próximo passo)
A publicação exige conectar suas contas **uma vez** (tokens):
- **YouTube Shorts**: YouTube Data API v3 (OAuth).
- **TikTok**: Content Posting API (exige conta de criador + app aprovado).
- **Instagram Reels**: Instagram Graph API (conta profissional + app Meta).

Crie um `publicar.py` que lê `saida/post.json` e envia o vídeo via API de cada
rede, e descomente a etapa "Publicar" no workflow. Alternativa sem código:
agendadores como **Buffer** ou **Metricool** (pegam o vídeo e postam).

## Melhorar o avatar/vídeo
A versão base usa fundo com texto. Para avatar que fala:
- Gere o avatar com **HeyGen** (free tier), **D-ID** ou **Higgsfield** e salve o `.mp4`.
- Em `montar_video()`, troque o fundo `color=...` pelo arquivo do avatar como input.

## Custo
- GitHub Actions: grátis nessa escala.
- API do roteiro: centavos por vídeo.
- TTS (edge-tts): grátis.
- Avatar premium e Motion: opcionais (pagos).
