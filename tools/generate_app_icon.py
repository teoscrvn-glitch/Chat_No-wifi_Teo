#!/usr/bin/env python3
"""Generate Téo Studio Android and store icons from one TS monogram.

Run: python -B tools/generate_app_icon.py
Requires Pillow.
"""
from __future__ import annotations
import argparse
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
BACKGROUND = "#050B28"
RING = "#00D7FF"
TEXT = "#FFFFFF"
PINK = "#FF8FB8"
CYAN = "#68D5FF"

def android_vectors():
    res = ROOT / "app/src/main/res"
    drawable = res / "drawable"
    drawable.mkdir(parents=True, exist_ok=True)
    files = {
      "ic_launcher_background.xml": '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
<path android:fillColor="#050B28" android:pathData="M0,0h108v108h-108z"/>
<path android:fillColor="#172B4D" android:fillAlpha="0.65" android:pathData="M54,4a50,50 0 1,0 0,100a50,50 0 1,0 0,-100"/>
</vector>''',
      "ic_launcher_foreground.xml": '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
<!-- Téo Studio: T + S monogram -->
<path android:pathData="M23,32 L85,32 M54,32 L54,77" android:strokeColor="#FFFFFFFF" android:strokeWidth="9" android:strokeLineCap="round" android:strokeLineJoin="round"/>
<path android:pathData="M78,48 C72,40 57,41 54,50 C50,61 78,59 77,70 C76,82 58,84 49,75" android:strokeColor="#FFFF8FB8" android:strokeWidth="8" android:strokeLineCap="round" android:strokeLineJoin="round"/>
<path android:pathData="M25,83 L38,83" android:strokeColor="#FF68D5FF" android:strokeWidth="5" android:strokeLineCap="round"/>
</vector>''',
      "ic_launcher_monochrome.xml": '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
<path android:pathData="M23,32 L85,32 M54,32 L54,77" android:strokeColor="#FFFFFFFF" android:strokeWidth="9" android:strokeLineCap="round"/>
<path android:pathData="M78,48 C72,40 57,41 54,50 C50,61 78,59 77,70 C76,82 58,84 49,75" android:strokeColor="#FFFFFFFF" android:strokeWidth="8" android:strokeLineCap="round" android:strokeLineJoin="round"/>
</vector>''',
      "ic_stat_teostudio.xml": '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="24dp" android:height="24dp" android:viewportWidth="64" android:viewportHeight="64">
<path android:pathData="M8,12 L56,12 M32,12 L32,55" android:strokeColor="#FFFFFFFF" android:strokeWidth="7" android:strokeLineCap="round" android:strokeLineJoin="round"/>
<path android:pathData="M49,27 C43,19 31,20 28,28 C24,38 49,37 48,47 C47,58 31,59 23,51" android:strokeColor="#FFFFFFFF" android:strokeWidth="6.5" android:strokeLineCap="round" android:strokeLineJoin="round"/>
</vector>'''
    }
    for name, content in files.items():
        (drawable / name).write_text(content + "\n", encoding="utf-8")
    for name in ("ic_launcher.xml", "ic_launcher_round.xml"):
        (res / "mipmap-anydpi" / name).write_text('''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
<background android:drawable="@drawable/ic_launcher_background"/>
<foreground android:drawable="@drawable/ic_launcher_foreground"/>
<monochrome android:drawable="@drawable/ic_launcher_monochrome"/>
</adaptive-icon>''', encoding="utf-8")

def draw_icon(size):
    s = size / 1024
    im = Image.new("RGBA", (size, size), BACKGROUND)
    d = ImageDraw.Draw(im)
    d.ellipse((122*s,122*s,902*s,902*s), outline=RING, width=max(4,int(22*s)))
    sw=max(8,int(82*s))
    d.line((185*s,280*s,839*s,280*s), fill=TEXT, width=sw)
    d.line((512*s,280*s,512*s,755*s), fill=TEXT, width=sw)
    pts=[(745,415),(720,382),(675,365),(625,372),(575,398),(548,435),(548,470),(580,495),(630,510),(685,525),(725,552),(750,585),(750,620),(730,655),(695,680),(650,700),(600,704),(550,690),(470,670)]
    d.line([(x*s,y*s) for x,y in pts], fill=PINK, width=max(8,int(92*s)), joint="curve")
    d.line((220*s,760*s,370*s,760*s), fill=CYAN, width=max(6,int(60*s)))
    return im

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--previews", default=None)
    args=parser.parse_args()
    android_vectors()
    brand=ROOT/"docs/brand"
    brand.mkdir(parents=True,exist_ok=True)
    icon=draw_icon(1024)
    icon.save(brand/"teo-studio-icon-1024.png", optimize=True)
    for locale in ("en-US","vi-VN"):
        dest=ROOT/"fastlane/metadata/android"/locale/"images"
        dest.mkdir(parents=True,exist_ok=True)
        icon.resize((512,512),Image.Resampling.LANCZOS).save(dest/"icon.png", optimize=True)
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">
<rect width="1024" height="1024" rx="220" fill="{BACKGROUND}"/>
<circle cx="512" cy="512" r="390" fill="none" stroke="{RING}" stroke-width="22"/>
<path d="M185 280H839 M512 280V755" fill="none" stroke="{TEXT}" stroke-width="82" stroke-linecap="round"/>
<path d="M745 415 C680 325 540 370 548 455 C556 520 750 500 750 615 C750 710 590 735 470 670" fill="none" stroke="{PINK}" stroke-width="92" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M220 760H370" stroke="{CYAN}" stroke-width="60" stroke-linecap="round"/>
</svg>'''
    (brand/"teo-studio-icon.svg").write_text(svg,encoding="utf-8")
    if args.previews:
        dest=Path(args.previews); dest.mkdir(parents=True,exist_ok=True)
        icon.save(dest/"teo-studio-preview.png", optimize=True)

if __name__ == "__main__":
    main()
