# トップの「AIは差し替えられる部品」の図（SVG）を作る。2つの軸の図のすぐ下に置く。
# 2026-12-15 本人「この整理の図にAIをつないでAIは切り替える部品みたいな図できる？」
# 同日の直し「同じ図が繰り返してる。マトリックスの図は2個目だから小さくしていい。左に図、右にAIでそのAIは切り替えられる感じを視覚化」
#   → 左の記録の箱は小さく記号なし
# 同日の直し「AIを変えられる視覚化がいまいち。車とかすいっちとか？メーター変えるとかそういう演出は？」
#   → 右は AI を選ぶダイヤル（ChatGPT・Claude・Gemini・次のAI）。つまみがゆっくり回ってつながるAIが替わり 箱の側は変わらない
#     動きは index.html の CSS（.as-knob と .as-p1〜4）。動きを減らす設定の人には Claude を指した止めた絵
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
    gx, cap_y = 161, 18
    dcx, RB, RK, TICK0, DOT, RL, LY, PW = 540, 82, 60, 14, 5, 128, 7, 7
else:
    g, rc, _ = grid(14, 220, 40, 6, 8, 20)
    gx, cap_y = 135, 40
    dcx, RB, RK, TICK0, DOT, RL, LY, PW = 372, 70, 50, 12, 6, 104, 9, 7
out += g
mid = rc[1]
out.append(text(gx, cap_y, "会社の正本", "as-cap"))
out.append(text(gx, cap_y + (32 if SP else 24), "箱はそのまま残る", "as-cap2"))
# 線とダイヤル（つまみを回すとつながるAIが替わる 箱の側は何も変わらない）
POS = [("ChatGPT", 30), ("Claude", 70), ("Gemini", 110), ("次のAI", 150)]
out.append(f'<path d="M{rc[0] + 6:.1f},{mid:.1f} H {dcx - RB + 2}" class="as-cable"/>')
out.append(f'<circle cx="{dcx}" cy="{mid}" r="{RB}" class="as-bezel"/>')
# 回せる範囲の弧と目盛り
a0, a1 = math.radians(18), math.radians(162)
rt = RB + TICK0 - 4
out.append(f'<path d="M{dcx + rt * math.sin(a0):.1f},{mid - rt * math.cos(a0):.1f} A {rt} {rt} 0 0 1 {dcx + rt * math.sin(a1):.1f},{mid - rt * math.cos(a1):.1f}" class="as-arc"/>')
for n, (name, deg) in enumerate(POS, 1):
    a = math.radians(deg)
    sx_, sy_ = math.sin(a), -math.cos(a)
    out.append(f'<circle cx="{dcx + (RB + TICK0) * sx_:.1f}" cy="{mid + (RB + TICK0) * sy_:.1f}" r="{DOT}" class="as-dot as-p{n}"/>')
    lx, ly = dcx + RL * sx_, mid + RL * sy_
    out.append(text(lx, ly + LY, name, f"as-lab as-p{n}", "start"))
# つまみ（真上を指す形で描き CSS で回す。止めた絵では Claude を指す）
out.append(f'<g class="as-knob">')
out.append(f'<circle cx="{dcx}" cy="{mid}" r="{RB}" fill="none"/>')
out.append(f'<circle cx="{dcx}" cy="{mid}" r="{RK}" class="as-knob-body"/>')
out.append(f'<rect x="{dcx - PW / 2:.1f}" y="{mid - RK + 8:.1f}" width="{PW}" height="{RK - 8:.1f}" rx="{PW / 2:.1f}" class="as-pointer"/>')
out.append(f'<polygon points="{dcx:.1f},{mid - RB + 3:.1f} {dcx - 9:.1f},{mid - RK - 1:.1f} {dcx + 9:.1f},{mid - RK - 1:.1f}" class="as-tip"/>')
out.append(f'<circle cx="{dcx}" cy="{mid}" r="{RK * 0.22:.1f}" class="as-knob-cap"/>')
out.append('</g>')
cx_cap = dcx + (60 if SP else 70)
out.append(text(cx_cap, cap_y, "AI", "as-cap"))
out.append(text(cx_cap, cap_y + (32 if SP else 24), "つまみを回して切り替える", "as-cap2"))
vb = "0 2 600 342" if SP else "0 -14 860 366"

label = "左に会社の正本として記録の9つの箱 右にAIを選ぶダイヤル。つまみはいまClaudeを指していて ChatGPTやGeminiや次のAIに回して切り替えても 記録の箱はそのまま残る"
cls = "as-svg as-sp-svg" if SP else "as-svg as-pc-svg"
print(f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}">\n' + "\n".join(out) + "\n</svg>")
