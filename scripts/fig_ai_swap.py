# トップの「AIは差し替えられる部品」の図（SVG）を作る。2つの軸の図のすぐ下に置く。
# 2026-12-15 本人「この整理の図にAIをつないでAIは切り替える部品みたいな図できる？」
# 同日の直し「同じ図が繰り返してる。マトリックスの図は2個目だから小さくしていい。左に図、右にAIでそのAIは切り替えられる感じを視覚化」
#   → 左の記録の箱は小さく記号なし。右は AI の部品を縦に並べ 真ん中の1つだけがつなぎ口に差さっている（上下に切り替える）
# 使い方: python3 -I scripts/fig_ai_swap.py pc  /  python3 -I scripts/fig_ai_swap.py sp
#   pc と sp は同じ並び（左に小さな記録の箱→つなぎ口→右にAIの部品の列）。sp は文字を大きくする。index.html の fig:aiswap に貼る。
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


def poly(pts, fill, extra=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}"{extra}/>'


def text(x, y, s, cls, anchor="middle", fill=None):
    f = f' fill="{fill}"' if fill else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}"{f}>{s}</text>'


def grid(ox, oy, s, gap, m, hs, codes=False):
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
        if codes:
            o.append(text(cx, cy + (9 if SP else 5), f"{ROWS[j]}×{COLS[i]}", "as-code", fill=ink))
    return o, pt(L + m, L + m), pt(L + m, -m)


def rrect(x, y, w, h, r, cls):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" class="{cls}"/>'


out = []
# 左：記録の箱（2回目の登場なので小さく 記号なし）。右：AIの部品が縦に3つ 真ん中だけ差さっている
if not SP:
    g, rc, _ = grid(40, 210, 40, 6, 8, 20)
    gx, gy0, gy1, cap_y, sx, cx0, cw, ch, gap = 161, 0, 0, 380, 392, 436, 240, 76, 14
    name_y, sub_y = 34, 58
else:
    g, rc, _ = grid(14, 220, 40, 6, 8, 20)
    gx, cap_y, sx, cx0, cw, ch, gap = 135, 424, 282, 314, 240, 96, 12
    name_y, sub_y = 46, 78
out += g
mid = rc[1]
out.append(text(gx, cap_y, "会社の記録", "as-cap"))
out.append(text(gx, cap_y + (32 if SP else 24), "箱はそのまま残る", "as-cap2"))
# 線とつなぎ口
out.append(f'<path d="M{rc[0] + 6:.1f},{mid:.1f} H {sx}" class="as-cable"/>')
out.append(rrect(sx, mid - 42, 28, 84, 8, "as-sock"))
out.append(rrect(sx + 14, mid - 22, 8, 44, 3, "as-slot"))
out.append(rrect(sx + 22, mid - 14, cx0 - sx - 18, 28, 4, "as-tab"))
# AIの部品の列（上と下は差し替えの候補 真ん中が差さっているAI）
cards = [("ChatGPT", -1), ("Claude", 0), ("Gemini", 1)]
for name, k in cards:
    y = mid - ch / 2 + k * (ch + gap)
    if k == 0:
        out.append(f'<clipPath id="as-clip-{MODE}"><rect x="{cx0}" y="{y:.1f}" width="{cw}" height="{ch}" rx="14"/></clipPath>')
        out.append(rrect(cx0, y, cw, ch, 14, "as-ai"))
        out.append(f'<rect x="{cx0}" y="{y:.1f}" width="10" height="{ch}" class="as-ai-mark" clip-path="url(#as-clip-{MODE})"/>')
        out.append(text(cx0 + cw / 2 + 5, y + name_y, name, "as-ai-name"))
        out.append(text(cx0 + cw / 2 + 5, y + sub_y, "いま使っているAI", "as-ai-sub"))
    else:
        out.append(rrect(cx0, y, cw, ch, 14, "as-spare"))
        out.append(text(cx0 + cw / 2, y + ch / 2 + (10 if SP else 6), name, "as-spare-name"))
# 上下に切り替える矢印
ax = cx0 + cw + (22 if SP else 30)
top, bot = mid - ch * 1.5 - gap + 10, mid + ch * 1.5 + gap - 10
out.append(f'<path d="M{ax},{top + 12:.1f} V {bot - 12:.1f}" class="as-swap"/>')
out.append(f'<polygon class="as-swap-tip" points="{ax},{top:.1f} {ax - 8},{top + 14:.1f} {ax + 8},{top + 14:.1f}"/>')
out.append(f'<polygon class="as-swap-tip" points="{ax},{bot:.1f} {ax - 8},{bot - 14:.1f} {ax + 8},{bot - 14:.1f}"/>')
if not SP:
    out.append(text(ax + 16, mid - 4, "切り替え", "as-cap", "start"))
    out.append(text(ax + 16, mid + 18, "上下に差し替える", "as-cap2", "start"))
out.append(text(cx0 + cw / 2, cap_y, "AI", "as-cap"))
out.append(text(cx0 + cw / 2, cap_y + (32 if SP else 24), "差し替えられる部品", "as-cap2"))
vb = "0 50 600 420" if SP else "0 40 860 370"

label = "左に会社の記録の9つの箱 右にAIの部品が縦に3つ並んだ図。真ん中のClaudeがつなぎ口に差さっていて 上のChatGPTや下のGeminiに切り替えても 記録の箱はそのまま残る"
cls = "as-svg as-sp-svg" if SP else "as-svg as-pc-svg"
print(f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}">\n' + "\n".join(out) + "\n</svg>")
