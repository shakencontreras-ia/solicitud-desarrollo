"""Transcribe un audio a texto con faster-whisper (local, sin ffmpeg).

Uso: python transcribe.py AUDIO [--out transcript.txt] [--model small] [--lang es]
Requiere: python -m pip install faster-whisper
"""
import argparse
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--out", help="Archivo de salida .txt (por defecto: junto al audio)")
    ap.add_argument("--model", default="small", help="tiny | base | small | medium | large-v3")
    ap.add_argument("--lang", default="es", help="Código de idioma, o 'auto'")
    args = ap.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    audio = Path(args.audio)
    if not audio.is_file():
        print(f"ERROR: no existe el archivo {audio}", file=sys.stderr)
        return 1

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("ERROR: falta faster-whisper. Instala con: python -m pip install faster-whisper", file=sys.stderr)
        return 2

    print(f"Cargando modelo '{args.model}' (la primera vez se descarga)...", file=sys.stderr)
    model = WhisperModel(args.model, device="auto", compute_type="int8")
    segments, info = model.transcribe(
        str(audio),
        language=None if args.lang == "auto" else args.lang,
        vad_filter=True,
    )

    lines = []
    for s in segments:
        m, sec = divmod(int(s.start), 60)
        lines.append(f"[{m:02d}:{sec:02d}] {s.text.strip()}")
    text = "\n".join(lines)

    out = Path(args.out) if args.out else audio.with_suffix(".txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Idioma: {info.language} | Duración: {info.duration:.0f}s | Segmentos: {len(lines)}", file=sys.stderr)
    print(f"Transcripción guardada en: {out.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
