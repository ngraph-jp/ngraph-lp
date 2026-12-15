# トップの「AIは差し替えられる部品」の図（SVG）を作る。2つの軸の図のすぐ下に置く。
# 2026-12-15 本人「この整理の図にAIをつないでAIは切り替える部品みたいな図できる？」
# 使い方: python3 -I scripts/fig_ai_swap.py pc  /  python3 -I scripts/fig_ai_swap.py sp
#   pc は横並び（記録の箱→つなぎ口→AIの部品→差し替えの候補）、sp は縦並び。index.html の fig:aiswap に貼る。
# 記録の箱は2つの軸の図と同じ形と色（列 A 濃紺／B 墨グレー／C 金茶、高さ＝閲覧の権限）。他社AIはロゴを使わず名前の文字だけ。
import math
import sys

MODE = sys.argv[1] if len(sys.argv) > 1 else "pc"
SP = MODE == "sp"
C30 = math.cos(math.radians(30))
PAL = {
    0: ("#dbe2ee", "#2a4170", "#1a2e52", "#1a2e52"),
    1: ("#e3e6ea", "#5b6675", "#46505c", "#2c343e"),
    2: ("#f3e9cf", "#c8a24a", "#a8862f", "#6f5412"),
}
ROWS = "ZYX"
COLS = "ABC"
SPARES = ["ChatGPT", "Gemini", "次のAI"]


def poly(pts, fill, extra=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}"{extra}/>'


def text(x, y, s, cls, anchor="middle", fill=None):
    f = f' fill="{fill}"' if fill else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}"{f}>{s}</text>'


def grid(ox, oy, s, gap, m, hs):
    """2つの軸の図と同じ9つの箱を小さく描く。右の角の座標を返す。"""
    p = s + gap
    L = 3 * p - gap
    H = {0: hs, 1: 2 * hs, 2: 3 * hs}

    def pt(a, v, h=0.0):
        return (ox + (a + v) * C30, oy + (a - v) * 0.5 - h)

    o = [poly([pt(-m, -m), pt(L + m, -m), pt(L + m, L + m), pt(-m, L + m)], "#ffffff", ' stroke="rgba(22,32,44,.18)" stroke-width="1"')]
    for i, j in sorted(((i, j) for i in range(3) for j in range(3)), key=lambda t: (t[0] - t[1], t[0])):
        a0, a1, v0, v1, h = i * p, i * p + s, j * p, j * p + s, H[j]
        top, left, right, ink = PAL[i]
        o.append(poly([pt(a0, v0), pt(a1, v0), pt(a1, v0, h), pt(a0, v0, h)], left))
        o.append(poly([pt(a1, v0), pt(a1, v1), pt(a1, v1, h), pt(a1, v0, h)], right))
        o.append(poly([pt(a0, v0, h), pt(a1, v0, h), pt(a1, v1, h), pt(a0, v1, h)], top, ' stroke="#fff" stroke-width="1.2" stroke-linejoin="round"'))
        cx, cy = pt((a0 + a1) / 2, (v0 + v1) / 2, h)
        o.append(text(cx, cy + (9 if SP else 5), f"{ROWS[j]}×{COLS[i]}", "as-code", fill=ink))
    return o, pt(L + m, L + m), pt(L + m, -m)


def rrect(x, y, w, h, r, cls):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" class="{cls}"/>'


out = []
if not SP:
    g, right_corner, _ = grid(52, 250, 66, 10, 12, 34)
    out += g
    out.append(text(262, 414, "会社の記録", "as-cap"))
    out.append(text(262, 436, "箱はそのまま会社に残る", "as-cap2"))
    # 線とつなぎ口
    cx, cy = right_corner
    out.append(f'<path d="M{cx + 6:.1f},{cy:.1f} H 560" class="as-cable"/>')
    out.append(rrect(560, 196, 34, 108, 8, "as-sock"))
    out.append(rrect(578, 226, 10, 48, 3, "as-slot"))
    out.append(text(577, 182, "つなぎ口", "as-cap2"))
    # 差しているAI
    out.append(rrect(586, 236, 30, 28, 4, "as-tab"))
    out.append(rrect(612, 200, 190, 100, 14, "as-ai"))
    out.append('<clipPath id="as-clip-pc"><rect x="612" y="200" width="190" height="100" rx="14"/></clipPath>')
    out.append('<rect x="612" y="200" width="10" height="100" class="as-ai-mark" clip-path="url(#as-clip-pc)"/>')
    out.append(text(712, 248, "Claude", "as-ai-name"))
    out.append(text(712, 276, "いま使っているAI", "as-ai-sub"))
    # 差し替えの候補（どれか1つを差す）
    for n, name in enumerate(SPARES):
        y = 138 + n * 82
        out.append(rrect(876, y, 150, 60, 12, "as-spare"))
        out.append(text(951, y + 37, name, "as-spare-name"))
        out.append(f'<path d="M858,{y + 30} H 876" class="as-brk"/>')
    out.append('<path d="M858,168 V 332" class="as-brk"/>')
    out.append('<path d="M820,250 H 850" class="as-swap"/>')
    out.append('<polygon class="as-swap-tip" points="808,250 821,243 821,257"/>')
    out.append('<polygon class="as-swap-tip" points="858,250 845,243 845,257"/>')
    out.append(text(951, 124, "差し替えの候補", "as-cap2"))
    out.append(text(800, 414, "AI", "as-cap"))
    out.append(text(800, 436, "差し替えられる部品", "as-cap2"))
    vb = "0 20 1040 430"
else:
    g, _, front = grid(58, 290, 84, 12, 10, 44)
    out += g
    out.append(text(300, 492, "会社の記録", "as-cap"))
    out.append(text(300, 526, "箱はそのまま会社に残る", "as-cap2"))
    out.append('<path d="M300,542 V 576" class="as-cable"/>')
    out.append(rrect(200, 576, 200, 32, 8, "as-sock"))
    out.append(rrect(270, 594, 60, 10, 3, "as-slot"))
    out.append(text(420, 600, "つなぎ口", "as-cap2", "start"))
    out.append(rrect(284, 600, 32, 30, 4, "as-tab"))
    out.append(rrect(150, 626, 300, 110, 16, "as-ai"))
    out.append('<clipPath id="as-clip-sp"><rect x="150" y="626" width="300" height="110" rx="16"/></clipPath>')
    out.append('<rect x="150" y="626" width="300" height="12" class="as-ai-mark" clip-path="url(#as-clip-sp)"/>')
    out.append(text(300, 684, "Claude", "as-ai-name"))
    out.append(text(300, 718, "いま使っているAI", "as-ai-sub"))
    for n, name in enumerate(SPARES):
        x = 22 + n * 190
        out.append(rrect(x, 800, 176, 72, 14, "as-spare"))
        out.append(text(x + 88, 846, name, "as-spare-name"))
    out.append('<path d="M 300,792 V 750" class="as-swap"/>')
    out.append('<polygon class="as-swap-tip" points="300,740 290,756 310,756"/>')
    out.append(text(320, 778, "差し替え", "as-cap2", "start"))
    out.append(text(300, 924, "AI", "as-cap"))
    out.append(text(300, 958, "差し替えられる部品", "as-cap2"))
    vb = "0 20 600 960"

label = "会社の記録の9つの箱につなぎ口があり AIの部品を差している図。いまのAIはClaudeで ChatGPTやGeminiや次のAIに差し替えても 記録の箱はそのまま会社に残る"
cls = "as-svg as-sp-svg" if SP else "as-svg as-pc-svg"
print(f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}">\n' + "\n".join(out) + "\n</svg>")
