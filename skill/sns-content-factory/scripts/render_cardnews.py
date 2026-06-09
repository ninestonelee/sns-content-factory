#!/usr/bin/env python3
"""
카드뉴스 텍스트 오버레이 렌더러
- 입력: 카피 JSON (+ 선택: 원화/배경 PNG 폴더)
- 출력: 1080x1080 카드 PNG 세트 + 콘택트시트
- 원칙: "원화 먼저, 텍스트 나중" — 배경(원화)은 AI 생성(봉코덱스), 한글 텍스트는 여기서 오버레이
사용: python3 render_cardnews.py <copy.json> <outdir> [bg_dir]
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

if len(sys.argv) < 3:
    print("usage: render_cardnews.py <copy.json> <outdir> [bg_dir]"); sys.exit(1)
SPEC = json.load(open(sys.argv[1], encoding="utf-8"))
OUTDIR = sys.argv[2]
BG_DIR = sys.argv[3] if len(sys.argv) > 3 else None
SIZE = 1080
os.makedirs(OUTDIR, exist_ok=True)

FONT_PATHS = [
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
    "/System/Library/Fonts/Supplemental/AppleGothic.ttf",
    "/Library/Fonts/AppleGothic.ttf",
]
def font(size):
    for p in FONT_PATHS:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except Exception: pass
    return ImageFont.load_default()

def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def wrap(text, fnt, draw, maxw):
    """한글 안전 글자단위 줄바꿈"""
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur); cur = ""; continue
        if draw.textlength(cur + ch, font=fnt) <= maxw: cur += ch
        else: lines.append(cur); cur = ch
    if cur: lines.append(cur)
    return lines or [text]

tone = SPEC.get("tone", {})
BG = hexc(tone.get("bg", "#0f2a45"))
ACCENT = hexc(tone.get("accent", "#ef674f"))
TEXT = hexc(tone.get("text", "#ffffff"))
WM = SPEC.get("watermark", "")
SET = SPEC.get("set", "set")
M = 90  # 좌우 여백

for i, card in enumerate(SPEC["cards"], 1):
    role = card.get("role", f"c{i}")
    bgimg = None
    if BG_DIR:
        cand = os.path.join(BG_DIR, f"{SET}_{i:02d}_{role}.png")
        if os.path.exists(cand):
            bgimg = Image.open(cand).convert("RGB").resize((SIZE, SIZE))
    img = (bgimg or Image.new("RGB", (SIZE, SIZE), BG)).convert("RGBA")
    if bgimg:  # 가독성 위해 어둡게
        img = Image.alpha_composite(img, Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 120)))
    img = img.convert("RGB")
    d = ImageDraw.Draw(img)
    y = 110

    if card.get("badge"):
        bf = font(40); bw = d.textlength(card["badge"], font=bf)
        d.rounded_rectangle([M, y, M + bw + 56, y + 66], 18, fill=ACCENT)
        d.text((M + 28, y + 9), card["badge"], font=bf, fill=TEXT); y += 110

    if card.get("title"):
        big = role in ("cover", "cta")
        tf = font(82 if big else 60)
        for line in wrap(card["title"], tf, d, SIZE - 2*M):
            d.text((M, y), line, font=tf, fill=TEXT); y += int(tf.size * 1.22)
        # 강조 언더라인
        d.rectangle([M, y + 6, M + 110, y + 16], fill=ACCENT); y += 56

    lf = font(46)
    for ln in card.get("lines", []):
        for w in wrap("· " + ln, lf, d, SIZE - 2*M):
            d.text((M, y), w, font=lf, fill=TEXT); y += int(lf.size * 1.4)
        y += 12

    if WM:
        wf = font(30); d.text((M, SIZE - 64), WM, font=wf, fill=(190, 190, 190))
    out = os.path.join(OUTDIR, f"{SET}_{i:02d}_{role}.png")
    img.save(out); print("saved", out)

print(f"DONE {len(SPEC['cards'])} cards -> {OUTDIR}")
