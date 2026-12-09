#!/usr/bin/env python3
"""Ajoute une piste audio tirée au hasard dans audio/ à une vidéo, sans réencoder l'image.

Usage : python3 tools/add_audio.py video.mp4 sortie.mp4 [--exclude piste.mp3] [--track piste.mp3] [--volume 0.5]
Affiche sur la dernière ligne : AUDIO=<fichier utilisé> (à noter dans l'historique du post).
"""
import argparse, os, random, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, "audio")


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("sortie")
    p.add_argument("--exclude", default="", help="piste utilisée par la vidéo précédente")
    p.add_argument("--track", default="", help="forcer une piste")
    p.add_argument("--volume", type=float, default=0.5)
    a = p.parse_args()

    tracks = sorted(f for f in os.listdir(AUDIO) if f.lower().endswith(".mp3"))
    if not tracks:
        sys.exit("ERREUR : aucun fichier .mp3 dans audio/")
    if a.track:
        if a.track not in tracks:
            sys.exit(f"ERREUR : {a.track} absent de audio/")
        track = a.track
    else:
        pool = [t for t in tracks if t != os.path.basename(a.exclude)] or tracks
        track = random.choice(pool)

    d = duration(a.video)
    fade = max(d - 1.0, 0)
    # La piste est bouclée si la vidéo dépasse 30 s, coupée à la durée de la vidéo, avec fondu de fin.
    flt = f"[1:a]volume={a.volume},afade=t=out:st={fade:.2f}:d=1[a]"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.video, "-stream_loop", "-1", "-i", os.path.join(AUDIO, track),
           "-filter_complex", flt, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", f"{d:.3f}", "-movflags", "+faststart", a.sortie]
    subprocess.run(cmd, check=True)
    if abs(duration(a.sortie) - d) > 0.2:
        sys.exit("ERREUR : la durée de la sortie diffère de celle de la vidéo")
    print(f"AUDIO={track}")


if __name__ == "__main__":
    main()
