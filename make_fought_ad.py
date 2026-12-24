# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import imageio_ffmpeg

OUT = r"C:\Users\PC\Documents\MultiTool\HomeChats\Chat-27\FOUGHT-site"
W, H, FPS, DUR = 1920, 1080, 30, 12.0
FB = r"C:\Windows\Fonts\arialbd.ttf"
FR = r"C:\Windows\Fonts\arial.ttf"

def F(sz, bold=True):
    try: return ImageFont.truetype(FB if bold else FR, sz)
    except: return ImageFont.load_default()

def e(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def fade(t, s, d): return e((t - s) / d)

def ct(d, text, y, f, fill, cx=W//2):
    b = d.textbbox((0, 0), text, font=f)
    d.text((cx - (b[2]-b[0]) / 2, y), text, font=f, fill=fill)

def rr(d, box, r, fill, outline=None, width=2):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def base(t):
    img = Image.new("RGB", (W, H), (7, 7, 7)); d = ImageDraw.Draw(img)
    # diagonal texture
    for i in range(-H, W, 42):
        d.line((i, 0, i + H, H), fill=(15, 15, 15), width=1)
    return img, d

def phone(img, d, x, y, t):
    w, h = 440, 640
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle((x + 18, y + 24, x + w + 18, y + h + 24), 54, fill=(0, 0, 0, 170))
    img = Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(22))).convert("RGB")
    d = ImageDraw.Draw(img)
    rr(d, (x, y, x + w, y + h), 54, (250, 250, 250), (255, 255, 255), 6)
    d.text((x + 32, y + 34), "FOUGHT", font=F(34), fill=(0, 0, 0))
    d.text((x + 32, y + 78), "главная", font=F(20), fill=(100, 100, 100))
    rr(d, (x + 24, y + 122, x + w - 24, y + 265), 22, (255, 255, 255), (0, 0, 0), 3)
    d.text((x + 48, y + 146), "ОБНОВЛЕНИЯ", font=F(20), fill=(0, 0, 0))
    d.text((x + 48, y + 188), "• FOUGHT 2.0 beta", font=F(20), fill=(35, 35, 35))
    d.text((x + 48, y + 224), "• защита 38°C", font=F(20), fill=(35, 35, 35))
    # emulators row
    rr(d, (x + 24, y + 294, x + w - 24, y + 426), 22, (255, 255, 255), (0, 0, 0), 3)
    for i, (a, b) in enumerate([("XS", "Xbox S"), ("XX", "Xbox X"), ("P5", "PS5 Pro")]):
        bx = x + 42 + i * 120
        rr(d, (bx, y + 314, bx + 102, y + 406), 16, (0, 0, 0))
        ct(d, a, y + 326, F(26), (255, 255, 255), bx + 51)
        ct(d, b, y + 370, F(14), (205, 205, 205), bx + 51)
    # last launch + play
    d.text((x + 28, y + 462), "Последний запуск: сегодня", font=F(17), fill=(105, 105, 105))
    rr(d, (x + 24, y + 508, x + w - 24, y + 602), 47, (0, 0, 0))
    ct(d, "▶  PLAY", y + 530, F(38), (255, 255, 255), x + w // 2)
    d.text((x + 32, y + 613 - 2), "Выбрать папку с игрой", font=F(15), fill=(130, 130, 130))
    return img, d

def frame(t):
    img, d = base(t)
    # corner brand
    if t > 1.6:
        d.rectangle((72, 54, 120, 102), outline=(255, 255, 255), width=3)
        ct(d, "VI", 59, F(32), (255, 255, 255), 96)
        d.text((136, 61), "FOUGHT", font=F(36), fill=(255, 255, 255))
        d.text((W - 330, 66), "2.0 BETA", font=F(26), fill=(150, 150, 150))

    # Scene 1: intro
    if t < 2.3:
        a = fade(t, 0.05, 0.7); yoff = int((1 - a) * 50)
        s = 100 + int(20 * (1 - a))
        rr(d, (W//2 - 95, 320 + yoff, W//2 + 95, 510 + yoff), 34, (0, 0, 0), (255, 255, 255), 5)
        ct(d, "VI", 352 + yoff, F(102), (255, 255, 255))
        ct(d, "FOUGHT", 552 + yoff, F(s), (255, 255, 255))
        ct(d, "2.0 BETA  ·  ЧЁРНО-БЕЛЫЙ ЛАУНЧЕР", 715 + yoff, F(34), (190, 190, 190))
    # Scene 2: phone
    if 2.0 <= t < 6.4:
        a = fade(t, 2.0, 0.9); off = int((1 - a) * 100)
        img, d = phone(img, d, 1190, 225 + off, t)
        a1 = fade(t, 2.5, 0.7)
        if a1 > 0:
            x = 130 - int((1 - a1) * 70)
            ct(d, "ВСЁ ГЛАВНОЕ", 270, F(58), (255, 255, 255), x + 360)
            ct(d, "НА ОДНОМ ЭКРАНЕ", 345, F(58), (255, 255, 255), x + 360)
            feats = ["Обновления и последний запуск", "Кнопка PLAY всегда на виду", "Xbox S · Xbox X · PS5 Pro"]
            for i, f in enumerate(feats):
                aa = fade(t, 3.0 + i * 0.3, 0.6)
                if aa <= 0: continue
                bx = x + int((1 - aa) * 50)
                rr(d, (bx, 455 + i * 105, bx + 760, 535 + i * 105), 18, (16, 16, 16), (80, 80, 80), 2)
                d.ellipse((bx + 26, 483 + i * 105, bx + 44, 501 + i * 105), fill=(255, 255, 255))
                d.text((bx + 68, 471 + i * 105), f, font=F(27), fill=(235, 235, 235))
    # Scene 3: capability cards
    if 6.2 <= t < 9.4:
        a = fade(t, 6.2, 0.7)
        ct(d, "ВОЗМОЖНОСТИ FOUGHT", 190, F(66), (255, 255, 255))
        items = [("38°C", "автозакрытие при перегреве"), ("ПАПКА", "выбор папки, а не файла"), ("SHADERS", "компиляция шейдеров"), ("APK", "загрузка без доступа ко всем файлам")]
        for i, (big, small) in enumerate(items):
            aa = fade(t, 6.5 + i * 0.18, 0.6)
            if aa <= 0: continue
            col = i % 2; row = i // 2
            x = 270 + col * 760; y = 360 + row * 270 + int((1 - aa) * 50)
            rr(d, (x, y, x + 590, y + 205), 24, (250, 250, 250))
            d.text((x + 34, y + 32), big, font=F(64), fill=(0, 0, 0))
            d.text((x + 34, y + 126), small, font=F(24), fill=(70, 70, 70))
    # Scene 4: CTA
    if t >= 9.2:
        aa = fade(t, 9.2, 0.8)
        if aa > 0:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, int(235 * aa)))
            img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
            d = ImageDraw.Draw(img)
        ct(d, "FOUGHT 2.0 BETA", 350, F(104), (255, 255, 255))
        ct(d, "Чёрно-белый лаунчер для Android", 515, F(38), (190, 190, 190))
        rr(d, (W//2 - 280, 630, W//2 + 280, 760), 65, (255, 255, 255))
        ct(d, "СКАЧАТЬ APK", 660, F(46), (0, 0, 0))
        ct(d, "Winlator + VODKA  ·  твои файлы игры", 820, F(26), (150, 150, 150))
    # scene crossfade black near cuts
    a = 1.0
    if t < 0.25: a = t / 0.25
    if t > DUR - 0.45: a = max(0.0, (DUR - t) / 0.45)
    if a < 1: img = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), img, a)
    return np.asarray(img, dtype=np.uint8)

path = os.path.join(OUT, "fought-ad-16x9.mp4")
writer = imageio_ffmpeg.write_frames(path, (W, H), fps=FPS, codec="libx264",
    pix_fmt_in="rgb24", pix_fmt_out="yuv420p", macro_block_size=1,
    output_params=["-crf", "18", "-preset", "medium", "-movflags", "+faststart"])
writer.send(None)
for i in range(int(FPS * DUR)):
    writer.send(frame(i / FPS))
writer.close()
print("VIDEO_OK", path, os.path.getsize(path))
