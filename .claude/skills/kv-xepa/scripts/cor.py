"""Corrige a cor dos vídeos crus do XEPA (Sony S-Log3) e entrega um clipe vertical pronto para b-roll.

  python .claude/skills/kv-xepa/scripts/cor.py "ARROZ DE FRALDINHA - TAKE 03" saida.mp4 --de 2 --dura 4
  python .claude/skills/kv-xepa/scripts/cor.py /caminho/arquivo.MP4 saida.mp4 --luz 1.2 --som      # depoimento, com o áudio original

A pasta fica no Drive do XEPA; o LUT oficial da câmera (SL3SG3Ctos709.cube) está dentro dela e não vem para este repositório.
"""
import argparse
import os
import shutil
import subprocess
from pathlib import Path

PATH = f"{Path.home() / '.local/bin'}:{os.environ.get('PATH', '')}"
CACHE = Path.home() / ".cache/kv-xepa/SL3SG3Ctos709.cube"


def folder():
    for base in Path.home().glob("Library/CloudStorage/GoogleDrive-*/Meu Drive/GRUPO XEPA/XEPA/MIDIA/VIDEOS/2025"):
        return base
    raise SystemExit("Pasta XEPA/MIDIA/VIDEOS/2025 não encontrada. Abra o Drive da conta do XEPA neste computador.")


def lut():
    if not CACHE.is_file():
        found = next((folder() / "_ORIGINAIS DA CÂMERA").rglob("SL3SG3Ctos709.cube"), None)
        if not found:
            raise SystemExit("LUT SL3SG3Ctos709.cube não encontrado na pasta da câmera.")
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(found, CACHE)
    return CACHE


def find(name):
    path = Path(name).expanduser()
    if path.is_file():
        return path
    found = [p for p in folder().rglob("*.MP4") if p.stem == name and "DUPLICADOS" not in p.parts]
    if not found:
        raise SystemExit(f"Vídeo não encontrado: {name}")
    return found[0]


def grade(cube, light=1.0, color=1.0, w=1080, h=1920):
    """S-Log3 é escuro e sem contraste: a luz sobe antes do LUT, a saturação entra depois."""
    scale = f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},setsar=1"
    lift = f"lutyuv=y='val+{round((light - 1) * 256)}'," if light != 1 else ""
    return f"{scale},format=yuv422p10le,{lift}format=gbrp10le,lut3d='{cube}',eq=saturation={color},format=yuv420p"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", help="nome do take, sem extensão, ou caminho do arquivo")
    ap.add_argument("saida", type=Path)
    ap.add_argument("--de", type=float, default=0, help="segundo em que o clipe começa")
    ap.add_argument("--dura", type=float, help="duração em segundos; sem isso, vai até o fim")
    ap.add_argument("--luz", type=float, default=1.15, help="1.0 mantém a exposição da câmera; suba até a comida brilhar")
    ap.add_argument("--cor", type=float, default=1.1, help="saturação depois do LUT")
    ap.add_argument("--som", action="store_true", help="mantém o áudio, para depoimento")
    a = ap.parse_args()
    a.saida.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(a.de), "-i", str(find(a.video))]
    cmd += ["-t", str(a.dura)] if a.dura else []
    cmd += ["-map", "0:v:0", *(["-map", "0:a:0", "-c:a", "aac", "-b:a", "192k"] if a.som else ["-an"])]
    cmd += ["-vf", grade(lut(), a.luz, a.cor), "-r", "30", "-c:v", "libx264", "-crf", "17", "-color_primaries", "bt709",
            "-color_trc", "bt709", "-colorspace", "bt709", str(a.saida)]
    subprocess.run(cmd, check=True, env={**os.environ, "PATH": PATH})
    print(a.saida)


if __name__ == "__main__":
    main()
