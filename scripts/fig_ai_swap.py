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
JOBS = ["見積書", "設計図", "議事録", "お客さまへの返事"]
AIS = ["Claude", "ChatGPT", "Gemini"]  # 窓の中の札。index.html の as-ai の動きで入れ替わる
PCYC = 12   # 印刷の一回り：ハンドル4回転（8秒）で4枚 そのあと少し止まって消える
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


def printer(x, y, w, h, slot_cy):
    """印刷機：上に紙の差し込み（線の右） 窓の中にAIの札 右の側面に紙の出口"""
    o = []
    for k, (dx, ang) in enumerate([(w * 0.52, -7), (w * 0.60, -3)]):
        sx, sy = x + dx, y - 26
        o.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{w * 0.34:.1f}" height="34" rx="2" class="as-feed" transform="rotate({ang} {sx + w * 0.17:.1f} {sy + 34:.1f})"/>')
    o.append(rrect(x, y, w, h, 14, "as-pr"))
    o.append(f'<path d="M{x:.1f},{y + 26:.1f} V {y + 14:.1f} Q {x:.1f},{y:.1f} {x + 14:.1f},{y:.1f} H {x + w - 14:.1f} Q {x + w:.1f},{y:.1f} {x + w:.1f},{y + 14:.1f} V {y + 26:.1f} Z" class="as-pr-lid"/>')
    wh = 46 if SP else 34
    wy = y + (48 if SP else 40)
    o.append(rrect(x + 12, wy, w - 24, wh, 7, "as-mc-win"))
    cx, cw, ch = x + 20, w - 40, wh - 12
    o.append(rrect(cx, wy + 6, cw, ch, 5, "as-chip"))
    fs = 28 if SP else 15
    for n, name in enumerate(AIS):
        o.append(text(cx + cw / 2, wy + 6 + ch / 2 + fs * 0.36, name, f"as-ai as-ai{n}"))
    # 箱の前に「AI」のプレート（本人 12-15「印刷機の箱にAIってプレート付けよう」）
    pw2, ph2 = (96, 50) if SP else (60, 30)
    py2 = wy + wh + (30 if SP else 22)
    o.append(rrect(x + w / 2 - pw2 / 2, py2, pw2, ph2, 6 if SP else 4, "as-plate"))
    o.append(text(x + w / 2, py2 + ph2 / 2 + (34 if SP else 20) * 0.36, "AI", "as-plate-t"))
    o.append(f'<rect x="{x + 14:.1f}" y="{y + h - 26:.1f}" width="{w - 28:.1f}" height="6" rx="3" class="as-pr-line"/>')
    o.append(rrect(x + w - 5, slot_cy - 32, 10, 64, 4, "as-slot"))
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


def paper(n, x, y, w, h, name, fs):
    f = 14 if not SP else 18
    d = f"M{x:.1f},{y:.1f} H {x + w - f:.1f} L {x + w:.1f},{y + f:.1f} V {y + h:.1f} H {x:.1f} Z"
    o = [f'<g class="as-paper as-pp{n}-{MODE}">']
    o.append(f'<path d="{d}" class="as-sheet"/>')
    o.append(f'<path d="M{x + w - f:.1f},{y:.1f} V {y + f:.1f} H {x + w:.1f}" class="as-sheet-fold"/>')
    lx = x + (12 if not SP else 20)
    o.append(f'<rect x="{lx:.1f}" y="{y + h / 2 - (13 if SP else 10):.1f}" width="{4 if not SP else 5}" height="{26 if SP else 20}" rx="2" class="as-sheet-mark"/>')
    o.append(text(lx + (12 if not SP else 16), y + h / 2 + fs * 0.36, name, "as-job-name", "start"))
    o.append("</g>")
    return o


def anim_css(H, S0, P, r, papers):
    """この図だけの動き。papers は (隠れた所からの dx, 出口の高さまでの dy) を4枚分"""
    beta = math.degrees(math.atan2(P[1] - S0[1], P[0] - S0[0]))

    def tr(th_deg):
        phi, al, s = pose(math.radians(th_deg), H, S0, P, r)
        return (f"rotate({phi:.2f}deg)", f"rotate({beta + al:.2f}deg) scale({s:.3f},1) rotate({-beta:.2f}deg)")

    t0, a0 = tr(TH_S)
    css = [
           f".as-torso-{MODE}{{transform-box:view-box;transform-origin:{H[0]:.1f}px {H[1]:.1f}px;transform:{t0}}}",
           f".as-arms-{MODE}{{transform-box:view-box;transform-origin:{S0[0]:.1f}px {S0[1]:.1f}px;transform:{a0}}}",
           f".as-wheel-{MODE}{{transform-box:view-box;transform-origin:{P[0]:.1f}px {P[1]:.1f}px;transform:rotate({TH_S}deg)}}"]
    end = 4 * REV / PCYC * 100  # 4回転が終わる所（%）
    steps = 48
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
    css.append(f"@keyframes as-spin-{MODE}{{0%{{transform:rotate({TH_S}deg)}}{end:.2f}%,100%{{transform:rotate({TH_S + 1440}deg)}}}}")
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
                   f"{s2:.2f}%,90%{{transform:translate(0px,0px);opacity:1}}97%{{transform:translate(0px,0px);opacity:0}}"
                   f"97.01%,100%{{transform:{hid};opacity:0}}}}")
        run.append(f".as-pp{n}-{MODE}{{animation:as-out{n}-{MODE} {PCYC}s cubic-bezier(.35,.6,.35,1) infinite}}")
    run.append("}")
    return "<style>" + "".join(css + run) + "</style>"


out = []
X0 = 507  # 上の図の床の手前の角
if not SP:
    W = 1170
    pw_, ph_ = 150, 206
    px_, py_ = X0 - pw_ * 0.3, 74
    slot_cy = py_ + 66
    out += wire(f"M{X0},0 V {py_}")
    out += printer(px_, py_, pw_, ph_, slot_cy)
    floor = py_ + ph_
    HM = 158
    k = HM / MH
    mx0 = px_ - HAND[0] * k
    m_o, H, S0, P, r = matt(mx0, floor - HM, HM)
    out += wheel(P, r)
    out += m_o
    sw, sh, sx = 200, 46, px_ + pw_ + 8
    out += tray(px_ + pw_, sx + sw + 24, floor)
    ys = [floor - 2 - sh - 40 * n for n in range(4)]
    fs = 17
    vb = f"0 0 {W} {floor + 14:.0f}"
else:
    W = 980
    pw_, ph_ = 200, 300
    px_, py_ = X0 - pw_ * 0.3, 86
    slot_cy = py_ + 92
    out += wire(f"M{X0},0 V {py_}")
    out += printer(px_, py_, pw_, ph_, slot_cy)
    floor = py_ + ph_
    HM = 300
    k = HM / MH
    mx0 = px_ - HAND[0] * k
    m_o, H, S0, P, r = matt(mx0, floor - HM, HM)
    out += wheel(P, r)
    out += m_o
    sw, sh, sx = 310, 74, px_ + pw_ + 10
    out += tray(px_ + pw_, W - 2, floor)
    ys = [floor - 2 - sh - 58 * n for n in range(4)]
    fs = 32
    vb = f"0 0 {W} {floor + 16:.0f}"
out.append(f'<clipPath id="as-clip-{MODE}"><rect x="{px_ + pw_:.1f}" y="0" width="{W - px_ - pw_:.1f}" height="1000"/></clipPath>')
out.append(f'<g clip-path="url(#as-clip-{MODE})">')
papers = []
for n, y in enumerate(ys):
    out += paper(n, sx, y, sw, sh, JOBS[n], fs)
    papers.append((-(sw + 14 + (sx - px_ - pw_)), slot_cy - (y + sh / 2)))
out.append("</g>")

label = ("上の記録の箱から線が下りて印刷機につながる図。印刷機の窓の中にAIの札があり Claude ChatGPT Gemini と入れ替わる。"
         "マットの小人が横のハンドルを握って回すと 1回転ごとに書類（見積書 設計図 議事録 お客さまへの返事）が出口から1枚ずつ出て 受け皿に積み重なる。"
         "AIが入れ替わっても 同じ記録から同じ書類が出続ける")
cls = "as-svg as-sp-svg" if SP else "as-svg as-pc-svg"
print(f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}">\n{anim_css(H, S0, P, r, papers)}\n' + "\n".join(out) + "\n</svg>")
