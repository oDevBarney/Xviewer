#!/usr/bin/env python3
"""Fluxo reserva da skill xviewer.

Baixa um vídeo público com yt-dlp, extrai frames e áudio com ffmpeg
e, se faster-whisper estiver instalado, transcreve com timestamps.
Uso: python extrair_video.py <url> [--saida pasta] [--intervalo 4]
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def rodar(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--saida", default="video-analise")
    parser.add_argument("--intervalo", type=float, default=4.0,
                        help="segundos entre frames (padrão: 4)")
    args = parser.parse_args()

    for ferramenta in ("yt-dlp", "ffmpeg"):
        if not shutil.which(ferramenta):
            sys.exit(f"Instale {ferramenta} antes de usar o fluxo reserva.")

    saida = Path(args.saida)
    frames = saida / "frames"
    frames.mkdir(parents=True, exist_ok=True)
    video = saida / "video.mp4"

    rodar(["yt-dlp", "-f", "mp4/best", "-o", str(video), args.url])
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
