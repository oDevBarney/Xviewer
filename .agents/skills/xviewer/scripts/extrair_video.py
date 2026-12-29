#!/usr/bin/env python3
"""Fluxo reserva da skill xviewer.

Baixa um vídeo público (yt-dlp, ou Cobalt se configurado), extrai
frames e áudio com ffmpeg e, se faster-whisper estiver instalado,
transcreve com timestamps.

Cobalt (opcional): defina COBALT_API_URL com a URL da SUA instância
do Cobalt (auto-hospedada) e, se ela exigir, COBALT_API_KEY.
A instância pública api.cobalt.tools tem proteção anti-bot e não é
para uso por outros projetos/agentes sem permissão.

Uso: python extrair_video.py <url> [--saida pasta] [--intervalo 4]
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path


def rodar(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def baixar_arquivo(url, destino):
    req = urllib.request.Request(url, headers={"User-Agent": "xviewer-skill"})
    with urllib.request.urlopen(req, timeout=120) as resp, \
            destino.open("wb") as f:
        shutil.copyfileobj(resp, f)


def baixar_cobalt(url, destino):
    """Baixa via API de uma instância Cobalt própria. Levanta em erro."""
    api = os.environ["COBALT_API_URL"].rstrip("/") + "/"
    corpo = json.dumps({
        "url": url,
        "videoQuality": "720",
        "downloadMode": "auto",
    }).encode()
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "User-Agent": "xviewer-skill",
    }
    chave = os.environ.get("COBALT_API_KEY")
    if chave:
        headers["Authorization"] = f"Api-Key {chave}"
    req = urllib.request.Request(api, data=corpo, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as resp:
        dados = json.loads(resp.read().decode())

    status = dados.get("status")
    if status in ("tunnel", "redirect"):
        baixar_arquivo(dados["url"], destino)
    elif status == "picker":
        videos = [i for i in dados.get("picker", []) if i.get("type") == "video"]
        if not videos:
            raise RuntimeError("Cobalt retornou picker sem vídeo.")
        baixar_arquivo(videos[0]["url"], destino)
    elif status == "error":
        codigo = dados.get("error", {}).get("code", "desconhecido")
        raise RuntimeError(f"Cobalt retornou erro: {codigo}")
    else:
        raise RuntimeError(f"Resposta do Cobalt não suportada: {status}")


def baixar(url, destino):
    if os.environ.get("COBALT_API_URL"):
        try:
            print("Tentando baixar via Cobalt (instância configurada)...")
            baixar_cobalt(url, destino)
            return
        except Exception as e:
            print(f"Cobalt falhou ({e}); tentando yt-dlp...")
    if not shutil.which("yt-dlp"):
        sys.exit("Instale yt-dlp ou configure COBALT_API_URL.")
    rodar(["yt-dlp", "-f", "mp4/best", "-o", str(destino), url])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--saida", default="video-analise")
    parser.add_argument("--intervalo", type=float, default=4.0,
                        help="segundos entre frames (padrão: 4)")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("Instale ffmpeg antes de usar o fluxo reserva.")

    saida = Path(args.saida)
    frames = saida / "frames"
    frames.mkdir(parents=True, exist_ok=True)
    video = saida / "video.mp4"

    baixar(args.url, video)
    rodar(["ffmpeg", "-y", "-i", str(video),
           "-vf", f"fps=1/{args.intervalo}", str(frames / "frame-%04d.jpg")])
    audio = saida / "audio.wav"
    rodar(["ffmpeg", "-y", "-i", str(video), "-vn",
           "-ar", "16000", "-ac", "1", str(audio)])

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("faster-whisper não instalado: pulando transcrição.")
        print(f"Frames em {frames}/ e áudio em {audio}")
        return

    modelo = WhisperModel("small", device="cpu", compute_type="int8")
    segmentos, _ = modelo.transcribe(str(audio))
    transcricao = saida / "transcricao.txt"
    with transcricao.open("w", encoding="utf-8") as f:
        for seg in segmentos:
            f.write(f"[{seg.start:07.2f} --> {seg.end:07.2f}] {seg.text.strip()}\n")
    print(f"Pronto: frames em {frames}/, transcrição em {transcricao}")
    print("Apague a pasta de análise ao terminar.")


if __name__ == "__main__":
    main()
