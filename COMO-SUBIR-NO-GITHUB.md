# Como subir o projeto no seu repositório

Repo: https://github.com/mtoscano99/automaticpubli.git

Os arquivos estão na pasta **`pipeline-repo`** (dentro da pasta de saída, no seu computador).
Abra o Terminal e rode os comandos abaixo, um de cada vez.

## Passo a passo

```bash
# 1. Entre na pasta do projeto (ajuste o caminho se precisar)
cd "pipeline-repo"

# 2. Limpe qualquer git/arquivo temporário que tenha sobrado
rm -rf .git __pycache__ saida

# 3. Inicialize o repositório e faça o primeiro commit
git init
git add .
git commit -m "Pipeline automatico de conteudo (IA & Produtividade)"

# 4. Conecte ao seu repositório no GitHub
git branch -M main
git remote add origin https://github.com/mtoscano99/automaticpubli.git

# 5. Envie
git push -u origin main
```

Na hora do `push`, o GitHub vai pedir login:
- **Usuário:** seu usuário do GitHub (`mtoscano99`)
- **Senha:** use um **Personal Access Token** (não a senha da conta).
  Crie em: GitHub → Settings → Developer settings → Personal access tokens →
  *Tokens (classic)* → marque o escopo **repo** → gere e cole no lugar da senha.

## Depois de subir

1. No repo: **Settings → Secrets and variables → Actions** → cadastre os secrets
   (comece por `ANTHROPIC_API_KEY`). Veja `guia-tokens.md`.
2. Vá em **Actions**, selecione o workflow **"Gerar e publicar conteúdo"** →
   **Run workflow** para testar a geração.
3. O vídeo gerado aparece em **Actions → (a execução) → Artifacts → video-do-dia**.
4. Com o cron ligado, ele roda sozinho todo dia às ~09h (BRT).

## Estrutura que vai pro repo

```
automaticpubli/
├─ gerar_conteudo.py          # gera roteiro + narração + vídeo
├─ publicar.py                # publica no YouTube/TikTok/Instagram
├─ requirements.txt
├─ README.md
├─ .gitignore
└─ .github/workflows/publish.yml   # agendamento automático
```
