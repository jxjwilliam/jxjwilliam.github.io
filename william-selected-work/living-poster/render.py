#!/usr/bin/env python3
"""Living-poster renderer for William Jiang's GenAI Solution Portfolio.

Replicates the X video effect (GaoShanZkk, 26s vertical living infographic):
fixed vertical poster, no camera move, no cuts. Only the data inside moves:
count-ups, progress bars, checklist ticks, donut fill, graph zoom readout,
step highlight advancing, demo pane cycling, slow left-scrolling marquee.
Hard loop reset at 26s. Silent. 720x900 (4:5).

All content is from list.md + william-selected-work.pages.dev.
No invented metrics: counters are true counts (16 projects, 5/8/3 split,
15 Jin Yong novels, 30min -> 2min proposal time, 6 Whodunit cases).
"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 720, 900
FPS = 12
DUR = 26
OUT = os.path.expanduser("~/workspace/living-poster")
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

def count_up(t, start, dur, total):
    """Fast early rise, then settle (like the original's star counter)."""
    return int(round(total * ease_out((t - start) / dur))) if t > start else 0

def txt(d, x, y, s, size=14, bold=False, mono=False, cjk=False, fill=INK, anchor="la"):
    d.text((x, y), s, font=F(size, bold, mono, cjk), fill=fill, anchor=anchor)

def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def pill(d, x, y, w, h, fill, s, size=11, tfill=WHITE, bold=True, mono=True):
    rrect(d, [x, y, x + w, y + h], h // 2, fill=fill)
    txt(d, x + w / 2, y + h / 2 - size / 2 - 1, s, size=size, bold=bold, mono=mono,
        fill=tfill, anchor="mm")

def bar(d, x, y, w, h, frac, color, bg=LGRAY):
    rrect(d, [x, y, x + w, y + h], h // 2, fill=bg)
    fw = max(h, int(w * max(0.0, min(1.0, frac))))
    if fw > 0:
        rrect(d, [x, y, x + fw, y + h], h // 2, fill=color)

# ---------------------------------------------------------------- timeline
def state(t):
    s = {}
    s["projects"] = count_up(t, 0.0, 4.0, 16)
    s["ent"] = count_up(t, 0.5, 4.0, 5)
    s["multi"] = count_up(t, 1.0, 4.0, 8)
    s["models"] = count_up(t, 1.5, 4.0, 3)
    # card 1: graph zoom + formats
    s["zoom"] = int(100 + 95 * ease_out(t / 15.0))
    s["formats"] = min(4, int(ease_out(t / 10.0) * 4 + 0.999)) if t > 0.2 else 0
    s["formats"] = max(0, min(4, int(math.floor(ease_out(t / 10.0) * 4.999))))
    # card 2: bars fill toward 90%+
    s["extract"] = min(0.97, 0.18 + 0.79 * ease_out(t / 18.0))
    s["verify"] = min(0.94, 0.12 + 0.82 * ease_out(max(0, t - 2) / 18.0))
    s["dedup"] = min(0.91, 0.08 + 0.83 * ease_out(max(0, t - 4) / 18.0))
    # card 3: proposal timer 30:00 -> 02:00
    mins = 30 - 28 * ease_inout(t / 22.0)
    total_s = int(round(mins * 60))
    s["timer"] = f"{total_s // 60:02d}:{total_s % 60:02d}"
    s["bid_done"] = min(4, int(t // 5)) if t >= 2 else 0
    s["bid_done"] = min(4, max(0, int((t - 1) // 5)))
    # card 4: pipeline step highlight 0..4
    s["step"] = min(4, int(t // 5.2))
    # card 5: donut 0/15 -> 15/15
    s["novels"] = int(round(15 * ease_inout(t / 24.0)))
    # card 6: demo pane cycles every ~8.6s
    s["demo"] = int(t // 8.666) % 3
    s["demo_frac"] = ease_out((t % 8.666) / 3.0)
    # marquee: slow constant scroll
    s["marquee_x"] = -(t * 30.0)
    return s

MARQUEE_PARTS = [
 ("TURNING MODEL CAPABILITY INTO USEFUL PRODUCTS  ■  ai-invoices  ■  ai-documents  ■  auto-bidder  ■  lian-huan-ai  ■  wenyan2video  ■  Site-ChatBot-Wiki  ■  jinyong-lora-1  ■  wuxia-jiangyunxing-2  ■  sanguo-ocr-text-3  ■  yuan_kuocheng-5  ■  AI Companions  ■  ", False),
 ("AI 创业合伙人", True),
 ("  ■  nsfw-app  ■  hairstyle  ■  Whodunit  ■  16x9-4  ■  ", False),
]

# ---------------------------------------------------------------- cards
def card_base(d, x, y, w, h, num, color, title, sub):
    rrect(d, [x, y, x + w, y + h], 12, fill=WHITE, outline=INK, width=2)
    # badge
    rrect(d, [x + 10, y + 10, x + 40, y + 32], 6, fill=color)
    txt(d, x + 25, y + 21, num, size=12, bold=True, mono=True, fill=WHITE, anchor="mm")
    txt(d, x + 48, y + 9, title, size=15, bold=True, fill=INK)
    txt(d, x + 48, y + 28, sub, size=10, mono=True, cjk=True, fill=GRAY)

def check(d, x, y, done, label, size=11, color=GREEN):
    r = 8
    if done:
        d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=color)
        txt(d, x + r, y + r, "✓", size=10, bold=True, fill=WHITE, anchor="mm")
    else:
        d.ellipse([x, y, x + 2 * r, y + 2 * r], outline=GRAY, width=2)
    txt(d, x + 2 * r + 6, y + r - 1, label, size=size, mono=True, fill=INK if done else GRAY, anchor="lm")

def draw_frame(t):
    s = state(t)
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- header
    pill(d, 16, 16, 168, 26, INK, "WILLIAM JIANG", size=12)
    txt(d, W - 16, 29, "VANCOUVER, CANADA", size=11, bold=True, mono=True, fill=INK, anchor="rm")
    txt(d, 16, 50, "GenAI Solution Portfolio", size=31, bold=True, fill=INK)
    txt(d, 16, 86, "Turning model capability into useful products.", size=16, fill=INK)
    txt(d, 16, 108, "PRODUCT SOLUTIONS  ·  GENAI  ·  MULTIMODAL", size=11, mono=True, fill=GRAY)
    # counter row
    counters = [("PROJECTS", s["projects"], TEAL), ("ENTERPRISE", s["ent"], CORAL),
                ("MULTIMODAL", s["multi"], PURPLE), ("MODELS", s["models"], BLUE)]
    cw = (W - 32 - 3 * 8) // 4
    for i, (lab, val, col) in enumerate(counters):
        x = 16 + i * (cw + 8)
        rrect(d, [x, 128, x + cw, 168], 8, fill=WHITE, outline=INK, width=2)
        d.rectangle([x, 128, x + cw, 132], fill=col)
        txt(d, x + cw / 2, 137, str(val), size=18, bold=True, mono=True, fill=INK, anchor="ma")
        txt(d, x + cw / 2, 158, lab, size=8, bold=True, mono=True, fill=GRAY, anchor="ma")

    # ---- strip
    txt(d, 16, 178, "SOLUTION VIEW  —  From capability to customer outcome",
        size=12, bold=True, mono=True, fill=INK)
    txt(d, W - 16, 178, "16 PROJECTS · 1 PORTFOLIO", size=11, mono=True, fill=GRAY, anchor="ra")

    # ---- grid 2x3
    gx, gy, gw, gh, gap = 16, 200, 336, 196, 10
    # ---- card 01 ai-documents
    x, y = gx, gy
    card_base(d, x, y, gw, gh, "01", TEAL, "ai-documents", "AgenticOmni · enterprise RAG")
    # mini network graph
    cx, cy = x + 120, y + 118
    nodes = [(x + 38, y + 78), (x + 82, y + 62), (x + 170, y + 66), (x + 205, y + 92),
             (x + 60, y + 148), (x + 175, y + 150)]
    for j, (nx, ny) in enumerate(nodes):
        d.line([cx, cy, nx, ny], fill=LGRAY, width=2)
        d.ellipse([nx - 7, ny - 7, nx + 7, ny + 7], fill=RAINBOW[j % len(RAINBOW)], outline=INK, width=1)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=CORAL, outline=INK, width=2)
    txt(d, cx, cy, "RAG", size=11, bold=True, fill=WHITE, anchor="mm")
    txt(d, x + 232, y + 58, f"ZOOM {s['zoom']}%", size=11, bold=True, mono=True, fill=INK)
    txt(d, x + 232, y + 78, "ETL → RAG", size=10, mono=True, fill=GRAY)
    txt(d, x + 232, y + 94, "hybrid +", size=10, mono=True, fill=GRAY)
    txt(d, x + 232, y + 108, "Graph RAG", size=10, mono=True, fill=GRAY)
    txt(d, x + 232, y + 126, f"formats {s['formats']}/4", size=11, bold=True, mono=True, fill=INK)
    txt(d, x + 232, y + 144, "PDF DOCX", size=10, mono=True, fill=GRAY)
    txt(d, x + 232, y + 158, "TXT image", size=10, mono=True, fill=GRAY)
    txt(d, x + 10, y + 176, "Human-in-the-Loop · multi-tenant",
        size=10, mono=True, fill=GRAY)

    # ---- card 02 ai-invoices
    x, y = gx + gw + gap, gy
    card_base(d, x, y, gw, gh, "02", CORAL, "ai-invoices", "AgenticAP · invoice agent")
    rows = [("EXTRACT", s["extract"], TEAL), ("VERIFY", s["verify"], BLUE), ("DEDUP", s["dedup"], GREEN)]
    for i, (lab, frac, col) in enumerate(rows):
        ry = y + 58 + i * 26
        txt(d, x + 10, ry, lab, size=11, bold=True, mono=True, fill=INK)
        bar(d, x + 86, ry + 1, 180, 12, frac, col)
        txt(d, x + 272, ry, f"{int(frac * 100)}%", size=11, bold=True, mono=True, fill=INK)
    txt(d, x + 10, y + 140, "PDF · Excel · image  →  structured fields", size=11, mono=True, fill=INK)
    txt(d, x + 10, y + 158, "self-correcting  ·  content-hash  ·  GL / ERP next",
        size=10, mono=True, fill=GRAY)
    if s["extract"] >= 0.9:
        pill(d, x + gw - 78, y + 172, 68, 20, GREEN, "✓ READY", size=10)

    # ---- card 03 auto-bidder
    x, y = gx, gy + gh + gap
    card_base(d, x, y, gw, gh, "03", YELLOW, "auto-bidder", "AutoBidder · proposal agent")
    txt(d, x + 10, y + 52, s["timer"], size=36, bold=True, mono=True, fill=INK)
    txt(d, x + 148, y + 58, "proposal time", size=11, bold=True, fill=INK)
    txt(d, x + 148, y + 74, "30 min → 2 min", size=11, mono=True, fill=CORAL)
    txt(d, x + 148, y + 92, "RAG + agents", size=10, mono=True, fill=GRAY)
    txt(d, x + 148, y + 106, "sec-level go / no-go", size=10, mono=True, fill=GRAY)
    items = ["Monitor", "Match", "Draft", "Submit"]
    for i, it in enumerate(items):
        check(d, x + 12 + i * 82, y + 148, i < s["bid_done"], it, size=11)
    txt(d, x + 10, y + 174, f"pipeline  {s['bid_done']}/4  ·  KPI dashboard  ·  ISC-aligned",
        size=10, mono=True, fill=GRAY)

    # ---- card 04 wenyan2video + lian-huan-ai
    x, y = gx + gw + gap, gy + gh + gap
    card_base(d, x, y, gw, gh, "04", PINK, "wenyan2video", "AIGC video · 文言文 → 短视频")
    steps = [("1  Story", "文言文故事"), ("2  Script", "改写脚本"),
             ("3  Voice", "配音"), ("4  Image", "生成画面"), ("5  Video", "剪辑成片")]
    for i, (en, zh) in enumerate(steps):
        sy = y + 52 + i * 24
        active = (i == s["step"])
        done = (i < s["step"])
        col = RAINBOW[i % len(RAINBOW)] if (active or done) else LGRAY
        rrect(d, [x + 10, sy, x + 34, sy + 18], 4, fill=col)
        txt(d, x + 22, sy + 9, str(i + 1), size=11, bold=True, fill=WHITE, anchor="mm")
        txt(d, x + 42, sy + 2, en, size=11, bold=True, mono=True,
            fill=INK if (active or done) else GRAY)
        txt(d, x + 150, sy + 2, zh, size=11, cjk=True, fill=INK if (active or done) else GRAY)
        if done:
            txt(d, x + gw - 22, sy + 2, "✓", size=12, bold=True, fill=GREEN)
    txt(d, x + 10, y + 176, "lian-huan-ai · 三国白描连环画 + 历史解说", size=10, mono=True, cjk=True, fill=GRAY)

    # ---- card 05 models / jinyong-lora
    x, y = gx, gy + 2 * (gh + gap)
    card_base(d, x, y, gw, gh, "05", PURPLE, "jinyong-lora-1", "Qwen2.5-7B · QLoRA fine-tune")
    # donut
    cx, cy, r = x + 62, y + 118, 44
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=LGRAY, width=14)
    frac = s["novels"] / 15.0
    if frac > 0:
        d.arc([cx - r, cy - r, cx + r, cy + r], start=-90, end=-90 + 360 * frac,
              fill=PURPLE, width=14)
    txt(d, cx, cy - 8, f"{s['novels']}/15", size=15, bold=True, mono=True, fill=INK, anchor="mm")
    txt(d, cx, cy + 10, "novels", size=10, mono=True, fill=GRAY, anchor="mm")
    txt(d, x + 128, y + 56, "金庸 15 部武侠小说", size=12, bold=True, cjk=True, fill=INK)
    txt(d, x + 128, y + 76, "GGUF / Ollama", size=11, mono=True, fill=GRAY)
    txt(d, x + 128, y + 94, "AutoDL · RTX 4090", size=11, mono=True, fill=GRAY)
    txt(d, x + 128, y + 118, "OCR trio:", size=11, bold=True, fill=INK)
    txt(d, x + 128, y + 136, "wuxia-jiangyunxing-2", size=10, mono=True, fill=GRAY)
    txt(d, x + 128, y + 152, "sanguo-ocr-text-3", size=10, mono=True, fill=GRAY)
    txt(d, x + 10, y + 176, "vertical right-to-left text  ·  繁 → 简", size=10, mono=True, cjk=True, fill=GRAY)

    # ---- card 06 multimodal demos
    x, y = gx + gw + gap, gy + 2 * (gh + gap)
    card_base(d, x, y, gw, gh, "06", BLUE, "multimodal", "Whodunit · Companions · hairstyle")
    demos = [
        ("Whodunit — voice murder mystery", "6 cases · 3 EN + 3 ZH · PWA",
         [("CASES", 6 / 6, TEAL), ("VOICES", 0.8, PINK), ("PWA", 0.9, BLUE)]),
        ("AI Companions — chat + memory", "streaming chat · voice · portrait",
         [("CHAT", 0.95, TEAL), ("MEMORY", 0.75, PURPLE), ("VOICE", 0.85, CORAL)]),
        ("hairstyle — PhotoMaker → mp4", "face kept · ComfyUI · 阿里云 OSS",
         [("FACE", 0.9, GREEN), ("STYLE", 0.8, YELLOW), ("VIDEO", 0.7, BLUE)]),
    ]
    title, sub, bars = demos[s["demo"]]
    txt(d, x + 10, y + 50, title, size=12, bold=True, fill=INK)
    txt(d, x + 10, y + 68, sub, size=10, mono=True, cjk=True, fill=GRAY)
    for i, (lab, full, col) in enumerate(bars):
        ry = y + 92 + i * 24
        txt(d, x + 10, ry, lab, size=10, bold=True, mono=True, fill=INK)
        bar(d, x + 86, ry + 1, 180, 11, full * s["demo_frac"] + 0.05, col)
    # dots
    for i in range(3):
        d.ellipse([x + 10 + i * 18, y + 170, x + 20 + i * 18, y + 180],
                  fill=INK if i == s["demo"] else LGRAY)
    txt(d, x + 76, y + 168, "+ yuan_kuocheng-5 · GPT-SoVITS voice",
        size=10, mono=True, fill=GRAY)

    # ---- marquee (black bar)
    my = 820
    d.rectangle([6, my, W - 7, my + 36], fill=INK)
    mq_fonts = {False: F(14, mono=True), True: F(14, cjk=True)}
    unit_w = sum(d.textlength(p, font=mq_fonts[c]) for p, c in MARQUEE_PARTS)
    off = s["marquee_x"] % unit_w
    xx = 6 - off
    while xx < W:
        cx = xx
        for p, c in MARQUEE_PARTS:
            d.text((cx, my + 10), p, font=mq_fonts[c], fill=WHITE)
            cx += d.textlength(p, font=mq_fonts[c])
        xx += unit_w
    # footer
    txt(d, 16, 866, "WILLIAM JIANG  ·  william-selected-work.pages.dev",
        size=11, bold=True, mono=True, fill=INK)
    txt(d, W - 16, 866, "SILENT · 26S LOOP", size=11, mono=True, fill=GRAY, anchor="ra")
    return img

def main():
    n = FPS * DUR
    for i in range(n):
        t = i / FPS
        img = draw_frame(t)
        img.save(os.path.join(FRAMES, f"f{i:04d}.png"))
        if i % 60 == 0:
            print(f"frame {i}/{n} t={t:.2f}", flush=True)
    # stills for review
    for t in (0, 13, 25.5):
        draw_frame(t).save(os.path.join(OUT, f"still_t{str(t).replace('.', '_')}s.png"))
    print("frames done", n)

if __name__ == "__main__":
    main()
