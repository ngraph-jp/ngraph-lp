# トップの「AIは切り替えられる部品」の図（SVG）を作る。2つの軸の図のすぐ下に置く。
# 2026-12-15 本人「この整理の図にAIをつないでAIは切り替える部品みたいな図できる？」
# 同日の直し「同じ図が繰り返してる。マトリックスの図は2個目だから小さくしていい。左に図、右にAI…」→ 左の記録の箱は小さく記号なし
# 同日の直し「AIを変えられる視覚化がいまいち。車とかすいっちとか？メーター変えるとか…」→ AI を選ぶダイヤル（つまみが回る）
# 同日の直し「データの方は会社の正本とかかく？」→ 箱の上に「会社の正本」（※サイトの検査では対外ページの禁止語。言葉は本人の回答待ち）
# 同日の直し「そこからアウトプットが必要だな。AIをつまみで切り替えて、で？何が出てくるんだ？」
# 同日の直し「くるくるハンドルをまわして、そこから見積書とか設計図が出てくる演出はどう？」
#   → 流れは 正本 → ダイヤルでAIを選ぶ → ハンドルを回す → 書類が1枚ずつ出てくる（見積書・設計図・議事録・お客さまへの返事）
#     つまみが回ってAIが替わっても ハンドルは回り続け 書類は出続ける
# 同日の直し「マットがハンドルを小人として回す」
# 同日の直し「紙が印刷機からでてくる演出しっかり。マットもハンドル回してないやん。」
#   → 機械をはっきり印刷機の形に（上に紙の差し込み 右の側面に紙の出口 その先に受け皿）
#     マットはハンドルを握る横向きの絵（画像AIで二軸の図のマットと同じ絵柄に作り 胴・腕・脚の3枚に分けた）
#     ハンドルが1回転するたびに紙が1枚 出口から押し出されて受け皿に積み重なる（4回転で4枚 少し止まって また始め）
#     マットの腕は握り手と一緒に円を描く（胴は腰を軸に前後に揺れ 腕は肩を軸に上下する。握り手の位置から毎回計算）
# 動きの CSS は SVG の中の <style> に入れる（pc と sp で位置が違うため）。色と大きさは index.html。
# 動きを減らす設定の人には止めた絵（つまみは Claude 書類は4枚とも積まれている）
# 使い方: python3 -I scripts/fig_ai_swap.py pc  /  python3 -I scripts/fig_ai_swap.py sp
#   pc は横に流れる。sp は縦に並べ 文字を大きくする。index.html の fig:aiswap に貼る。
# 記録の箱は2つの軸の図と同じ形と色（列 A 濃紺／B 墨グレー／C 金茶、高さ＝閲覧の権限）。他社AIはロゴを使わず名前の文字だけ。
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
CYCLE = 16  # つまみが4つのAIを一回りする秒数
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


def grid(ox, oy, s, gap, m, hs):
    """2つの軸の図と同じ9つの箱を小さく描く。右の角と下の角の座標を返す。"""
    p = s + gap
    L = 3 * p - gap
    H = {0: hs, 1: 2 * hs, 2: 3 * hs}

    def pt(a, v, h=0.0):
        return (ox + (a + v) * C30, oy + (a - v) * 0.5 - h)

    o = [poly([pt(-m, -m), pt(L + m, -m), pt(L + m, L + m), pt(-m, L + m)], "#ffffff", ' stroke="rgba(22,32,44,.18)" stroke-width="1"')]
    for i, j in sorted(((i, j) for i in range(3) for j in range(3)), key=lambda t: (t[0] - t[1], t[0])):
        a0, a1, v0, v1, h = i * p, i * p + s, j * p, j * p + s, H[j]
        top, left, right = PAL[i]
        o.append(poly([pt(a0, v0), pt(a1, v0), pt(a1, v0, h), pt(a0, v0, h)], left))
        o.append(poly([pt(a1, v0), pt(a1, v1), pt(a1, v1, h), pt(a1, v0, h)], right))
        o.append(poly([pt(a0, v0, h), pt(a1, v0, h), pt(a1, v1, h), pt(a0, v1, h)], top, ' stroke="#fff" stroke-width="1.2" stroke-linejoin="round"'))
    return o, pt(L + m, L + m), pt(L + m, -m)


def rrect(x, y, w, h, r, cls):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" class="{cls}"/>'


def wire(d):
    """AIの力が流れる線（下に線 上に流れる点）"""
    return [f'<path d="{d}" class="as-cable"/>', f'<path d="{d}" class="as-flow"/>']


def dial(dcx, dcy, RB, RK, RL, LY, POS, arc):
    o = [f'<circle cx="{dcx}" cy="{dcy}" r="{RB}" class="as-bezel"/>']
    a0, a1 = (math.radians(a) for a in arc)
    rt = RB + 8
    o.append(f'<path d="M{dcx + rt * math.sin(a0):.1f},{dcy - rt * math.cos(a0):.1f} A {rt} {rt} 0 0 1 {dcx + rt * math.sin(a1):.1f},{dcy - rt * math.cos(a1):.1f}" class="as-arc"/>')
    for n, (name, deg, anchor) in enumerate(POS, 1):
        a = math.radians(deg)
        sx_, sy_ = math.sin(a), -math.cos(a)
        o.append(f'<circle cx="{dcx + (RB + 12) * sx_:.1f}" cy="{dcy + (RB + 12) * sy_:.1f}" r="{6 if SP else 5}" class="as-dot as-p{n}"/>')
        o.append(text(dcx + RL * sx_, dcy + RL * sy_ + LY, name, f"as-lab as-p{n}", anchor))
    o.append(f'<g class="as-knob as-knob-{MODE}">')
    o.append(f'<circle cx="{dcx}" cy="{dcy}" r="{RB}" fill="none"/>')
    o.append(f'<circle cx="{dcx}" cy="{dcy}" r="{RK}" class="as-knob-body"/>')
    o.append(f'<rect x="{dcx - 3.5:.1f}" y="{dcy - RK + 8:.1f}" width="7" height="{RK - 8:.1f}" rx="3.5" class="as-pointer"/>')
    o.append(f'<polygon points="{dcx:.1f},{dcy - RB + 3:.1f} {dcx - 9:.1f},{dcy - RK - 1:.1f} {dcx + 9:.1f},{dcy - RK - 1:.1f}" class="as-tip"/>')
    o.append(f'<circle cx="{dcx}" cy="{dcy}" r="{RK * 0.22:.1f}" class="as-knob-cap"/>')
    o.append("</g>")
    return o




def printer(x, y, w, h, slot_cy):
    """印刷機：上に紙の差し込み 上の窓に光る点 右の側面に紙の出口 その先に受け皿"""
    o = []
    for k, (dx, ang) in enumerate([(w * 0.30, -7), (w * 0.42, -3)]):
        sx, sy = x + dx, y - 26
        o.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{w * 0.40:.1f}" height="34" rx="2" class="as-feed" transform="rotate({ang} {sx + w * 0.2:.1f} {sy + 34:.1f})"/>')
    o.append(rrect(x, y, w, h, 14, "as-pr"))
    o.append(f'<path d="M{x:.1f},{y + 26:.1f} V {y + 14:.1f} Q {x:.1f},{y:.1f} {x + 14:.1f},{y:.1f} H {x + w - 14:.1f} Q {x + w:.1f},{y:.1f} {x + w:.1f},{y + 14:.1f} V {y + 26:.1f} Z" class="as-pr-lid"/>')
    wy = y + 40
    o.append(rrect(x + 14, wy, w - 28, 28, 6, "as-mc-win"))
    for k in range(3):
        o.append(f'<rect x="{x + 20 + k * (w - 40) / 3 + 3:.1f}" y="{wy + 11:.1f}" width="{(w - 40) / 3 - 6:.1f}" height="6" rx="3" class="as-mc-led as-led{k}"/>')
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
    lx = x + (16 if not SP else 22)
    o.append(f'<rect x="{lx:.1f}" y="{y + h / 2 - (13 if SP else 10):.1f}" width="{4 if not SP else 5}" height="{26 if SP else 20}" rx="2" class="as-sheet-mark"/>')
    o.append(text(lx + (14 if not SP else 18), y + h / 2 + fs * 0.36, name, "as-job-name", "start"))
    o.append("</g>")
    return o


def anim_css(knob_deg, H, S0, P, r, papers):
    """この図だけの動き。papers は (隠れた所からの dx, 出口の高さまでの dy) を4枚分"""
    a = knob_deg
    k = (f"@keyframes as-turn-{MODE}{{0%,20%{{transform:rotate({a[1]}deg)}}25%,45%{{transform:rotate({a[2]}deg)}}"
         f"50%,70%{{transform:rotate({a[3]}deg)}}75%,95%{{transform:rotate({a[0]}deg)}}100%{{transform:rotate({a[1]}deg)}}}}")
    beta = math.degrees(math.atan2(P[1] - S0[1], P[0] - S0[0]))

    def tr(th_deg):
        phi, al, s = pose(math.radians(th_deg), H, S0, P, r)
        return (f"rotate({phi:.2f}deg)", f"rotate({beta + al:.2f}deg) scale({s:.3f},1) rotate({-beta:.2f}deg)")

    t0, a0 = tr(TH_S)
    css = [f".as-knob-{MODE}{{transform:rotate({a[1]}deg)}}", k,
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
           f".as-knob-{MODE}{{animation:as-turn-{MODE} {CYCLE}s ease-in-out infinite}}",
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
if not SP:
    # 横に流れる：正本 → ダイヤル → 印刷機（マットがハンドルを回す）→ 書類が積み重なる
    mid = 210
    g, rc, _ = grid(14, mid, 32, 5, 7, 16)
    out += g
    gx = 14 + 106 * C30
    dcx, RB, RK = 402, 60, 43
    POS = [("ChatGPT", -60, "end"), ("Claude", -25, "middle"), ("Gemini", 25, "middle"), ("次のAI", 60, "start")]
    out += wire(f"M{rc[0] + 6:.1f},{mid} H {dcx - RB - 2}")
    out += dial(dcx, mid, RB, RK, 110, 7, POS, (-74, 74))
    px_, py_, pw_, ph_ = 548, 110, 130, 190
    slot_cy = py_ + 46 + 14
    out += wire(f"M{dcx + RB + 2},{mid} H 478 V 132 H {px_}")
    out += printer(px_, py_, pw_, ph_, slot_cy)
    HM = 140
    k = HM / MH
    mx0 = px_ - HAND[0] * k
    m_o, H, S0, P, r = matt(mx0, 340 - HM, HM)
    out += wheel(P, r)
    out += m_o
    sw, sh, sx = 172, 44, px_ + pw_ + 10
    floor = py_ + ph_
    out += tray(px_ + pw_, 858, floor)
    ys = [floor - 2 - sh - 38 * n for n in range(4)]
    out.append(f'<clipPath id="as-clip-{MODE}"><rect x="{px_ + pw_:.1f}" y="0" width="{860 - px_ - pw_:.1f}" height="400"/></clipPath>')
    out.append(f'<g clip-path="url(#as-clip-{MODE})">')
    papers = []
    for n, y in enumerate(ys):
        out += paper(n, sx, y, sw, sh, JOBS[n], 17)
        papers.append((-(sw + 14 + (sx - px_ - pw_)), slot_cy - (y + sh / 2)))
    out.append("</g>")
    cap_y = 36
    for x, a_, b in [(gx, "会社の正本", "箱はそのまま残る"), (dcx, "AI", "つまみで選ぶ"),
                     (px_ + pw_ / 2, "印刷機", "マットが回す"), (sx + sw / 2, "出てくる書類", "どのAIでも同じ正本から")]:
        out.append(text(x, cap_y, a_, "as-cap"))
        out.append(text(x, cap_y + 24, b, "as-cap2"))
    knob = (-60, -25, 25, 60)
    vb = "0 10 860 336"
else:
    # 縦に並べる：正本 → ダイヤル → 印刷機（左でマットが回す 右に書類が積み重なる）
    out.append(text(300, 40, "会社の正本", "as-cap"))
    out.append(text(300, 72, "箱はそのまま残る", "as-cap2"))
    oy = 238
    g, _, bc = grid(300 - 144 * C30, oy, 44, 6, 8, 22)
    out += g
    dcx, dcy, RB, RK = 232, 466, 66, 46
    POS = [("ChatGPT", 36, "start"), ("Claude", 72, "start"), ("Gemini", 108, "start"), ("次のAI", 142, "start")]
    out += wire(f"M{bc[0]:.1f},{bc[1] + 4:.1f} V 344 H {dcx} V {dcy - RB - 2}")
    out += dial(dcx, dcy, RB, RK, 102, 9, POS, (24, 156))
    out.append(text(76, dcy - 22, "AI", "as-cap"))
    out.append(text(76, dcy + 14, "つまみで", "as-cap2"))
    out.append(text(76, dcy + 44, "選ぶ", "as-cap2"))
    px_, py_, pw_, ph_ = 196, 606, 130, 254
    slot_cy = py_ + 60 + 10
    out += wire(f"M{dcx},{dcy + RB + 2} V {py_}")
    out += printer(px_, py_, pw_, ph_, slot_cy)
    HM = 230
    k = HM / MH
    mx0 = px_ - HAND[0] * k
    floor = py_ + ph_
    m_o, H, S0, P, r = matt(mx0, floor + 2 - HM, HM)
    out += wheel(P, r)
    out += m_o
    sw, sh, sx = 252, 64, px_ + pw_ + 12
    out += tray(px_ + pw_, 598, floor)
    ys = [floor - 2 - sh - 52 * n for n in range(4)]
    out.append(f'<clipPath id="as-clip-{MODE}"><rect x="{px_ + pw_:.1f}" y="0" width="{600 - px_ - pw_:.1f}" height="1000"/></clipPath>')
    out.append(f'<g clip-path="url(#as-clip-{MODE})">')
    papers = []
    for n, y in enumerate(ys):
        out += paper(n, sx, y, sw, sh, JOBS[n], 24)
        papers.append((-(sw + 14 + (sx - px_ - pw_)), slot_cy - (y + sh / 2)))
    out.append("</g>")
    cy = floor + 54
    out.append(text(150, cy, "印刷機", "as-cap"))
    out.append(text(150, cy + 34, "マットが回す", "as-cap2"))
    out.append(text(sx + sw / 2, cy, "出てくる書類", "as-cap"))
    out.append(text(sx + sw / 2, cy + 34, "どのAIでも同じ正本から", "as-cap2"))
    knob = (36, 72, 108, 142)
    vb = f"0 0 600 {cy + 60:.0f}"

label = ("左に会社の正本として記録の9つの箱 つぎにAIを選ぶダイヤル つぎに印刷機 マットの小人が横のハンドルを握って回すと"
         "1回転ごとに書類（見積書 設計図 議事録 お客さまへの返事）が出口から1枚ずつ出て 受け皿に積み重なる図。"
         "つまみはいまClaudeを指していて ChatGPTやGeminiや次のAIに回して切り替えても 同じ正本から同じ書類が出続ける")
cls = "as-svg as-sp-svg" if SP else "as-svg as-pc-svg"
print(f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}">\n{anim_css(knob, H, S0, P, r, papers)}\n' + "\n".join(out) + "\n</svg>")
