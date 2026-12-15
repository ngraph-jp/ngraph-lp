# トップの「2つの軸で整理する」の立体図（SVG）を作る。2026-12-15 本人「デザインテイスト整えてウェブサイトに載せる」
# 使い方: python3 scripts/fig_two_axes.py > /tmp/two_axes.svg  （index.html の fig:axes に貼る）
# 箱の高さ＝見る人の広さ。色は列（A 自社＝濃紺／B 相手＝墨グレー／C 一般＝金茶）。文字は SVG の座標の中に置く。
import math

C30, S30 = math.cos(math.radians(30)), 0.5
S, GAP = 120, 22
P = S + GAP
H = {0: 62, 1: 124, 2: 186}  # Z 個人 / Y 部署 / X 全社
ROWS = [("Z", "個人", "本人だけ"), ("Y", "部署", "その部署の人"), ("X", "全社", "全員が見る")]
COLS = [("A", "自社", "jisha"), ("B", "相手", "aite"), ("C", "一般", "gaibu")]
ITEMS = {
    (2, 0): "会社案内・就業規則", (2, 1): "取引先の住所・業種", (2, 2): "業界の動き・補助金",
    (1, 0): "売上・決まったこと", (1, 1): "単価・取引の状態", (1, 2): "部署で集めた資料",
    (0, 0): "働き方・頼み方の好み", (0, 1): "担当先のメモ", (0, 2): "自分で集めた情報",
}
# 列の色（上面・左の面・右の面・上面の文字）
PAL = {
    0: ("#dbe2ee", "#2a4170", "#1a2e52", "#1a2e52"),
    1: ("#e3e6ea", "#5b6675", "#46505c", "#2c343e"),
    2: ("#f3e9cf", "#c8a24a", "#a8862f", "#6f5412"),
}
OX, OY = 250, 400


def pt(a, v, h=0.0):
    return (OX + (a + v) * C30, OY + (a - v) * S30 - h)


def poly(pts, fill, extra=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}"{extra}/>'


out = []
# 床
m = 26
fl = [pt(-m, -m), pt(3 * P - GAP + m, -m), pt(3 * P - GAP + m, 3 * P - GAP + m), pt(-m, 3 * P - GAP + m)]
out.append(poly(fl, "#ffffff", ' stroke="rgba(22,32,44,.22)" stroke-width="1"'))
for k in (1, 2):
    g = k * P - GAP / 2
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" class="ax-grid"/>' % (*pt(g, -m), *pt(g, 3 * P - GAP + m)))
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" class="ax-grid"/>' % (*pt(-m, g), *pt(3 * P - GAP + m, g)))

boxes = sorted(((i, j) for i in range(3) for j in range(3)), key=lambda t: (t[0] - t[1], t[0]))
for i, j in boxes:
    a0, a1, v0, v1, h = i * P, i * P + S, j * P, j * P + S, H[j]
    top, left, right, ink = PAL[i]
    out.append(f'<g class="ax-box">')
    out.append(poly([pt(a0, v0), pt(a1, v0), pt(a1, v0, h), pt(a0, v0, h)], left))
    out.append(poly([pt(a1, v0), pt(a1, v1), pt(a1, v1, h), pt(a1, v0, h)], right))
    out.append(poly([pt(a0, v0, h), pt(a1, v0, h), pt(a1, v1, h), pt(a0, v1, h)], top, ' stroke="#fff" stroke-width="1.2" stroke-linejoin="round"'))
    cx, cy = pt((a0 + a1) / 2, (v0 + v1) / 2, h)
    code = f"{ROWS[j][0]}×{COLS[i][0]}"
    out.append(f'<text x="{cx:.1f}" y="{cy - 6:.1f}" class="ax-code" fill="{ink}">{code}</text>')
    out.append(f'<text x="{cx:.1f}" y="{cy + 15:.1f}" class="ax-item" fill="{ink}">{ITEMS[(j, i)]}</text>')
    out.append("</g>")

# 行（だれが見るか）のラベル：A列の左
for j, (k, name, sub) in enumerate(ROWS):
    x, y = pt(-170, j * P + S / 2)
    out.append(f'<text x="{x:.1f}" y="{y - 4:.1f}" class="ax-lab" text-anchor="end">{k} {name}</text>')
    out.append(f'<text x="{x:.1f}" y="{y + 16:.1f}" class="ax-sub" text-anchor="end">{sub}</text>')
x, y = pt(-170, S / 2)
out.append(f'<text x="{x:.1f}" y="{y + 52:.1f}" class="ax-cap" text-anchor="end">だれが見るか</text>')
out.append(f'<text x="{x:.1f}" y="{y + 72:.1f}" class="ax-cap2" text-anchor="end">フォルダで分ける</text>')

# 列（何の情報か）のラベル：手前の辺の外
for i, (k, name, icon) in enumerate(COLS):
    x, y = pt(i * P + S / 2, -48)
    out.append(f'<image href="/assets/brain/ill/icons/icon07_{icon}.png" x="{x - 64:.1f}" y="{y - 16:.1f}" width="30" height="30"/>')
    out.append(f'<text x="{x - 28:.1f}" y="{y + 7:.1f}" class="ax-lab">{k} {name}</text>')
x, y = pt(2 * P + S / 2, -48)
out.append(f'<text x="{x - 28:.1f}" y="{y + 44:.1f}" class="ax-cap">何の情報か</text>')
out.append(f'<text x="{x - 28:.1f}" y="{y + 64:.1f}" class="ax-cap2">ファイルの頭の印</text>')

# 高さの凡例
lx, ty, by = 40, 40, 200
out.append(f'<line x1="{lx}" y1="{by}" x2="{lx}" y2="{ty + 8}" class="ax-arrow"/>')
out.append(f'<polygon class="ax-tip" points="{lx},{ty} {lx - 6},{ty + 12} {lx + 6},{ty + 12}" fill="#46505c"/>')
out.append(f'<text x="{lx + 14}" y="{ty + 10}" class="ax-cap">箱の高さ</text>')
out.append(f'<text x="{lx + 14}" y="{ty + 30}" class="ax-cap2">見る人の広さ</text>')
out.append(f'<text x="{lx + 14}" y="{by - 4}" class="ax-sub">低いほど少ない</text>')

body = "\n".join(out)
print(f'<svg class="ax-svg" viewBox="0 0 1000 680" role="img" aria-label="だれが見るか（全社・部署・個人）と何の情報か（自社・相手・一般）の9つの箱。箱の高さは見る人の広さ">\n{body}\n</svg>')
