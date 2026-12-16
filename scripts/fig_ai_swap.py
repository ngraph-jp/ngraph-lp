# トップの2つの軸の図の続き（SVG）。上の図の床の手前の角から線が下りて 印刷機につながる。
# 2026-12-15 本人「この整理の図にAIをつないでAIは切り替える部品みたいな図できる？」
# 同日の直し「くるくるハンドルをまわして、そこから見積書とか設計図が出てくる演出はどう？」「マットがハンドルを小人として回す」
# 同日の直し「紙が印刷機からでてくる演出しっかり。マットもハンドル回してないやん。」
#   → 印刷機の右の側面に紙の出口 その先に受け皿。マットはハンドルを握る横向きの絵（画像AIで二軸の図のマットと同じ絵柄 胴・腕・脚の3枚）
#     ハンドルが1回転するたびに紙が1枚 出口から押し出されて受け皿に積み重なる（4回転で4枚 少し止まって また始め）
#     マットの腕は握り手と一緒に円を描く（胴は腰を軸に前後に揺れ 腕は肩を軸に上下する。握り手の位置から毎回計算）
# 同日の直し「マットが回すのテキストはいらない」
# 同日の直し「今のだとAIの切り替え装置。マルチAI切り替えツールをうってるみたいにみえる。図は一つにして上の図から線で引っ張ってきて印刷機に繋がってる構成。印刷機っていうテキストはいらない」
#   → 二つ目の箱 見出し AIを選ぶつまみ 説明の文字を外した。主役は上の記録の箱と 出てくる書類
#     箱の前に「AI」のプレート（同日 本人）。AIは印刷機の窓の中の小さな部品（名前の札がときどき入れ替わる）。入れ替わっても書類は出続ける
#     viewBox の横幅は上の図と同じ（pc 1170 / sp 980）。線は x=507（上の図の床の手前の角）から下りる
# 動きの CSS は SVG の中の <style> に入れる（pc と sp で位置が違うため）。色と大きさと AI の札の入れ替わりは index.html。
# 動きを減らす設定の人には止めた絵（札は Claude 書類は4枚とも積まれている）
# 同日の直し（本人 音声）「アウトプットしてある書類が 2つの軸に ヒュンヒュンインって入っていくアニメーション」「積み上がるみたいなイメージ」
#   → 受け皿に4枚たまったら 上から順に1枚ずつ 弧を描いて上の図の箱へ飛び 小さくなって箱の上に入る。入った箱が金色に光り 箱の上に紙が1枚積まれる
#     行き先: 見積書→Y×B（単価・取引の状態） 設計図→Y×C（部署で集めた資料） 議事録→Y×A（売上・決まったこと） お客さまへの返事→Z×B（担当先のメモ）
#     積まれた紙は3回り（PCYC×3）で3枚まで増えて 静かに消えて また始まる。飛ぶ紙と積まれた紙は この SVG の上へはみ出して描く（.as-svg は overflow:visible）
#     上の図と下の図は間を空けずに並ぶので 上の図の座標 y から YB（上の図の下の端）を引くと この図の座標になる
#     止めた絵では 箱の上に紙が2枚ずつ積まれ 受け皿から箱へ点線の弧が1本
# 同日の直し（本人 音声）「書類が出てくるパターンが3つか4つぐらいしかないから 全部のマスにそれぞれ入るぐらい あと権限とかも含めて」
#   → 書類を9種類にして 9つの箱に1枚ずつ入る。ハンドル1回転で1枚出て 受け皿で少し止まり 自分の箱へ飛ぶ（9回転で一回り）
#     紙の左の帯は「何の情報か」の色（A 紺 B 灰 C 金。上の図の箱と同じ） 紙の下の段に目の印と権限の札（本人だけ その部署の人 全員が見る。上の図の軸の言葉と同じ）
#     止めた絵では 受け皿の横に3枚（権限の3段階が1枚ずつ）
# 2026-12-16 スマホ幅390で札の文字が11pxを割り公開前の検査で止まった（AIの札 10.0px 見る人の札 9.3px）
#   → sp の AIの札 28→32 見る人の札 26→32（札の高さ 38→42 窓の高さ 46→52）。index.html の .as-sp-svg の大きさも同じ値に
# 使い方: python3 -I scripts/fig_ai_swap.py pc  /  python3 -I scripts/fig_ai_swap.py sp
#   index.html の fig:axes の中 2つの軸の図のすぐ下に貼る。他社AIはロゴを使わず名前の文字だけ。
import math
import sys

MODE = sys.argv[1] if len(sys.argv) > 1 else "pc"
SP = MODE == "sp"
C30 = math.cos(math.radians(30))
PAL = {
    0: ("#dbe2ee", "#2a4170", "#1a2e52"),
    1: ("#e3e6ea", "#5b6675", "#46505c"),
    2: ("#f3e9cf", "#c8a24a", "#a8862f"),
}
# 書類の名前と 入る箱 (列 i: A自社 B相手 C一般, 行 j: Z個人 Y部署 X全社)。出てくる順
JOBS = [("見積書", 1, 1), ("議事録", 0, 1), ("お客さまへの返事", 1, 0),
        ("社内のお知らせ", 0, 2), ("設計図", 2, 1), ("補助金のまとめ", 2, 2),
        ("自分の手順メモ", 0, 0), ("取引先の台帳", 1, 2), ("調べものメモ", 2, 0)]
NJ = len(JOBS)
SEE = ["本人だけ", "その部署の人", "全員が見る"]  # 行 j ごとの見る人（fig_two_axes.py の ROWS と同じ言葉）
STILL = [0, 2, 5]  # 止めた絵で受け皿の横に並べる書類（権限の3段階が1枚ずつ）
AIS = ["Claude", "ChatGPT", "Gemini"]  # 窓の中の札。index.html の as-ai の動きで入れ替わる
PCYC = 21   # 印刷の一回り：ハンドル9回転（18秒）で9枚 1枚ずつ自分の箱へ飛ぶ そのあと少し休む
WAIT, FLYDUR = 2.3, 1.1  # 1回転の始めから飛び立つまでの秒 飛ぶ長さ
TARGETS = [(i, j) for _, i, j in JOBS]
REV = 2     # ハンドル1回転の秒数
TH_S = 270  # 止めた絵のハンドルの角度（握り手が真上）
# マットの絵（matt-crank-*.webp）の元の大きさと 要の点（元の絵の座標）
MW, MH = 451, 967
HIP, SHO, HAND = (100.0, 430.0), (190.0, 262.0), (425.0, 293.0)
R_IMG = 70  # 握り手の回る半径（元の絵の座標）


def poly(pts, fill, extra=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}"{extra}/>'


def text(x, y, s, cls, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{s}</text>'


def rrect(x, y, w, h, r, cls):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" class="{cls}"/>'


def wire(d):
    """AIの力が流れる線（下に線 上に流れる点）"""
    return [f'<path d="{d}" class="as-cable"/>', f'<path d="{d}" class="as-flow"/>']


def printer(x, y, w, h, slot_cy, slot_h):
    """印刷機：上に紙の差し込み（線の右） 窓の中にAIの札 右の側面に紙の出口"""
    o = []
    for k, (dx, ang) in enumerate([(w * 0.52, -7), (w * 0.60, -3)]):
        sx, sy = x + dx, y - 26
        o.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{w * 0.34:.1f}" height="34" rx="2" class="as-feed" transform="rotate({ang} {sx + w * 0.17:.1f} {sy + 34:.1f})"/>')
    o.append(rrect(x, y, w, h, 14, "as-pr"))
    o.append(f'<path d="M{x:.1f},{y + 26:.1f} V {y + 14:.1f} Q {x:.1f},{y:.1f} {x + 14:.1f},{y:.1f} H {x + w - 14:.1f} Q {x + w:.1f},{y:.1f} {x + w:.1f},{y + 14:.1f} V {y + 26:.1f} Z" class="as-pr-lid"/>')
    wh = 52 if SP else 34
    wy = y + (48 if SP else 40)
    o.append(rrect(x + 12, wy, w - 24, wh, 7, "as-mc-win"))
    cx, cw, ch = x + 20, w - 40, wh - 12
    o.append(rrect(cx, wy + 6, cw, ch, 5, "as-chip"))
    fs = 32 if SP else 15
    for n, name in enumerate(AIS):
        o.append(text(cx + cw / 2, wy + 6 + ch / 2 + fs * 0.36, name, f"as-ai as-ai{n}"))
    # 箱の前に「AI」のプレート（本人 12-15「印刷機の箱にAIってプレート付けよう」）
    pw2, ph2 = (96, 50) if SP else (60, 30)
    py2 = wy + wh + (30 if SP else 22)
    o.append(rrect(x + w / 2 - pw2 / 2, py2, pw2, ph2, 6 if SP else 4, "as-plate"))
    o.append(text(x + w / 2, py2 + ph2 / 2 + (34 if SP else 20) * 0.36, "AI", "as-plate-t"))
    o.append(f'<rect x="{x + 14:.1f}" y="{y + h - 26:.1f}" width="{w - 28:.1f}" height="6" rx="3" class="as-pr-line"/>')
    o.append(rrect(x + w - 5, slot_cy - slot_h / 2, 10, slot_h, 4, "as-slot"))
    return o


def tray(x0, x1, y):
    return [f'<rect x="{x0:.1f}" y="{y:.1f}" width="{x1 - x0:.1f}" height="7" rx="3.5" class="as-tray"/>']


def wheel(hub, r):
    """ハンドル：回る輪と握り手。角度0で握り手は右。CSSで回す"""
    hx, hy = hub
    R = r + 9
    o = [f'<g class="as-wheel as-wheel-{MODE}">']
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{R:.1f}" class="as-wheel-rim"/>')
    for a in (0, 120, 240):
        t = math.radians(a + 60)
        o.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{hx + R * math.cos(t):.1f}" y2="{hy + R * math.sin(t):.1f}" class="as-spoke"/>')
    o.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{hx + r:.1f}" y2="{hy:.1f}" class="as-arm"/>')
    o.append(f'<circle cx="{hx + r:.1f}" cy="{hy:.1f}" r="{max(4.5, r * 0.42):.1f}" class="as-grip"/>')
    o.append("</g>")
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{max(4, r * 0.35):.1f}" class="as-hub"/>')
    return o


def matt(x0, top, hgt):
    """ハンドルを握るマット（胴・腕・脚の3枚）。手の位置＝ハンドルの軸。要の点を図の座標で返す"""
    k = hgt / MH
    w = MW * k
    pt = lambda p: (x0 + p[0] * k, top + p[1] * k)
    img = lambda n: f'<image href="/assets/brain/ill/matt-crank-{n}.webp" x="{x0:.1f}" y="{top:.1f}" width="{w:.1f}" height="{hgt:.1f}" preserveAspectRatio="none"/>'
    o = [img("legs"), f'<g class="as-torso as-torso-{MODE}">', img("torso"),
         f'<g class="as-arms as-arms-{MODE}">', img("arms"), "</g>", "</g>"]
    return o, pt(HIP), pt(SHO), pt(HAND), R_IMG * k


def rot(v, a):
    c, s = math.cos(a), math.sin(a)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def pose(th, H, S0, P, r, lean=0.6):
    """握り手が角度 th にあるとき 胴の傾き phi（腰が軸）と 腕の回り a・伸び s（肩が軸）"""
    T = (P[0] + r * math.cos(th), P[1] + r * math.sin(th))
    phi = lean * r * math.cos(th) / math.hypot(S0[0] - H[0], S0[1] - H[1])
    d = rot((T[0] - H[0], T[1] - H[1]), -phi)
    v = (H[0] + d[0] - S0[0], H[1] + d[1] - S0[1])
    v0 = (P[0] - S0[0], P[1] - S0[1])
    a = math.atan2(v[1], v[0]) - math.atan2(v0[1], v0[0])
    return math.degrees(phi), math.degrees(a), math.hypot(*v) / math.hypot(*v0)


def paper(n, x, y, w, h, job, fs, cls=None):
    """書類1枚：左の帯（何の情報かの色） 上の段に名前 下の段に「見る人」と権限の札"""
    name, i, j = job
    f = 14 if not SP else 18
    d = f"M{x:.1f},{y:.1f} H {x + w - f:.1f} L {x + w:.1f},{y + f:.1f} V {y + h:.1f} H {x:.1f} Z"
    o = [f'<g class="{cls or f"as-paper as-pp{n}-{MODE}"}">']
    o.append(f'<path d="{d}" class="as-sheet"/>')
    o.append(f'<path d="M{x + w - f:.1f},{y:.1f} V {y + f:.1f} H {x + w:.1f}" class="as-sheet-fold"/>')
    if SP:
        lx, bw, pad, nb, sfs, cy0, ch, ew = x + 20, 5, 14, 46, 32, 60, 42, 26
    else:
        lx, bw, pad, nb, sfs, cy0, ch, ew = x + 12, 4, 10, 26, 13, 36, 20, 14
    o.append(f'<rect x="{lx:.1f}" y="{y + pad:.1f}" width="{bw}" height="{h - 2 * pad:.1f}" rx="2" class="as-sheet-mark as-mk{i}"/>')
    tx = lx + bw + (12 if SP else 9)
    o.append(text(tx, y + nb, name, "as-job-name", "start"))
    # 権限の札：目の印（見る人）と 見られる人の言葉
    pd = 12 if SP else 7
    cw = pd + ew + pd * 0.6 + len(SEE[j]) * sfs + pd
    cyc = y + cy0 + ch / 2
    o.append(rrect(tx, y + cy0, cw, ch, ch / 2, "as-see"))
    ex, eh = tx + pd + ew / 2, ew * 0.56
    o.append(f'<path d="M{ex - ew / 2:.1f},{cyc:.1f} Q {ex:.1f},{cyc - eh:.1f} {ex + ew / 2:.1f},{cyc:.1f} Q {ex:.1f},{cyc + eh:.1f} {ex - ew / 2:.1f},{cyc:.1f} Z" class="as-eye"/>')
    o.append(f'<circle cx="{ex:.1f}" cy="{cyc:.1f}" r="{eh * 0.42:.1f}" class="as-see"/>')
    o.append(text(tx + pd + ew + pd * 0.6, cyc + sfs * 0.36, SEE[j], "as-see-t", "start"))
    o.append("</g>")
    return o


def anim_css(H, S0, P, r, papers, takeoff):
    """この図だけの動き。papers は (隠れた所からの dx, 出口の高さまでの dy) を書類の数だけ"""
    beta = math.degrees(math.atan2(P[1] - S0[1], P[0] - S0[0]))

    def tr(th_deg):
        phi, al, s = pose(math.radians(th_deg), H, S0, P, r)
        return (f"rotate({phi:.2f}deg)", f"rotate({beta + al:.2f}deg) scale({s:.3f},1) rotate({-beta:.2f}deg)")

    t0, a0 = tr(TH_S)
    css = [
           f".as-torso-{MODE}{{transform-box:view-box;transform-origin:{H[0]:.1f}px {H[1]:.1f}px;transform:{t0}}}",
           f".as-arms-{MODE}{{transform-box:view-box;transform-origin:{S0[0]:.1f}px {S0[1]:.1f}px;transform:{a0}}}",
           f".as-wheel-{MODE}{{transform-box:view-box;transform-origin:{P[0]:.1f}px {P[1]:.1f}px;transform:rotate({TH_S}deg)}}"]
    end = NJ * REV / PCYC * 100  # 9回転が終わる所（%）
    steps = 12 * NJ
    kt, ka = [], []
    for i in range(steps + 1):
        pc = i / steps * end
        t, ar = tr(TH_S + i * 30)
        kt.append(f"{pc:.2f}%{{transform:{t}}}")
        ka.append(f"{pc:.2f}%{{transform:{ar}}}")
    kt.append(f"100%{{transform:{t0}}}")
    ka.append(f"100%{{transform:{a0}}}")
    css.append(f"@keyframes as-lean-{MODE}{{{''.join(kt)}}}")
    css.append(f"@keyframes as-reach-{MODE}{{{''.join(ka)}}}")
    css.append(f"@keyframes as-spin-{MODE}{{0%{{transform:rotate({TH_S}deg)}}{end:.2f}%,100%{{transform:rotate({TH_S + 360 * NJ}deg)}}}}")
    run = ["@media (prefers-reduced-motion:no-preference){",
           f".as-torso-{MODE}{{animation:as-lean-{MODE} {PCYC}s linear infinite}}",
           f".as-arms-{MODE}{{animation:as-reach-{MODE} {PCYC}s linear infinite}}",
           f".as-wheel-{MODE}{{animation:as-spin-{MODE} {PCYC}s linear infinite}}"]
    rv = REV / PCYC * 100
    for n, (hx, sy) in enumerate(papers):
        s0 = n * rv
        s1, s2 = s0 + rv * 0.55, s0 + rv * 0.85
        hid = f"translate({hx:.0f}px,{sy:.0f}px)"
        pre = f"0%,{s0:.2f}%{{transform:{hid};opacity:1}}" if n else f"0%{{transform:{hid};opacity:1}}"
        css.append(f"@keyframes as-out{n}-{MODE}{{{pre}{s1:.2f}%{{transform:translate(0px,{sy:.0f}px)}}"
                   f"{s2:.2f}%,{takeoff[n]:.2f}%{{transform:translate(0px,0px);opacity:1}}{takeoff[n] + 0.01:.2f}%,99.9%{{transform:translate(0px,0px);opacity:0}}"
                   f"100%{{transform:{hid};opacity:0}}}}")
        run.append(f".as-pp{n}-{MODE}{{animation:as-out{n}-{MODE} {PCYC}s cubic-bezier(.35,.6,.35,1) infinite}}")
    return css, run


out = []
X0 = 507  # 上の図の床の手前の角
if not SP:
    W = 1170
    pw_, ph_ = 150, 206
    px_, py_ = X0 - pw_ * 0.3, 74
    slot_cy = py_ + 66
    sw, sh = 256, 64
    out += wire(f"M{X0},0 V {py_}")
    out += printer(px_, py_, pw_, ph_, slot_cy, sh + 10)
    floor = py_ + ph_
    HM = 158
    k = HM / MH
    mx0 = px_ - HAND[0] * k
    m_o, H, S0, P, r = matt(mx0, floor - HM, HM)
    out += wheel(P, r)
    out += m_o
    sx = px_ + pw_ + 8
    out += tray(px_ + pw_, sx + sw + 24, floor)
    y0 = floor - 2 - sh
    ys_still = [y0 - (sh + 8) * k for k in range(3)]
    fs = 17
    vb = f"0 0 {W} {floor + 14:.0f}"
else:
    W = 980
    pw_, ph_ = 200, 300
    px_, py_ = X0 - pw_ * 0.3, 86
    slot_cy = py_ + 92
    sw, sh = 310, 112
    out += wire(f"M{X0},0 V {py_}")
    out += printer(px_, py_, pw_, ph_, slot_cy, sh + 10)
    floor = py_ + ph_
    HM = 300
    k = HM / MH
    mx0 = px_ - HAND[0] * k
    m_o, H, S0, P, r = matt(mx0, floor - HM, HM)
    out += wheel(P, r)
    out += m_o
    sx = px_ + pw_ + 10
    out += tray(px_ + pw_, W - 2, floor)
    y0 = floor - 2 - sh
    ys_still = [y0 - (sh + 10) * k for k in range(3)]
    fs = 32
    vb = f"0 0 {W} {floor + 16:.0f}"
out.append(f'<clipPath id="as-clip-{MODE}"><rect x="{px_ + pw_:.1f}" y="0" width="{W - px_ - pw_:.1f}" height="1000"/></clipPath>')
out.append(f'<g clip-path="url(#as-clip-{MODE})">')
papers = []
for n in range(NJ):  # 動く絵の書類：みな受け皿の同じ所に出て そこから飛ぶ
    out += paper(n, sx, y0, sw, sh, JOBS[n], fs)
    papers.append((-(sw + 14 + (sx - px_ - pw_)), slot_cy - (y0 + sh / 2)))
out.append("</g>")
for k, n in enumerate(STILL):  # 止めた絵の書類（動く絵では隠す）
    out += paper(n, sx, ys_still[k], sw, sh, JOBS[n], fs, cls="as-still")

# ── 書類が上の記録の箱へ飛んで 箱の上に積み上がる ──
# 上の図の座標（scripts/fig_two_axes.py と同じ値）。この図の y=0 は上の図の下の端 YB
AX_OX, AX_OY, AX_S, AX_P = 190, 440, 110, 128
AX_H = {0: 56, 1: 112, 2: 168}
YB = 790 if SP else 660


def apt(a, v, h=0.0):
    return (AX_OX + (a + v) * C30, AX_OY + (a - v) * 0.5 - h - YB)


FP, INSET, TH = (38, 3, 8) if SP else (24, 6, 4)  # 積む紙の大きさ 箱の奥の角からの距離 1枚の厚み
SUPER = 3 * PCYC
order = list(range(NJ))  # 出た順に飛ぶ
t_off = {n: n * REV + WAIT for n in order}
t_land = {n: t_off[n] + FLYDUR for n in order}
pct = lambda t, cyc=PCYC: t / cyc * 100


def sheet_layer(i, j, k):
    """箱 (i, j) の上 k 枚目の紙（奥の角の近く。少しずつずらして積む）。上の面の点と中心を返す"""
    a0, v1, h = i * AX_P, j * AX_P + AX_S, AX_H[j]
    da = INSET + (2 if k % 2 else 0)
    dv = INSET + (1 if k == 2 else 0)
    hb, ht = h + k * TH, h + (k + 1) * TH
    q = [(a0 + da, v1 - dv - FP), (a0 + da + FP, v1 - dv - FP), (a0 + da + FP, v1 - dv), (a0 + da, v1 - dv)]
    top = [apt(a, v, ht) for a, v in q]
    # 見える側面：手前の2辺（a が大きい辺 と v が小さい辺）
    sideR = [apt(*q[1], ht), apt(*q[2], ht), apt(*q[2], hb), apt(*q[1], hb)]
    sideL = [apt(*q[0], ht), apt(*q[1], ht), apt(*q[1], hb), apt(*q[0], hb)]
    cx = sum(x for x, _ in top) / 4
    cy = sum(y for _, y in top) / 4
    return top, sideL, sideR, (cx, cy)


def face(i, j):
    a0, a1, v0, v1, h = i * AX_P, i * AX_P + AX_S, j * AX_P, j * AX_P + AX_S, AX_H[j]
    return [apt(a0, v0, h), apt(a1, v0, h), apt(a1, v1, h), apt(a0, v1, h)]


extra_css, extra_run = [], []
# 入った箱が光る
for n in order:
    i, j = TARGETS[n]
    out.append(poly(face(i, j), "#c8a24a", f' class="as-glow as-glow{n}-{MODE}"'))
    L = pct(t_land[n])
    extra_css.append(f"@keyframes as-glow{n}-{MODE}{{0%,{L - 1:.2f}%{{opacity:0}}{L:.2f}%{{opacity:.42}}{L + 7:.2f}%,100%{{opacity:0}}}}")
    extra_run.append(f".as-glow{n}-{MODE}{{animation:as-glow{n}-{MODE} {PCYC}s linear infinite}}")
# 箱の上に積まれた紙（3回りで3枚）
for n in order:
    i, j = TARGETS[n]
    for k in range(3):
        top, sL, sR, _ = sheet_layer(i, j, k)
        c = f"as-stack as-st{n}{k}-{MODE}" + (" as-st-late" if k == 2 else "")
        out.append(f'<g class="{c}">' + poly(sL, "#e6e9ee") + poly(sR, "#d4d9e0") +
                   poly(top, "#ffffff", ' stroke="#b9c0ca" stroke-width="1" stroke-linejoin="round"') + "</g>")
        A = pct(k * PCYC + t_land[n], SUPER)
        extra_css.append(f"@keyframes as-st{n}{k}-{MODE}{{0%,{A - 0.05:.2f}%{{opacity:0;transform:translateY(-14px)}}"
                         f"{A + 0.9:.2f}%,96%{{opacity:1;transform:none}}100%{{opacity:0;transform:none}}}}")
        extra_run.append(f".as-st{n}{k}-{MODE}{{animation:as-st{n}{k}-{MODE} {SUPER}s ease-out infinite}}")

# 止めた絵だけに見せる 受け皿から箱への点線の弧（動く絵では隠す）
st0 = (sx + sw / 2, ys_still[2])
en0 = sheet_layer(*TARGETS[STILL[2]], 2)[3]
c1 = ((st0[0] + en0[0]) / 2 + 60, en0[1] - 90)
out.append(f'<path d="M{st0[0]:.1f},{st0[1] - 6:.1f} Q {c1[0]:.1f},{c1[1]:.1f} {en0[0]:.1f},{en0[1] - 10:.1f}" class="as-trail"/>')
tx, ty = en0[0] - c1[0], en0[1] - 10 - c1[1]
tl = math.hypot(tx, ty)
ux, uy = tx / tl, ty / tl
ah = 16 if SP else 10
tipx, tipy = en0[0], en0[1] - 10
out.append(poly([(tipx, tipy), (tipx - ux * ah - uy * ah * 0.6, tipy - uy * ah + ux * ah * 0.6),
                 (tipx - ux * ah + uy * ah * 0.6, tipy - uy * ah - ux * ah * 0.6)], "#c8a24a", ' class="as-trail-tip"'))

# 飛ぶ紙（受け皿の紙と同じ絵。飛び立つ瞬間に入れ替わる）
for n in order:
    y = y0
    cx0, cy0 = sx + sw / 2, y + sh / 2
    ex, ey = sheet_layer(*TARGETS[n], 1)[3]
    c1 = ((cx0 + ex) / 2 + (40 if SP else 30), ey - (150 if SP else 110))
    out += paper(n, sx, y, sw, sh, JOBS[n], fs, cls=f"as-fly as-fly{n}-{MODE}")
    T0, T1 = pct(t_off[n]), pct(t_land[n])
    kf = [f"0%,{T0 - 0.01:.2f}%{{opacity:0;transform:none}}"]
    steps = 12
    for q in range(steps + 1):
        u = q / steps
        e = 2 * u * u if u < .5 else 1 - 2 * (1 - u) ** 2
        bx = (1 - e) ** 2 * cx0 + 2 * (1 - e) * e * c1[0] + e * e * ex
        by = (1 - e) ** 2 * cy0 + 2 * (1 - e) * e * c1[1] + e * e * ey
        sc = 1 - 0.82 * e
        rt = -14 * math.sin(math.pi * e)
        op = 1 if u < .82 else max(0.0, 1 - (u - .82) / .18)
        kf.append(f"{T0 + (T1 - T0) * u:.2f}%{{opacity:{op:.2f};transform:translate({bx - cx0:.1f}px,{by - cy0:.1f}px) rotate({rt:.1f}deg) scale({sc:.3f})}}")
    kf.append(f"{T1 + 0.01:.2f}%,100%{{opacity:0;transform:none}}")
    extra_css.append(f".as-fly{n}-{MODE}{{transform-box:view-box;transform-origin:{cx0:.1f}px {cy0:.1f}px}}")
    extra_css.append(f"@keyframes as-fly{n}-{MODE}{{{''.join(kf)}}}")
    extra_run.append(f".as-fly{n}-{MODE}{{animation:as-fly{n}-{MODE} {PCYC}s linear infinite}}")

css, run = anim_css(H, S0, P, r, papers, {n: pct(t_off[n]) for n in order})
style = "<style>" + "".join(css + extra_css + run + extra_run) + "}</style>"

label = ("上の記録の箱から線が下りて印刷機につながる図。印刷機の窓の中にAIの札があり Claude ChatGPT Gemini と入れ替わる。"
         "マットの小人が横のハンドルを握って回すと 1回転ごとに書類が出口から1枚ずつ出て 上の9つの箱のどれかへ飛んで入り 箱の上に積み上がる。"
         "書類は9種類で 見積書はY×B 議事録はY×A お客さまへの返事はZ×B 社内のお知らせはX×A 設計図はY×C 補助金のまとめはX×C 自分の手順メモはZ×A 取引先の台帳はX×B 調べものメモはZ×C に入る。"
         "どの書類にも見る人の札が付いていて 本人だけ その部署の人 全員が見る のどれかが書いてある。"
         "AIが入れ替わっても 同じ記録から同じ書類が出て 記録に戻って会社の資産として貯まっていく")
cls = "as-svg as-sp-svg" if SP else "as-svg as-pc-svg"
print(f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}">\n{style}\n' + "\n".join(out) + "\n</svg>")
