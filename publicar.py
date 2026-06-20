#!/usr/bin/env python3
"""
Publicação automática — lê saida/post.json (gerado por gerar_conteudo.py)
e sobe o vídeo no YouTube Shorts, TikTok e Instagram Reels.

Cada rede só publica se os respectivos secrets existirem — então você pode
ligar uma rede de cada vez. Configure os tokens nos GitHub Secrets.

Tokens necessários (uma configuração única):
  YOUTUBE:   YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
  TIKTOK:    TIKTOK_ACCESS_TOKEN            (Content Posting API, app aprovado)
  INSTAGRAM: IG_USER_ID, IG_ACCESS_TOKEN    (conta profissional + app Meta)
             + VIDEO_PUBLIC_URL (IG exige URL pública do vídeo, ex: release do GitHub)
"""

import os
import json
import time
import requests

SAIDA = "saida"
with open(os.path.join(SAIDA, "post.json"), encoding="utf-8") as f:
    POST = json.load(f)

VIDEO = POST["video"]
LEGENDA = POST["legenda"]
HASHTAGS = POST.get("hashtags", "")
TITULO = POST["tema"]
DESCRICAO = f"{LEGENDA}\n\n{HASHTAGS}"


# ----------------------------------------------------------------------
# YOUTUBE SHORTS  (YouTube Data API v3)
# ----------------------------------------------------------------------
def publicar_youtube():
    cid = os.getenv("YT_CLIENT_ID")
    csecret = os.getenv("YT_CLIENT_SECRET")
    refresh = os.getenv("YT_REFRESH_TOKEN")
    if not all([cid, csecret, refresh]):
        print("YouTube: secrets ausentes, pulando.")
        return
    # 1) troca refresh_token por access_token
    tok = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": cid, "client_secret": csecret,
        "refresh_token": refresh, "grant_type": "refresh_token",
    }).json()
    access = tok["access_token"]
    # 2) upload resumável
    meta = {
        "snippet": {"title": TITULO[:95], "description": DESCRICAO,
                    "tags": [h.strip("#") for h in HASHTAGS.split()]},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False},
    }
    init = requests.post(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        headers={"Authorization": f"Bearer {access}",
                 "Content-Type": "application/json",
                 "X-Upload-Content-Type": "video/*"},
        data=json.dumps(meta))
    upload_url = init.headers["Location"]
    with open(VIDEO, "rb") as v:
        r = requests.put(upload_url,
                         headers={"Authorization": f"Bearer {access}",
                                  "Content-Type": "video/*"},
                         data=v.read())
    print("YouTube:", "publicado" if r.ok else f"erro {r.status_code} {r.text[:200]}")


# ----------------------------------------------------------------------
# TIKTOK  (Content Posting API)
# ----------------------------------------------------------------------
def publicar_tiktok():
    token = os.getenv("TIKTOK_ACCESS_TOKEN")
    if not token:
        print("TikTok: token ausente, pulando.")
        return
    headers = {"Authorization": f"Bearer {token}",
               "Content-Type": "application/json"}
    size = os.path.getsize(VIDEO)
    init = requests.post(
        "https://open.tiktokapis.com/v2/post/publish/video/init/",
        headers=headers,
        json={"post_info": {"title": f"{LEGENDA} {HASHTAGS}"[:2200],
                            "privacy_level": "PUBLIC_TO_EVERYONE"},
              "source_info": {"source": "FILE_UPLOAD",
                              "video_size": size,
                              "chunk_size": size,
                              "total_chunk_count": 1}}).json()
    upload_url = init["data"]["upload_url"]
    with open(VIDEO, "rb") as v:
        requests.put(upload_url,
                     headers={"Content-Range": f"bytes 0-{size-1}/{size}",
                              "Content-Type": "video/mp4"},
                     data=v.read())
    print("TikTok: enviado para revisão/publicação.")


# ----------------------------------------------------------------------
# INSTAGRAM REELS  (Instagram Graph API) — exige URL pública do vídeo
# ----------------------------------------------------------------------
def publicar_instagram():
    uid = os.getenv("IG_USER_ID")
    token = os.getenv("IG_ACCESS_TOKEN")
    public_url = os.getenv("VIDEO_PUBLIC_URL")
    if not all([uid, token, public_url]):
        print("Instagram: secrets/URL ausentes, pulando.")
        return
    base = f"https://graph.facebook.com/v21.0/{uid}"
    cont = requests.post(f"{base}/media", data={
        "media_type": "REELS", "video_url": public_url,
        "caption": DESCRICAO, "access_token": token}).json()
    cid = cont["id"]
    # espera o processamento
    for _ in range(20):
        st = requests.get(f"https://graph.facebook.com/v21.0/{cid}",
                          params={"fields": "status_code", "access_token": token}).json()
        if st.get("status_code") == "FINISHED":
            break
        time.sleep(10)
    pub = requests.post(f"{base}/media_publish",
                        data={"creation_id": cid, "access_token": token}).json()
    print("Instagram:", "publicado" if "id" in pub else f"erro {pub}")


if __name__ == "__main__":
    for fn in (publicar_youtube, publicar_tiktok, publicar_instagram):
        try:
            fn()
        except Exception as e:
            print(f"{fn.__name__} falhou: {e}")
