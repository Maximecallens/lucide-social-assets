"""Motion design Lucide : rend une animation HTML image par image puis encode en MP4 (1080x1920, 30 fps).

Usage : python3 tools/motion.py <dossier>   (le dossier contient motion.html qui expose window.renderFrame(t) en secondes
                                           et window.DURATION ; produit video.mp4 + poster.jpg,
                                           puis ajoute une piste son de audio/ : voir add_sound)
"""
import subprocess
import sys
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

FPS = 30


def render(folder):
    folder = Path(folder)
    html = (folder / "motion.html").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.set_content(html)
        pg.wait_for_timeout(500)
        duration = pg.evaluate("window.DURATION")
        n = int(duration * FPS)
        for i in range(n):
            pg.evaluate(f"window.renderFrame({i / FPS})")
            pg.screenshot(path=f"{tmp}/f{i:05d}.png")
        pg.evaluate(f"window.renderFrame({duration - 0.01})")
        pg.screenshot(path=str(folder / "poster.jpg"), type="jpeg", quality=90)
        b.close()
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/f%05d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "18",
                        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(folder / "video.mp4")], check=True)
    add_sound(folder)
    print(folder / "video.mp4")


def add_sound(folder):
    """Remplace la piste muette par une piste de audio/ tirée au hasard (jamais celle de la vidéo précédente).

    La piste utilisée est notée dans <dossier>/audio.txt. En cas d'échec, la vidéo muette est conservée.
    Pour rendre sans son : variable d'environnement LUCIDE_SANS_SON=1.
    """
    import os
    if os.environ.get("LUCIDE_SANS_SON") == "1":
        return
    root = Path(__file__).resolve().parent.parent
    previous = ""
    notes = sorted((root / "posts").glob("*/audio.txt"), key=lambda f: f.parent.name)
    notes = [f for f in notes if f.parent.resolve() != folder.resolve()]
    if notes:
        previous = notes[-1].read_text(encoding="utf-8").strip()
    video, tmp_out = folder / "video.mp4", folder / "video_son.mp4"
    try:
        out = subprocess.run([sys.executable, str(root / "tools" / "add_audio.py"), str(video), str(tmp_out),
                              "--exclude", previous, "--volume", "0.9"], capture_output=True, text=True, check=True).stdout
        track = [l for l in out.splitlines() if l.startswith("AUDIO=")][-1].split("=", 1)[1]
        tmp_out.replace(video)
        (folder / "audio.txt").write_text(track + "\n", encoding="utf-8")
        print(f"son : {track}")
    except Exception as e:  # la publication ne doit jamais échouer à cause du son
        if tmp_out.exists():
            tmp_out.unlink()
        print(f"SON NON AJOUTÉ (vidéo muette conservée) : {e}")


if __name__ == "__main__":
    render(sys.argv[1])
