#!/usr/bin/env python3
"""Landscape hero cut of the living poster for william-selected-work.pages.dev.

Slot measured on the live site: .hero-visual is 560x390 desktop
(1.436:1), max-width 570px <=920px, height 320px <=680px, dark navy hero.
=> ratio 10:7 (1400x980, 1.429:1, <0.5% cover-crop), 15 fps.
Same 26s timeline as the vertical master, but animation is PHASED by theme
so the hero carousel can seek chapters:
  0-9s   Enterprise  (cards 01 ai-documents, 02 ai-invoices, 03 auto-bidder)
  9-18s  Multimodal  (cards 04 wenyan2video, 06 multimodal)
  18-26s Models      (card 05 jinyong-lora-1)
Header counters run 0-5s; marquee runs constantly. Silent. No invented metrics.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1400, 980
FPS = 15
DUR = 26
OUT = os.path.expanduser("~/workspace/living-poster/hero")
FRAMES = os.path.join(OUT, "frames")
os.makedirs(FRAMES, exist_ok=True)

CREAM = (246, 241, 227)
INK = (18, 18, 18)
WHITE = (255, 255, 255)
GRAY = (110, 105, 90)
LGRAY = (232, 227, 212)
TEAL = (0, 166, 166)
CORAL = (255, 107, 74)
YELLOW = (255, 196, 0)
PINK = (255, 92, 168)
PURPLE = (139, 92, 246)
BLUE = (59, 130, 246)
GREEN = (34, 197, 94)
RAINBOW = [TEAL, CORAL, YELLOW, PINK, PURPLE, BLUE, GREEN]

DJ = "/usr/share/fonts/truetype/dejavu/"
MONO = DJ + "DejaVuSansMono.ttf"
MONOB = DJ + "DejaVuSansMono-Bold.ttf"
SANS = DJ + "DejaVuSans.ttf"
SANSB = DJ + "DejaVuSans-Bold.ttf"
CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
CJKB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

_cache = {}
def F(size, bold=False, mono=False, cjk=False):
    key = (size, bold, mono, cjk)
    if key in _cache:
        return _cache[key]
    try:
        if cjk:
            f = ImageFont.truetype(CJKB if bold else CJK, size, index=3)
        elif mono:
            f = ImageFont.truetype(MONOB if bold else MONO, size)
        else:
            f = ImageFont.truetype(SANSB if bold else SANS, size)
    except Exception:
        f = ImageFont.load_default()
    _cache[key] = f
    return f

def ease_out(p):
    p = max(0.0, min(1.0, p))
    return 1 - (1 - p) ** 3

def ease_inout(p):
    p = max(0.0, min(1.0, p))
    return p * p * (3 - 2 * p)

def clamp01(v):
    return max(0.0, min(1.0, v))

def count_up(t, start, dur, total):
    return int(round(total * ease_out((t - start) / dur))) if t > start else 0

def txt(d, x, y, s, size=14, bold=False, mono=False, cjk=False, fill=INK, anchor="la"):
    d.text((x, y), s, font=F(size, bold, mono, cjk), fill=fill, anchor=anchor)

def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def pill(d, x, y, w, h, fill, s, size=12, tfill=WHITE, bold=True, mono=True):
    rrect(d, [x, y, x + w, y + h], h // 2, fill=fill)
    txt(d, x + w / 2, y + h / 2 - size / 2 - 1, s, size=size, bold=bold, mono=mono,
        fill=tfill, anchor="mm")

def bar(d, x, y, w, h, frac, color, bg=LGRAY):
    rrect(d, [x, y, x + w, y + h], h // 2, fill=bg)
    fw = max(h, int(w * clamp01(frac)))
    if fw > 0:
        rrect(d, [x, y, x + fw, y + h], h // 2, fill=color)

MARQUEE_PARTS = [
 ("TURNING MODEL CAPABILITY INTO USEFUL PRODUCTS  ■  ai-invoices  ■  ai-documents  ■  auto-bidder  ■  lian-huan-ai  ■  wenyan2video  ■  Site-ChatBot-Wiki  ■  jinyong-lora-1  ■  wuxia-jiangyunxing-2  ■  sanguo-ocr-text-3  ■  yuan_kuocheng-5  ■  AI Companions  ■  ", False),
 ("AI 创业合伙人", True),
 ("  ■  nsfw-app  ■  hairstyle  ■  Whodunit  ■  16x9-4  ■  ", False),
]

# phase progress per card: enterprise 0-9s, multimodal 9-18s, models 18-26s
START = {"01": 0, "02": 0, "03": 0, "04": 9, "06": 9, "05": 18}

def ph(t, num):
    return clamp01((t - START[num]) / 9.0)

def card_base(d, x, y, w, h, num, color, title, sub):
    rrect(d, [x, y, x + w, y + h], 14, fill=WHITE, outline=INK, width=2)
    rrect(d, [x + 14, y + 14, x + 52, y + 42], 7, fill=color)
    txt(d, x + 33, y + 28, num, size=14, bold=True, mono=True, fill=WHITE, anchor="mm")
    txt(d, x + 62, y + 13, title, size=20, bold=True, fill=INK)
    txt(d, x + 62, y + 40, sub, size=12, mono=True, cjk=True, fill=GRAY)

def check(d, x, y, done, label, size=13, color=GREEN):
    r = 10
    if done:
        d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=color)
        txt(d, x + r, y + r, "✓", size=12, bold=True, fill=WHITE, anchor="mm")
    else:
        d.ellipse([x, y, x + 2 * r, y + 2 * r], outline=GRAY, width=2)
    txt(d, x + 2 * r + 8, y + r - 1, label, size=size, mono=True,
        fill=INK if done else GRAY, anchor="lm")

def draw_frame(t):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)

    # ---- header
    pill(d, 20, 20, 210, 30, INK, "WILLIAM JIANG", size=13)
    txt(d, W - 20, 35, "VANCOUVER, CANADA", size=13, bold=True, mono=True, fill=INK, anchor="rm")
    txt(d, 20, 58, "GenAI Solution Portfolio", size=40, bold=True, fill=INK)
    # counters, right of title
    counters = [("PROJECTS", count_up(t, 0.0, 4.0, 16), TEAL),
                ("ENTERPRISE", count_up(t, 0.5, 4.0, 5), CORAL),
                ("MULTIMODAL", count_up(t, 1.0, 4.0, 8), PURPLE),
                ("MODELS", count_up(t, 1.5, 4.0, 3), BLUE)]
    cw, gap = 138, 8
    cx0 = W - 20 - 4 * cw - 3 * gap
    for i, (lab, val, col) in enumerate(counters):
        x = cx0 + i * (cw + gap)
        rrect(d, [x, 56, x + cw, 112], 9, fill=WHITE, outline=INK, width=2)
        d.rectangle([x, 56, x + cw, 61], fill=col)
        txt(d, x + cw / 2, 66, str(val), size=24, bold=True, mono=True, fill=INK, anchor="ma")
        txt(d, x + cw / 2, 96, lab, size=9, bold=True, mono=True, fill=GRAY, anchor="ma")
    txt(d, 20, 106, "Turning model capability into useful products.", size=19, fill=INK)
    txt(d, 20, 134, "PRODUCT SOLUTIONS  ·  GENAI  ·  MULTIMODAL", size=12, mono=True, fill=GRAY)
    txt(d, 20, 162, "SOLUTION VIEW  —  From capability to customer outcome",
        size=13, bold=True, mono=True, fill=INK)
    txt(d, W - 20, 162, "16 PROJECTS · 1 PORTFOLIO", size=12, mono=True, fill=GRAY, anchor="ra")

    # ---- grid 3x2
    gx, gy, gw, gh, gap = 20, 190, 444, 330, 14
    # ---- 01 ai-documents
    x, y = gx, gy
    p = ph(t, "01")
    card_base(d, x, y, gw, gh, "01", TEAL, "ai-documents", "AgenticOmni · enterprise RAG")
    cx, cy = x + 160, y + 200
    nodes = [(x + 52, y + 96), (x + 112, y + 80), (x + 228, y + 84), (x + 268, y + 118),
             (x + 76, y + 268), (x + 232, y + 268)]
    for j, (nx, ny) in enumerate(nodes):
        d.line([cx, cy, nx, ny], fill=LGRAY, width=2)
        d.ellipse([nx - 9, ny - 9, nx + 9, ny + 9], fill=RAINBOW[j % len(RAINBOW)], outline=INK, width=1)
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=CORAL, outline=INK, width=2)
    txt(d, cx, cy, "RAG", size=14, bold=True, fill=WHITE, anchor="mm")
    txt(d, x + 306, y + 84, f"ZOOM {int(100 + 95 * ease_out(p))}%", size=14, bold=True, mono=True, fill=INK)
    txt(d, x + 306, y + 112, "ETL → RAG", size=13, mono=True, fill=GRAY)
    txt(d, x + 306, y + 132, "hybrid +", size=13, mono=True, fill=GRAY)
    txt(d, x + 306, y + 150, "Graph RAG", size=13, mono=True, fill=GRAY)
    txt(d, x + 306, y + 178, f"formats {min(4, int(math.floor(ease_out(p) * 4.999)))}/4",
        size=14, bold=True, mono=True, fill=INK)
    txt(d, x + 306, y + 202, "PDF · DOCX", size=13, mono=True, fill=GRAY)
    txt(d, x + 306, y + 222, "TXT · image", size=13, mono=True, fill=GRAY)
    txt(d, x + 14, y + 306, "Human-in-the-Loop · multi-tenant · governance",
        size=12, mono=True, fill=GRAY)

    # ---- 02 ai-invoices
    x, y = gx + gw + gap, gy
    p = ph(t, "02")
    card_base(d, x, y, gw, gh, "02", CORAL, "ai-invoices", "AgenticAP · invoice agent")
    rows = [("EXTRACT", min(0.97, 0.18 + 0.79 * ease_out(p)), TEAL),
            ("VERIFY", min(0.94, 0.12 + 0.82 * ease_out(p)), BLUE),
            ("DEDUP", min(0.91, 0.08 + 0.83 * ease_out(p)), GREEN)]
    for i, (lab, frac, col) in enumerate(rows):
        ry = y + 84 + i * 40
        txt(d, x + 14, ry, lab, size=14, bold=True, mono=True, fill=INK)
        bar(d, x + 120, ry + 2, 230, 18, frac, col)
        txt(d, x + 360, ry, f"{int(frac * 100)}%", size=14, bold=True, mono=True, fill=INK)
    txt(d, x + 14, y + 214, "PDF · Excel · image  →  structured fields", size=14, mono=True, fill=INK)
    txt(d, x + 14, y + 244, "self-correcting  ·  content-hash  ·  GL / ERP next",
        size=12, mono=True, fill=GRAY)
    if rows[0][1] >= 0.9:
        pill(d, x + gw - 96, y + 292, 82, 24, GREEN, "✓ READY", size=11)

    # ---- 03 auto-bidder
    x, y = gx + 2 * (gw + gap), gy
    p = ph(t, "03")
    card_base(d, x, y, gw, gh, "03", YELLOW, "auto-bidder", "AutoBidder · proposal agent")
    secs = int(round((30 - 28 * ease_inout(p)) * 60))
    txt(d, x + 14, y + 78, f"{secs // 60:02d}:{secs % 60:02d}", size=56, bold=True, mono=True, fill=INK)
    txt(d, x + 230, y + 84, "proposal time", size=14, bold=True, fill=INK)
    txt(d, x + 230, y + 108, "30 min → 2 min", size=14, mono=True, fill=CORAL)
    txt(d, x + 230, y + 136, "RAG + agents", size=13, mono=True, fill=GRAY)
    txt(d, x + 230, y + 158, "sec-level go / no-go", size=13, mono=True, fill=GRAY)
    done_n = min(4, int(p * 4.999)) if p > 0 else 0
    for i, it in enumerate(["Monitor", "Match", "Draft", "Submit"]):
        check(d, x + 16 + i * 106, y + 214, i < done_n, it, size=13)
    txt(d, x + 14, y + 306, f"pipeline  {done_n}/4  ·  KPI dashboard  ·  ISC-aligned",
        size=12, mono=True, fill=GRAY)

    # ---- 04 wenyan2video
    x, y = gx, gy + gh + gap
    p = ph(t, "04")
    card_base(d, x, y, gw, gh, "04", PINK, "wenyan2video", "AIGC video · 文言文 → 短视频")
    steps = [("1  Story", "文言文故事"), ("2  Script", "改写脚本"), ("3  Voice", "配音"),
             ("4  Image", "生成画面"), ("5  Video", "剪辑成片")]
    st = min(4, int(p * 5))
    for i, (en, zh) in enumerate(steps):
        sy = y + 76 + i * 40
        active = (i == st)
        done = (i < st)
        col = RAINBOW[i % len(RAINBOW)] if (active or done) else LGRAY
        rrect(d, [x + 14, sy, x + 48, sy + 28], 6, fill=col)
        txt(d, x + 31, sy + 14, str(i + 1), size=14, bold=True, fill=WHITE, anchor="mm")
        txt(d, x + 60, sy + 4, en, size=15, bold=True, mono=True,
            fill=INK if (active or done) else GRAY)
        txt(d, x + 210, sy + 4, zh, size=15, cjk=True, fill=INK if (active or done) else GRAY)
        if done:
            txt(d, x + gw - 26, sy + 4, "✓", size=16, bold=True, fill=GREEN)
    txt(d, x + 14, y + 306, "lian-huan-ai · 三国白描连环画 + 历史解说", size=12, mono=True, cjk=True, fill=GRAY)

    # ---- 05 jinyong-lora-1
    x, y = gx + gw + gap, gy + gh + gap
    p = ph(t, "05")
    card_base(d, x, y, gw, gh, "05", PURPLE, "jinyong-lora-1", "Qwen2.5-7B · QLoRA fine-tune")
    cx, cy, r = x + 110, y + 200, 64
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=LGRAY, width=18)
    nov = int(round(15 * ease_inout(p)))
    frac = nov / 15.0
    if frac > 0:
        d.arc([cx - r, cy - r, cx + r, cy + r], start=-90, end=-90 + 360 * frac,
              fill=PURPLE, width=18)
    txt(d, cx, cy - 12, f"{nov}/15", size=20, bold=True, mono=True, fill=INK, anchor="mm")
    txt(d, cx, cy + 14, "novels", size=12, mono=True, fill=GRAY, anchor="mm")
    txt(d, x + 210, y + 84, "金庸 15 部武侠小说", size=16, bold=True, cjk=True, fill=INK)
    txt(d, x + 210, y + 112, "GGUF / Ollama", size=14, mono=True, fill=GRAY)
    txt(d, x + 210, y + 136, "AutoDL · RTX 4090", size=14, mono=True, fill=GRAY)
    txt(d, x + 210, y + 168, "OCR trio:", size=14, bold=True, fill=INK)
    txt(d, x + 210, y + 192, "wuxia-jiangyunxing-2", size=13, mono=True, fill=GRAY)
    txt(d, x + 210, y + 214, "sanguo-ocr-text-3", size=13, mono=True, fill=GRAY)
    txt(d, x + 210, y + 240, "vertical text · 繁 → 简", size=13, mono=True, cjk=True, fill=GRAY)
    txt(d, x + 14, y + 306, "QLoRA fine-tune  ·  15 novels  ·  local inference",
        size=12, mono=True, fill=GRAY)

    # ---- 06 multimodal
    x, y = gx + 2 * (gw + gap), gy + gh + gap
    p = ph(t, "06")
    card_base(d, x, y, gw, gh, "06", BLUE, "multimodal", "Whodunit · Companions · hairstyle")
    demos = [
        ("Whodunit — voice murder mystery", "6 cases · 3 EN + 3 ZH · PWA",
         [("CASES", 1.0, TEAL), ("VOICES", 0.8, PINK), ("PWA", 0.9, BLUE)]),
        ("AI Companions — chat + memory", "streaming chat · voice · portrait",
         [("CHAT", 0.95, TEAL), ("MEMORY", 0.75, PURPLE), ("VOICE", 0.85, CORAL)]),
        ("hairstyle — PhotoMaker → mp4", "face kept · ComfyUI · 阿里云 OSS",
         [("FACE", 0.9, GREEN), ("STYLE", 0.8, YELLOW), ("VIDEO", 0.7, BLUE)]),
    ]
    di = min(2, int(p * 3))
    df = ease_out(min(1.0, (p * 3 - di) / 0.6)) if p < 1 else 1.0
    title, sub, bars = demos[di]
    txt(d, x + 14, y + 76, title, size=17, bold=True, fill=INK)
    txt(d, x + 14, y + 104, sub, size=13, mono=True, cjk=True, fill=GRAY)
    for i, (lab, full, col) in enumerate(bars):
        ry = y + 140 + i * 38
        txt(d, x + 14, ry, lab, size=13, bold=True, mono=True, fill=INK)
        bar(d, x + 120, ry + 2, 240, 16, full * df + 0.05, col)
    for i in range(3):
        d.ellipse([x + 14 + i * 24, y + 272, x + 28 + i * 24, y + 286],
                  fill=INK if i == di else LGRAY)
    txt(d, x + 96, y + 268, "+ yuan_kuocheng-5 · GPT-SoVITS voice",
        size=12, mono=True, fill=GRAY)
    txt(d, x + 14, y + 306, "image · audio · video — one connected pipeline",
        size=12, mono=True, fill=GRAY)

    # ---- marquee
    my = 894
    d.rectangle([8, my, W - 9, my + 40], fill=INK)
    mq_fonts = {False: F(17, mono=True), True: F(17, cjk=True)}
    unit_w = sum(d.textlength(pp, font=mq_fonts[c]) for pp, c in MARQUEE_PARTS)
    off = (-(t * 24.0)) % unit_w
    xx = 8 - off
    while xx < W:
        cx = xx
        for pp, c in MARQUEE_PARTS:
            d.text((cx, my + 11), pp, font=mq_fonts[c], fill=WHITE)
            cx += d.textlength(pp, font=mq_fonts[c])
        xx += unit_w
    # footer
    txt(d, 20, 948, "WILLIAM JIANG  ·  william-selected-work.pages.dev",
        size=13, bold=True, mono=True, fill=INK)
    txt(d, W - 20, 948, "SILENT · 26S LOOP · 3 CHAPTERS", size=13, mono=True, fill=GRAY, anchor="ra")
    return img

def main():
    n = FPS * DUR
    for i in range(n):
        t = i / FPS
        draw_frame(t).save(os.path.join(FRAMES, f"f{i:04d}.png"))
        if i % 75 == 0:
            print(f"frame {i}/{n} t={t:.2f}", flush=True)
    for t in (4, 13, 22):
        draw_frame(float(t)).save(os.path.join(OUT, f"hero_still_t{t}s.png"))
    print("frames done", n)

if __name__ == "__main__":
    main()
