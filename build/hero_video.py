"""Builds the homepage hero background video (van first, then roofing photos) with slow zooms and crossfades.
usage: python3 hero_video.py   (needs ffmpeg + Pillow)"""
import os, subprocess
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, '..', 'site', 'assets', 'img'); OUT = os.path.join(HERE, '..', 'site', 'assets', 'video')
SHOTS = ['north-strand-finished-slate-roof-velux-windows', '16', '2023-02-03-at-08-30-07-4', 'liquid-rubber-flat-roof-web', '01', 'hero']
SEG, FADE, FPS = 3.6, 0.9, 25


def cover(im, w, h, focus=0.5):
    r = max(w / im.width, h / im.height); im = im.resize((round(im.width * r) + 1, round(im.height * r) + 1), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * focus)
    return im.crop((x, y, x + w, y + h))


def build(name, w, h, van_box):
    """Frames are drawn here with sub-pixel affine zooms (ffmpeg's zoompan steps in whole pixels and visibly shakes)."""
    van = Image.open(os.path.join(HERE, 'src', 'van.webp')).convert('RGB').crop(van_box)
    srcs = [cover(im, w * 2, h * 2) for im in [van] + [Image.open(os.path.join(IMG, s + '.webp')).convert('RGB') for s in SHOTS]]
    step = SEG - FADE; total = len(srcs) * step + FADE; nframes = int(total * FPS)
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-crf', '28',
                           '-preset', 'slow', '-profile:v', 'main', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(OUT, name + '.mp4')], stdin=subprocess.PIPE)

    def shot(i, t):  # t = seconds into shot i
        p = min(1.0, max(0.0, t / SEG)); z = 1 + 0.08 * (p if i % 2 == 0 else 1 - p)
        sw, sh = 2 * w / z, 2 * h / z; ox, oy = (2 * w - sw) / 2, (2 * h - sh) / 2
        return srcs[i].transform((w, h), Image.AFFINE, (sw / w, 0, ox, 0, sh / h, oy), Image.BICUBIC)

    black = Image.new('RGB', (w, h))
    for f in range(nframes):
        t = f / FPS; i = min(len(srcs) - 1, int(t // step)); fr = shot(i, t - i * step)
        if i > 0 and t - i * step < FADE: fr = Image.blend(shot(i - 1, t - (i - 1) * step), fr, (t - i * step) / FADE)
        edge = min(t, total - t) / 0.6
        if edge < 1: fr = Image.blend(black, fr, max(0.0, edge))
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); assert ff.wait() == 0
    cover(van, w, h).save(os.path.join(IMG, name + '-poster.webp'), quality=72)


build('hero-wide', 1280, 720, (0, 790, 738, 1205))
build('hero-tall', 720, 1280, (0, 360, 738, 1300))
