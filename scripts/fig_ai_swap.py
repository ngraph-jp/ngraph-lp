# トップの「AIは切り替えられる部品」の図（SVG）を作る。2つの軸の図のすぐ下に置く。
# 2026-12-15 本人「この整理の図にAIをつないでAIは切り替える部品みたいな図できる？」
# 同日の直し「同じ図が繰り返してる。マトリックスの図は2個目だから小さくしていい。左に図、右にAI…」→ 左の記録の箱は小さく記号なし
# 同日の直し「AIを変えられる視覚化がいまいち。車とかすいっちとか？メーター変えるとか…」→ AI を選ぶダイヤル（つまみが回る）
# 同日の直し「データの方は会社の正本とかかく？」→ 箱の上に「会社の正本」（※サイトの検査では対外ページの禁止語。言葉は本人の回答待ち）
# 同日の直し「そこからアウトプットが必要だな。AIをつまみで切り替えて、で？何が出てくるんだ？」
# 同日の直し「くるくるハンドルをまわして、そこから見積書とか設計図が出てくる演出はどう？」
#   → 流れは 正本 → ダイヤルでAIを選ぶ → ハンドルを回す → 書類が1枚ずつ出てくる（見積書・設計図・議事録・お客さまへの返事）
#     つまみが回ってAIが替わっても ハンドルは回り続け 書類は出続ける
# 同日の直し「マットがハンドルを小人として回す」→ 機械の左の側面にハンドル その横に二軸の図と同じ全身のマット
# 動きの CSS は SVG の中の <style> に入れる（pc と sp で回す角度と書類の出る向きが違うため）。色と大きさは index.html。
# 動きを減らす設定の人には止めた絵（つまみは Claude 書類は4枚とも出ている）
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
CYCLE = 16  # つまみが4つのAIを一回りする秒数。書類はこの間に2回出る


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


def machine(x, y, w, h, slot):
    """手回しの機械。左の側面にくるくる回るハンドル（マットの小人が回す）。slot は書類が出る口（right か bottom）"""
    o = [rrect(x, y, w, h, 14, "as-mc"), rrect(x + 12, y + 12, w - 24, h * 0.34, 7, "as-mc-win")]
    for k in range(3):
        o.append(f'<rect x="{x + 16 + k * (w - 32) / 3 + 4:.1f}" y="{y + 12 + h * 0.34 / 2 - 3:.1f}" width="{(w - 32) / 3 - 8:.1f}" height="6" rx="3" class="as-mc-led as-led{k}"/>')
    hx, hy, arm = x, y + h * 0.66, (26 if not SP else 30)
    o.append('<g class="as-crank">')
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{arm + 10:.1f}" fill="none"/>')
    o.append(f'<rect x="{hx - 4:.1f}" y="{hy - arm:.1f}" width="8" height="{arm:.1f}" rx="4" class="as-arm"/>')
    o.append(f'<circle cx="{hx:.1f}" cy="{hy - arm:.1f}" r="{9 if SP else 8}" class="as-grip"/>')
    o.append("</g>")
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="8" class="as-hub"/>')
    if slot == "right":
        o.append(rrect(x + w - 6, y + 14, 8, h - 28, 3, "as-slot"))
        return o, (x + w, y + h / 2)
    o.append(rrect(x + 16, y + h - 6, w - 32, 8, 3, "as-slot"))
    return o, (x + w / 2, y + h)


def matt(x, foot, hgt):
    """二軸の図と同じ全身のマット（mini-matt.webp）。ハンドルの横で小さく揺れる"""
    w = hgt * 111 / 330
    return f'<image class="as-matt" href="/assets/brain/ill/mini-matt.webp" x="{x:.1f}" y="{foot - hgt:.1f}" width="{w:.1f}" height="{hgt:.1f}"/>'


def paper(n, x, y, w, h, name, fs, out_from):
    """書類1枚（角を折った紙）。out_from は出てくる口の座標（動きの始まり）"""
    f = 14 if not SP else 18
    d = f"M{x:.1f},{y:.1f} H {x + w - f:.1f} L {x + w:.1f},{y + f:.1f} V {y + h:.1f} H {x:.1f} Z"
    o = [f'<g class="as-paper as-pp{n}-{MODE}">']
    o.append(f'<path d="{d}" class="as-sheet"/>')
    o.append(f'<path d="M{x + w - f:.1f},{y:.1f} V {y + f:.1f} H {x + w:.1f}" class="as-sheet-fold"/>')
    lx = x + (16 if not SP else 22)
    o.append(f'<rect x="{lx:.1f}" y="{y + h / 2 - (13 if SP else 10):.1f}" width="{4 if not SP else 5}" height="{26 if SP else 20}" rx="2" class="as-sheet-mark"/>')
    o.append(text(lx + (14 if not SP else 18), y + h / 2 + fs * 0.36, name, "as-job-name", "start"))
    o.append("</g>")
    # 出てくる口から いまの場所まで動く量
    dx, dy = out_from[0] - x, out_from[1] - (y + h / 2)
    return o, (dx, dy)


def anim_css(knob_deg, moves):
    """この図だけの動き。つまみは CYCLE 秒で4つを回る。書類は CYCLE/2 秒ごとに1枚ずつ出て また消える"""
    a = knob_deg  # ChatGPT, Claude, Gemini, 次のAI の角度
    k = (f"@keyframes as-turn-{MODE}{{0%,20%{{transform:rotate({a[1]}deg)}}25%,45%{{transform:rotate({a[2]}deg)}}"
         f"50%,70%{{transform:rotate({a[3]}deg)}}75%,95%{{transform:rotate({a[0]}deg)}}100%{{transform:rotate({a[1]}deg)}}}}")
    css = [f".as-knob-{MODE}{{transform:rotate({a[1]}deg)}}", k]
    run = ["@media (prefers-reduced-motion:no-preference){", f".as-knob-{MODE}{{animation:as-turn-{MODE} {CYCLE}s ease-in-out infinite}}"]
    half = CYCLE / 2
    for n, (dx, dy) in enumerate(moves):
        s0, s1 = 8 + 18 * n, 16 + 18 * n  # 出始めと出終わり（%）
        css.append(f"@keyframes as-out{n}-{MODE}{{0%,{s0}%{{opacity:0;transform:translate({dx * 0.92:.0f}px,{dy:.0f}px) scale(.3)}}"
                   f"{s0 + 2}%{{opacity:1}}{s1}%,86%{{opacity:1;transform:none}}94%,100%{{opacity:0;transform:none}}}}")
        run.append(f".as-pp{n}-{MODE}{{animation:as-out{n}-{MODE} {half:g}s cubic-bezier(.2,.7,.3,1) infinite}}")
    run.append("}")
    return "<style>" + "".join(css + run) + "</style>"


out = []
if not SP:
    # 横に流れる：正本 → ダイヤル → ハンドルの機械 → 書類
    mid = 210
    g, rc, _ = grid(14, mid, 32, 5, 7, 16)
    out += g
    gx = 14 + 106 * C30
    dcx, RB, RK = 368, 62, 44
    POS = [("ChatGPT", -66, "end"), ("Claude", -22, "middle"), ("Gemini", 22, "middle"), ("次のAI", 66, "start")]
    out += wire(f"M{rc[0] + 6:.1f},{mid} H {dcx - RB - 2}")
    out += dial(dcx, mid, RB, RK, 112, 7, POS, (-80, 80))
    mx, mw, mh = 528, 112, 104
    out += wire(f"M{dcx + RB + 2},{mid} H 448 V {mid - 78} H {mx + mw / 2} V {mid - mh / 2}")
    m_o, slot = machine(mx, mid - mh / 2, mw, mh, "right")
    out.append(matt(452, mid + 112, 160))
    out += m_o
    pw, ph, pg, px = 184, 44, 9, 668
    ys = [mid - 2 * ph - 1.5 * pg + k * (ph + pg) for k in range(4)]
    moves = []
    for n, (y, name) in enumerate(zip(ys, JOBS)):
        p_o, mv = paper(n, px, y, pw, ph, name, 17, slot)
        out += p_o
        moves.append(mv)
    cap_y = 36
    for x, a, b in [(gx, "会社の正本", "箱はそのまま残る"), (dcx, "AI", "つまみで選ぶ"),
                    (mx + mw / 2 - 20, "ハンドル", "マットが回す"), (px + pw / 2, "出てくる書類", "どのAIでも同じ正本から")]:
        out.append(text(x, cap_y, a, "as-cap"))
        out.append(text(x, cap_y + 24, b, "as-cap2"))
    knob = (-66, -22, 22, 66)
    vb = "0 10 860 330"
else:
    # 縦に並べる：正本 → ダイヤル → ハンドルの機械 → 書類（2列×2段）
    out.append(text(300, 40, "会社の正本", "as-cap"))
    out.append(text(300, 72, "箱はそのまま残る", "as-cap2"))
    oy = 238
    g, _, bc = grid(300 - 144 * C30, oy, 44, 6, 8, 22)
    out += g
    dcx, dcy, RB, RK = 232, 466, 66, 46
    POS = [("ChatGPT", 34, "start"), ("Claude", 72, "start"), ("Gemini", 108, "start"), ("次のAI", 146, "start")]
    out += wire(f"M{bc[0]:.1f},{bc[1] + 4:.1f} V 344 H {dcx} V {dcy - RB - 2}")
    out += dial(dcx, dcy, RB, RK, 102, 9, POS, (24, 156))
    out.append(text(76, dcy - 22, "AI", "as-cap"))
    out.append(text(76, dcy + 14, "つまみで", "as-cap2"))
    out.append(text(76, dcy + 44, "選ぶ", "as-cap2"))
    mx, my, mw, mh = 224, 590, 152, 112
    out += wire(f"M{dcx},{dcy + RB + 2} V 560 H 300 V {my}")
    m_o, slot = machine(mx, my, mw, mh, "bottom")
    out.append(matt(136, my + mh + 26, 176))
    out += m_o
    out.append(text(mx + mw + 22, my + mh / 2 - 6, "ハンドル", "as-cap", "start"))
    out.append(text(mx + mw + 22, my + mh / 2 + 28, "マットが回す", "as-cap2", "start"))
    pw, ph, top = 270, 68, 760
    xs, rows = [20, 310], [top, top + ph + 16]
    moves = []
    n = 0
    for y in rows:
        for x in xs:
            p_o, mv = paper(n, x, y, pw, ph, JOBS[n], 24, slot)
            out += p_o
            moves.append(mv)
            n += 1
    out.append(text(300, rows[1] + ph + 48, "出てくる書類", "as-cap"))
    out.append(text(300, rows[1] + ph + 80, "どのAIでも同じ正本から", "as-cap2"))
    knob = (34, 72, 108, 146)
    vb = "0 0 600 1022"

label = ("左に会社の正本として記録の9つの箱 つぎにAIを選ぶダイヤル つぎにマットの小人がハンドルを回す機械 そこから書類（見積書 設計図 議事録 お客さまへの返事）が1枚ずつ出てくる図。"
         "つまみはいまClaudeを指していて ChatGPTやGeminiや次のAIに回して切り替えても 同じ正本から同じ書類が出続ける")
cls = "as-svg as-sp-svg" if SP else "as-svg as-pc-svg"
print(f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}">\n{anim_css(knob, moves)}\n' + "\n".join(out) + "\n</svg>")
