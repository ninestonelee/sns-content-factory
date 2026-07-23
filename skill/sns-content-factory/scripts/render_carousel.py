#!/usr/bin/env python3
"""카드뉴스 캐러셀 렌더러 v2 — 인물 배경 + 상단 흰 패널 + 카드/아이콘 (4:5 1080x1350).
레퍼런스(휴먼브로) 레이아웃: 상단 텍스트 영역(밝은 패널) / 스텝·혜택은 흰 라운드 카드.
사용: python3 render_carousel.py <spec.json> <bg_dir> <outdir> [card_index]
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SPEC = json.load(open(sys.argv[1], encoding="utf-8"))
BG = sys.argv[2]; OUT = sys.argv[3]
ONLY = int(sys.argv[4]) if len(sys.argv) > 4 else None
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
YELLOW=(255,214,0); INK=(31,31,31); WHITE=(255,255,255); GRAY=(105,105,105); CREAM=(250,248,244)

def font(sz, bold=True):
    p="/System/Library/Fonts/AppleSDGothicNeo.ttc"
    try: return ImageFont.truetype(p, sz, index=(8 if bold else 2))
    except Exception:
        try: return ImageFont.truetype(p, sz)
        except Exception: return ImageFont.load_default()

def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def cover_bg(path):
    im=Image.open(path).convert("RGB"); iw,ih=im.size; tr=W/H
    if iw/ih>tr:
        nw=int(ih*tr); im=im.crop(((iw-nw)//2,0,(iw-nw)//2+nw,ih))
    else:
        nh=int(iw/tr); im=im.crop((0,0,iw,nh))
    return im.resize((W,H))

def top_panel(img, h, strength=238):
    """상단 h px에 흰 그라데이션 패널 — 텍스트 가독성."""
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    solid=int(h*0.72)
    for y in range(h):
        a = strength if y<solid else int(strength*(1-(y-solid)/(h-solid)))
        d.line([(0,y),(W,y)], fill=(255,255,255,max(0,a)))
    return Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")

def rcard(d, x, y, w, h, r=22, fill=WHITE, shadow=True):
    if shadow:
        sh=Image.new("RGBA",(w+40,h+40),(0,0,0,0)); sd=ImageDraw.Draw(sh)
        sd.rounded_rectangle([20,22,20+w,22+h], r, fill=(20,20,20,45))
        sh=sh.filter(ImageFilter.GaussianBlur(9)); IMG.paste(sh,(x-20,y-22),sh)
    d.rounded_rectangle([x,y,x+w,y+h], r, fill=fill)

def hl_line(d, x, y, text, hlword, f, ink=INK):
    cur=x
    if hlword and hlword in text:
        pre,post=text.split(hlword,1)
        for seg,hl in [(pre,0),(hlword,1),(post,0)]:
            if not seg: continue
            w=d.textlength(seg,font=f)
            if hl: d.rectangle([cur-5,y+int(f.size*0.32),cur+w+5,y+int(f.size*1.04)], fill=YELLOW)
            d.text((cur,y),seg,font=f,fill=ink); cur+=w
    else: d.text((x,y),text,font=f,fill=ink)

M=72
for i,c in enumerate(SPEC["cards"],1):
    if ONLY and i!=ONLY: continue
    IMG=cover_bg(os.path.join(BG,c["bg"]))
    # 상단 패널 (표지는 좀 짧게, 정보 카드는 길게)
    ph = 470 if c.get("tone")=="cover" else 760
    IMG=top_panel(IMG, ph)
    d=ImageDraw.Draw(IMG)
    y=92
    if c.get("badge"):
        bf=font(34); bw=d.textlength(c["badge"],font=bf)
        d.rounded_rectangle([M,y,M+bw+52,y+62],16,fill=INK); d.text((M+26,y+11),c["badge"],font=bf,fill=WHITE); y+=94
    tf=font(84 if c.get("tone")=="cover" else 66)
    for line in c.get("title",[]):
        hl_line(d,M,y,line,c.get("hl"),tf); y+=int(tf.size*1.15)
    y+=18
    if c.get("sub"):
        sf=font(37,bold=False); d.text((M,y),c["sub"],font=sf,fill=GRAY); y+=int(sf.size*1.6)
    # 체크 라인 → 흰 카드
    lf=font(39)
    for ln in c.get("lines",[]):
        ch=86; rcard(d,M,y,W-2*M,ch)
        d.ellipse([M+22,y+ch//2-17,M+56,y+ch//2+17],fill=YELLOW)
        d.text((M+30,y+ch//2-20),"✓",font=font(30),fill=INK)
        d.text((M+82,y+ch//2-24),ln,font=lf,fill=INK); y+=ch+18
    # 스텝 → 흰 카드 + 번호원
    for num,tx in c.get("steps",[]):
        ch=104; rcard(d,M,y,W-2*M,ch)
        d.ellipse([M+22,y+ch//2-26,M+74,y+ch//2+26],fill=INK)
        nf=font(32); d.text((M+35,y+ch//2-22),num,font=nf,fill=YELLOW)
        d.text((M+100,y+ch//2-26),tx,font=font(42),fill=INK); y+=ch+18
    # 혜택 → 흰 카드 + 옐로우 아이콘
    for b in c.get("benefits",[]):
        ch=88; rcard(d,M,y,W-2*M,ch)
        d.ellipse([M+22,y+ch//2-20,M+62,y+ch//2+20],fill=YELLOW)
        d.text((M+80,y+ch//2-24),b,font=font(41),fill=INK); y+=ch+16
    if c.get("cta"):
        y+=8; ch=86; d.rounded_rectangle([M,y,W-M,y+ch],18,fill=YELLOW)
        cf=font(41); cw=d.textlength(c["cta"],font=cf); d.text((W//2-cw//2,y+ch//2-26),c["cta"],font=cf,fill=INK); y+=ch+12
    # 페이지 pill
    pf=font(31,bold=False); pg=c.get("page","")
    if pg:
        pw=d.textlength(pg,font=pf); d.rounded_rectangle([M,H-80,M+pw+30,H-32],12,fill=INK); d.text((M+15,H-76),pg,font=pf,fill=WHITE)
    out=os.path.join(OUT,f"card_{i}.png"); IMG.save(out); print("saved",out)
print("DONE")
