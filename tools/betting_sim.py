"""賭け方（賭ける額の決め方）を比べるシミュレーション。解説ガイドの「賭け方を比べる」の表と線のグラフを作る。

条件：持ち点100から、1回目は5単位をプレイヤーに賭ける。50000人がそれぞれ200回賭ける。
タイは仕切り直し（次も同じ額）。持ち点が足りないときは残りを全部賭け、0になったらそこで終わり。
乱数の種を決めているので、何度作り直しても同じ数字になる（ページが作り直すたびに変わらないように）。
"""
import random

START, BASE, ROUNDS, PEOPLE, SAMPLE = 100, 5, 200, 50000, 20
SEED = 20261205
# プレイヤー勝ち・バンカー勝ちの確率（8デッキの数え上げ。残りはタイ）
PW, BW = 0.4462466, 0.4585974


def _flat(s, win):
    return BASE


def _mart(s, win):
    return BASE if win else s["bet"] * 2


def _parlay(s, win):
    if not win:
        s["k"] = 0
        return BASE
    s["k"] += 1
    if s["k"] >= 3:
        s["k"] = 0
        return BASE
    return s["bet"] * 2


def _dalembert(s, win):
    return max(BASE, s["bet"] - BASE) if win else s["bet"] + BASE


def _cocomo(s, win):
    # 負けたら、前の2回の額を足した額（5, 5, 10, 15, 25, …）。勝ったら最初の額に戻す
    if win:
        s["prev"] = 0
        return BASE
    nxt = s["bet"] + s["prev"] if s["prev"] else BASE
    s["prev"] = s["bet"]
    return nxt


def _1326(s, win):
    steps = [1, 3, 2, 6]
    if not win:
        s["k"] = 0
    else:
        s["k"] = (s["k"] + 1) % 4
    return BASE * steps[s["k"]]


SYSTEMS = [("flat", _flat), ("martingale", _mart), ("parlay", _parlay),
           ("dalembert", _dalembert), ("cocomo", _cocomo), ("1326", _1326)]


def simulate():
    rng = random.Random(SEED)
    out = {}
    for key, rule in SYSTEMS:
        finals, paths, wager = [], [], 0
        for i in range(PEOPLE):
            s = {"bet": BASE, "k": 0, "prev": 0}
            pts, nxt = START, BASE
            path = [pts] if i < 200 else None
            for _ in range(ROUNDS):
                if pts >= 1:
                    s["bet"] = b = min(nxt, pts)
                    wager += b
                    u = rng.random()
                    if u < PW:
                        pts += b
                        nxt = rule(s, True)
                    elif u < PW + BW:
                        pts -= b
                        nxt = rule(s, False)
                    # タイは仕切り直し：次も同じ額
                if path is not None:
                    path.append(pts)
            finals.append(pts)
            if path is not None:
                paths.append(path)
        # 線は、200人を最後の持ち点の順に並べて、等しい間で20人を選ぶ（たまたま良い人・悪い人に偏らないように）
        paths.sort(key=lambda p: p[-1])
        pick = [paths[int((j + 0.5) * len(paths) / SAMPLE)] for j in range(SAMPLE)]
        net = sum(f - START for f in finals)
        out[key] = {
            "avg": net / PEOPLE,
            "up": sum(f > START for f in finals) / PEOPLE,
            "broke": sum(f < 1 for f in finals) / PEOPLE,
            "wager": wager / PEOPLE,
            "loss_rate": -net / wager,
            "paths": pick,
        }
    return out


def chart_svg(paths, top, label):
    """持ち点の動きの線（20人）。点線が始めの100。top は目盛りのいちばん上（全部の賭け方で同じにする）"""
    W, H = 320, 120
    x = lambda r: r / ROUNDS * W
    y = lambda v: H - min(v, top) / top * H
    lines = "".join(
        '<polyline points="' + " ".join(f"{x(r):.1f},{y(v):.1f}" for r, v in enumerate(p) if r % 2 == 0 or r == ROUNDS) + '"/>'
        for p in paths)
    return (f'<figure class="sim-chart"><div class="sim-plot"><span class="sim-y" style="top:0">{top}</span>'
            f'<span class="sim-y" style="top:{y(START) / H * 100:.1f}%">{START}</span><span class="sim-y" style="top:100%">0</span>'
            f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" role="img" aria-label="{label}">'
            f'<line class="sim-base" x1="0" x2="{W}" y1="{y(START):.1f}" y2="{y(START):.1f}"/>'
            f'<g class="sim-lines">{lines}</g></svg></div></figure>')


if __name__ == "__main__":
    import time
    t = time.time()
    r = simulate()
    for k, v in r.items():
        print(k, f'avg={v["avg"]:+.1f} up={v["up"]:.0%} broke={v["broke"]:.0%} wager={v["wager"]:.0f} loss={v["loss_rate"]:.2%} max={max(max(p) for p in v["paths"])}')
    print(f"{time.time() - t:.1f}s")
