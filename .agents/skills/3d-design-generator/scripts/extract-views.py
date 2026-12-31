"""Extraer vistas por tiempo de presentación del video con FFmpeg."""
import argparse
import csv
import json
import math
from pathlib import Path
import shutil
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("video", type=Path)
parser.add_argument("salida", type=Path)
parser.add_argument("segundos", nargs="+", type=float)
parser.add_argument("--bin", type=Path, help="Carpeta de FFmpeg y FFprobe")
args = parser.parse_args()

def tool(name):
    path = shutil.which(str(args.bin / name) if args.bin else name)
    if not path:
        parser.error(f"Falta {name}. Indicá --bin con la carpeta de ejecutables.")
    return path

probe, ff = tool("ffprobe"), tool("ffmpeg")
src = str(args.video.resolve(strict=True))
cmd = [probe, "-v", "error", "-select_streams", "v:0", "-show_frames",
       "-show_entries", "frame=best_effort_timestamp_time", "-of", "json", src]
frames = json.loads(subprocess.check_output(cmd))["frames"]
if not frames or any("best_effort_timestamp_time" not in f for f in frames):
    parser.error("No hay fotogramas con tiempos verificables.")
pts = [float(f["best_effort_timestamp_time"]) for f in frames]
times = [t - pts[0] for t in pts]
chosen = {}
for t in sorted(args.segundos):
    if not math.isfinite(t) or not 0 <= t <= times[-1]:
        parser.error(f"Tiempo fuera de rango: {t}")
    i = min(range(len(times)), key=lambda n: abs(times[n] - t))
    chosen.setdefault(i, t)
args.salida.mkdir(parents=True, exist_ok=False)
select = "+".join(f"eq(n,{i})" for i in chosen)
subprocess.run([ff, "-v", "error", "-nostdin", "-n", "-i", src, "-map", "0:v:0",
                "-vf", f"select='{select}'", "-fps_mode", "vfr", "-q:v", "2",
                str(args.salida / "vista-%03d.jpg")], check=True)
with (args.salida / "vistas.csv").open("x", newline="", encoding="utf-8") as out:
    writer = csv.writer(out)
    writer.writerow(["archivo", "cuadro", "solicitado_s", "tiempo_s", "pts_s"])
    for k, (i, t) in enumerate(sorted(chosen.items()), 1):
        name = f"vista-{k:03}.jpg"
        if not (args.salida / name).is_file():
            raise RuntimeError(f"Falta {name}")
        writer.writerow([name, i, t, round(times[i], 6), pts[i]])

