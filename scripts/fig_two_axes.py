# トップの「会社の記録は2つの軸で整理する」立体図（SVG）を作る。
# 2026-12-15 本人「デザインテイスト整えてウェブサイトに載せる」→ 同日「ABCXYZが一緒にかかれてないといみない。俺のマットのキャラはグラフの周りに小人化しているイメージに」
# 使い方: python3 -I scripts/fig_two_axes.py pc  /  python3 -I scripts/fig_two_axes.py sp
#   pc はPC用（吹き出しも図の中）、sp はスマホ用（文字を大きく・箱の中は記号だけ・吹き出しはHTML）。index.html の fig:axes に貼る。
# 軸は手前の2辺に置く。左手前の辺＝何の情報か（A 自社・B 相手・C 一般）、右手前の辺＝だれが見るか（Z 個人・Y 部署・X 全社）。2つの軸は手前の角で出会う。
# 箱の高さ＝見る人の広さ（右の角に縦の軸を描く）。色は列（A 濃紺／B 墨グレー／C 金茶）。文字は SVG の座標の中に置く（画像に焼かない）。
import math
import sys

MODE = sys.argv[1] if len(sys.argv) > 1 else "pc"
SP = MODE == "sp"
C30 = math.cos(math.radians(30))
S, GAP, M = 110, 18, 22
P = S + GAP
L = 3 * P - GAP
H = {0: 56, 1: 112, 2: 168}  # Z 個人 / Y 部署 / X 全社
ROWS = [("Z", "個人", "本人だけ"), ("Y", "部署", "その部署の人"), ("X", "全社", "全員が見る")]
COLS = [("A", "自社", "jisha"), ("B", "相手", "aite"), ("C", "一般", "gaibu")]
ITEMS = {
    (2, 0): "会社案内・就業規則", (2, 1): "取引先の住所・業種", (2, 2): "業界の動き・補助金",
    (1, 0): "売上・決まったこと", (1, 1): "単価・取引の状態", (1, 2): "部署で集めた資料",
    (0, 0): "働き方・頼み方の好み", (0, 1): "担当先のメモ", (0, 2): "自分で集めた情報",
}
PAL = {  # 上面・手前左の面・手前右の面・上面の文字
    0: ("#dbe2ee", "#2a4170", "#1a2e52", "#1a2e52"),
    1: ("#e3e6ea", "#5b6675", "#46505c", "#2c343e"),
    2: ("#f3e9cf", "#c8a24a", "#a8862f", "#6f5412"),
}
AXIS = "#46505c"
OX, OY = 190, 440


def pt(a, v, h=0.0):
    return (OX + (a + v) * C30, OY + (a - v) * 0.5 - h)


def poly(pts, fill, extra=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}"{extra}/>'


def line(p, q, cls):
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" class="{cls}"/>'


def text(x, y, s, cls, anchor="start", fill=None):
    f = f' fill="{fill}"' if fill else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}"{f}>{s}</text>'


out = []
# 床と目地
fl = [pt(-M, -M), pt(L + M, -M), pt(L + M, L + M), pt(-M, L + M)]
out.append(poly(fl, "#ffffff", ' stroke="rgba(22,32,44,.18)" stroke-width="1"'))
for k in (1, 2):
    g = k * P - GAP / 2
    out.append(line(pt(g, -M), pt(g, L + M), "ax-grid"))
    out.append(line(pt(-M, g), pt(L + M, g), "ax-grid"))

# 2つの軸（手前の2辺の外）。手前の角で出会う
D = 16
corner = pt(L + M + D, -M - D)
out.append(f'<polyline points="{pt(-M, -M - D)[0]:.1f},{pt(-M, -M - D)[1]:.1f} {corner[0]:.1f},{corner[1]:.1f} {pt(L + M + D, L + M)[0]:.1f},{pt(L + M + D, L + M)[1]:.1f}" class="ax-axis"/>')
for i in range(3):
    c = i * P + S / 2
    out.append(line(pt(c, -M - D), pt(c, -M - D - 8), "ax-axis"))
    out.append(line(pt(L + M + D, c), pt(L + M + D + 8, c), "ax-axis"))

# 箱（奥から手前へ）
boxes = sorted(((i, j) for i in range(3) for j in range(3)), key=lambda t: (t[0] - t[1], t[0]))
for i, j in boxes:
    a0, a1, v0, v1, h = i * P, i * P + S, j * P, j * P + S, H[j]
    top, left, right, ink = PAL[i]
    out.append('<g class="ax-box">')
    out.append(poly([pt(a0, v0), pt(a1, v0), pt(a1, v0, h), pt(a0, v0, h)], left))
    out.append(poly([pt(a1, v0), pt(a1, v1), pt(a1, v1, h), pt(a1, v0, h)], right))
    out.append(poly([pt(a0, v0, h), pt(a1, v0, h), pt(a1, v1, h), pt(a0, v1, h)], top, ' stroke="#fff" stroke-width="1.2" stroke-linejoin="round"'))
    cx, cy = pt((a0 + a1) / 2, (v0 + v1) / 2, h)
    code = f"{ROWS[j][0]}×{COLS[i][0]}"
    if SP:
        out.append(text(cx, cy + 11, code, "ax-code", "middle", ink))
    else:
        out.append(text(cx, cy - 5, code, "ax-code", "middle", ink))
        out.append(text(cx, cy + 15, ITEMS[(j, i)], "ax-item", "middle", ink))
    out.append("</g>")

# 何の情報か（左手前の辺）
for i, (k, name, icon) in enumerate(COLS):
    x, y = pt(i * P + S / 2, -M - D - 40)
    iw = 40 if SP else 28
    tw = (3.4 if SP else 3.4) * (34 if SP else 17)
    out.append(f'<image href="/assets/brain/ill/icons/icon07_{icon}.png" x="{x - tw / 2 - iw - 4:.1f}" y="{y - iw / 2 - (6 if SP else 4):.1f}" width="{iw}" height="{iw}"/>')
    out.append(text(x - tw / 2, y + (6 if SP else 2), f"{k} {name}", "ax-lab"))
# だれが見るか（右手前の辺）
for j, (k, name, sub) in enumerate(ROWS):
    x, y = pt(L + M + D + 22, j * P + S / 2)
    out.append(text(x, y + (10 if SP else 0), f"{k} {name}", "ax-lab"))
    if not SP:
        out.append(text(x, y + 19, sub, "ax-sub"))

# 軸の名前
if SP:
    out.append(text(150, 712, "何の情報か", "ax-cap", "middle"))
    out.append(text(800, 712, "だれが見るか", "ax-cap", "middle"))
else:
    out.append(text(160, 606, "何の情報か", "ax-cap", "middle"))
    out.append(text(160, 626, "ファイルの頭の印", "ax-cap2", "middle"))
    out.append(text(950, 586, "だれが見るか", "ax-cap", "middle"))
    out.append(text(950, 606, "フォルダで分ける", "ax-cap2", "middle"))


# 箱の高さの軸（右の角から上へ）。高さ＝見る人の広さ
rx, ry = pt(L + M + D, L + M)
rx += 18
tops = [ry - H[0], ry - H[1], ry - H[2]]
out.append(line((rx, ry), (rx, tops[2] - 34), "ax-axis"))
out.append(f'<polygon class="ax-tipv" points="{rx:.1f},{tops[2] - 46:.1f} {rx - 6:.1f},{tops[2] - 32:.1f} {rx + 6:.1f},{tops[2] - 32:.1f}"/>')
for t in tops:
    out.append(line((rx - 6, t), (rx + 6, t), "ax-axis"))
if SP:
    out.append(text(rx + 16, ry - 4, "少", "ax-tick"))
    out.append(text(rx + 16, tops[2] + 12, "多", "ax-tick"))
    out.append(text(480, 768, "箱の高さ＝見る人の広さ", "ax-cap", "middle"))
else:
    out.append(text(rx + 14, ry - 2, "少ない", "ax-tick"))
    out.append(text(rx + 14, tops[2] + 5, "多い", "ax-tick"))
    out.append(text(rx - 12, tops[2] - 52, "箱の高さ", "ax-cap", "end"))
    out.append(text(rx - 12, tops[2] - 32, "見る人の広さ", "ax-cap2", "end"))


# 小人の2人（グラフの周り）と吹き出し
def person(name, x, foot, hgt, w_over_h):
    w = hgt * w_over_h
    return f'<image href="/assets/brain/ill/mini-{name}.webp" x="{x:.1f}" y="{foot - hgt:.1f}" width="{w:.1f}" height="{hgt:.1f}"/>'


def bubble(x, y, w, lines, tail):
    h = 30 + 21 * (len(lines) - 1) + 12
    tx, ty = tail
    s = [f'<g class="ax-bub"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>']
    s.append(f'<polygon points="{tx - 9},{y + h - 1} {tx + 9},{y + h - 1} {tx + (6 if tx < x + w / 2 else -6)},{ty}"/>')
    s.append(f'<line x1="{tx - 8}" y1="{y + h - .5}" x2="{tx + 8}" y2="{y + h - .5}" class="ax-bub-gap"/>')
    s.append("</g>")
    for n, t in enumerate(lines):
        s.append(text(x + 16, y + 26 + 21 * n + (2 if n else 0), t, "ax-say-b" if n == 0 else "ax-say-s"))
    return "\n".join(s)


SH_R, MT_R = 105 / 330, 111 / 330
if SP:
    out.append(person("shingo", 40, 300, 170, SH_R))
    out.append(person("matt", 790, 190, 160, MT_R))
else:
    out.append(person("shingo", 52, 452, 172, SH_R))
    out.append(text(52 + 172 * SH_R / 2, 474, "髙橋", "ax-name", "middle"))
    out.append(bubble(18, 140, 236, ["迷ったら見る人が少ない方へ", "低い箱に入れておけば", "あとから広げられる"], (98, 270)))
    out.append(person("matt", 990, 452, 178, MT_R))
    out.append(text(990 + 178 * MT_R / 2, 474, "Matt", "ax-name", "middle"))
    out.append(bubble(896, 120, 252, ["見る人はフォルダの共有で守る", "印を付け間違えても", "見える人は変わらない"], (1040, 262)))

vb = "0 30 980 760" if SP else "0 60 1170 600"
label = "だれが見るか（Z 個人・Y 部署・X 全社）と何の情報か（A 自社・B 相手・C 一般）の2つの軸で9つの箱に分けた図。箱の高さは見る人の広さ"
cls = "ax-svg ax-sp-svg" if SP else "ax-svg ax-pc-svg"
print(f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}">\n' + "\n".join(out) + "\n</svg>")
