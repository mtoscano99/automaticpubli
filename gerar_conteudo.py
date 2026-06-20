#!/usr/bin/env python3
"""
Pipeline automático de conteúdo — IA & Produtividade
Fluxo: escolhe tema -> gera roteiro (IA) -> narração (TTS) -> monta vídeo 9:16.

Roda sozinho no GitHub Actions (ver .github/workflows/publish.yml).
Dependências: ver requirements.txt. Requer ffmpeg instalado (o workflow já instala).

Variáveis de ambiente (GitHub Secrets):
  ANTHROPIC_API_KEY   -> para gerar o roteiro (ou troque por OPENAI_API_KEY)
  (tokens de publicação entram na etapa de publish, ver README)
"""

import os
import json
import random
import subprocess
import datetime
import asyncio

import anthropic          # pip install anthropic
import edge_tts           # pip install edge-tts  (TTS gratuito, vozes PT-BR)

# ----------------------------------------------------------------------
# 1. BANCO DE IDEIAS — escolhe o tema do dia
# ----------------------------------------------------------------------
IDEIAS = [
    "3 prompts que substituem um assistente pessoal",
    "O erro de prompt que faz a IA te dar resposta ruim",
    "Como usar IA para planejar a semana inteira em 5 minutos",
    "A fórmula de prompt que multiplica seus resultados (Papel+Tarefa+Contexto+Formato)",
    "Transforme a IA no seu professor particular de qualquer assunto",
    "5 prompts de IA para escrever e-mails difíceis sem stress",
    "Como aprender 2x mais rápido usando IA",
    "Prompts de IA para criar conteúdo a semana toda",
]

VOZ_PTBR = "pt-BR-AntonioNeural"     # voz masculina; "pt-BR-FranciscaNeural" = feminina
SAIDA = "saida"
os.makedirs(SAIDA, exist_ok=True)


# ----------------------------------------------------------------------
# 2. ROTEIRO — gera com a IA
# ----------------------------------------------------------------------
def gerar_roteiro(tema: str) -> dict:
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    prompt = f"""Você é roteirista de vídeos curtos virais (Reels/TikTok/Shorts) no nicho de IA e produtividade, em português do Brasil.
Crie um roteiro de ~35 segundos sobre: "{tema}".
Responda APENAS em JSON com as chaves:
- "narracao": texto corrido para o locutor falar (linguagem direta, gancho forte na 1ª frase, CTA final mandando pro "link na bio" para pegar o pack de prompts).
- "legenda": legenda do post com 1-2 frases + chamada para ação.
- "hashtags": string com 8-10 hashtags do nicho.
Não inclua nada fora do JSON."""
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    texto = msg.content[0].text.strip()
    # remove cercas de código se vierem
    texto = texto.replace("```json", "").replace("```", "").strip()
    return json.loads(texto)


# ----------------------------------------------------------------------
# 3. NARRAÇÃO — TTS gratuito (edge-tts)
# ----------------------------------------------------------------------
async def _tts(texto: str, arquivo: str):
    comunicar = edge_tts.Communicate(texto, VOZ_PTBR)
    await comunicar.save(arquivo)

def gerar_narracao(texto: str) -> str:
    caminho = os.path.join(SAIDA, "narracao.mp3")
    asyncio.run(_tts(texto, caminho))
    return caminho


# ----------------------------------------------------------------------
# 4+5. VÍDEO — monta 9:16 com fundo + legenda + áudio (ffmpeg)
#   (versão base: fundo sólido com texto. Troque o fundo por avatar/b-roll
#    quando conectar HeyGen/Higgsfield — basta apontar para o arquivo de vídeo.)
# ----------------------------------------------------------------------
def montar_video(audio_path: str, titulo: str) -> str:
    saida_video = os.path.join(SAIDA, "video_final.mp4")
    # duração = duração do áudio
    dur = subprocess.run(
        ["ffprobe", "-i", audio_path, "-show_entries", "format=duration",
         "-v", "quiet", "-of", "csv=p=0"],
        capture_output=True, text=True).stdout.strip()
    dur = float(dur or 35)

    titulo_safe = titulo.replace("'", "").replace(":", "")
    # fundo vertical roxo escuro + título centralizado
    subprocess.run([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"color=c=0x1a1430:s=1080x1920:d={dur}",
        "-i", audio_path,
        "-vf",
        (f"drawtext=text='{titulo_safe}':fontcolor=white:fontsize=64:"
         f"x=(w-text_w)/2:y=(h-text_h)/2:line_spacing=12:box=1:"
         f"boxcolor=0x6B46E5@0.9:boxborderw=30"),
        "-c:v", "libx264", "-c:a", "aac", "-shortest",
        saida_video,
    ], check=True)
    return saida_video


# ----------------------------------------------------------------------
# MAIN
# ----------------------------------------------------------------------
def main():
    tema = random.choice(IDEIAS)
    print(f"[{datetime.date.today()}] Tema do dia: {tema}")

    roteiro = gerar_roteiro(tema)
    print("Roteiro gerado.")

    audio = gerar_narracao(roteiro["narracao"])
    print(f"Narração: {audio}")

    video = montar_video(audio, tema)
    print(f"Vídeo: {video}")

    # salva metadados para a etapa de publicação
    with open(os.path.join(SAIDA, "post.json"), "w", encoding="utf-8") as f:
        json.dump({
            "tema": tema,
            "legenda": roteiro["legenda"],
            "hashtags": roteiro["hashtags"],
            "video": video,
        }, f, ensure_ascii=False, indent=2)

    print("Pronto. Próxima etapa: publicar (ver README — publicar.py).")


if __name__ == "__main__":
    main()
