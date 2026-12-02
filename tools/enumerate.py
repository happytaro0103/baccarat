#!/usr/bin/env python3
"""バカラ（プント・バンコ）の確率と控除率を、全部の組み合わせを数え上げて出す。

baccarat.js とは別に、3枚目のルールをここでも書いて計算する（照合のため）。
結果は tools/odds.json に書き出し（比較用に6デッキの結果も入れる）、tools/test_baccarat.js が baccarat.js の計算と突き合わせる。

使い方: python3 tools/enumerate.py [デッキ数（初期値 8）]
"""
import json
import os
import sys
from fractions import Fraction


def draws_banker(b, p3):
    """バンカー側が引くか。b はバンカーの点数（0〜7）、p3 はプレイヤーの3枚目（引かなかったら None）。"""
    if p3 is None:
        return b <= 5
    if b <= 2:
        return True
    if b == 3:
        return p3 != 8
    if b == 4:
        return 2 <= p3 <= 7
    if b == 5:
        return 4 <= p3 <= 7
    if b == 6:
        return p3 in (6, 7)
    return False


def enumerate_odds(decks):
    # 点数ごとの枚数：0 は 10・J・Q・K の4種、ほかは1種。1デッキは各 rank 4枚。
    counts = [16 * decks] + [4 * decks] * 9
    total = 52 * decks

    res = {k: Fraction(0) for k in ('player', 'banker', 'tie', 'banker_3card7', 'banker_six')}

    def take(cnt, n, v):
        """点数 v を1枚引く確率と、引いたあとの枚数。"""
        p = Fraction(cnt[v], n)
        c = list(cnt)
        c[v] -= 1
        return p, c, n - 1

    def finish(prob, pc, bc):
        pt = sum(pc) % 10
        bt = sum(bc) % 10
        if pt > bt:
            res['player'] += prob
        elif bt > pt:
            res['banker'] += prob
            if bt == 7 and len(bc) == 3:
                res['banker_3card7'] += prob
            if bt == 6:
                res['banker_six'] += prob
        else:
            res['tie'] += prob

    def rec(prob, cnt, n, pc, bc):
        # 配る順：P, B, P, B, (P3), (B3)
        if len(pc) + len(bc) < 4:
            nxt = 'p' if len(pc) == len(bc) else 'b'
            for v in range(10):
                if cnt[v] == 0:
                    continue
                p, c, m = take(cnt, n, v)
                if nxt == 'p':
                    rec(prob * p, c, m, pc + [v], bc)
                else:
                    rec(prob * p, c, m, pc, bc + [v])
            return
        pt = sum(pc) % 10
        bt = sum(bc) % 10
        if pt >= 8 or bt >= 8:
            finish(prob, pc, bc)
            return
        if len(pc) == 2 and len(bc) == 2:
            if pt <= 5:
                for v in range(10):
                    p, c, m = take(cnt, n, v)
                    stage_banker(prob * p, c, m, pc + [v], bc, v)
            else:
                stage_banker(prob, cnt, n, pc, bc, None)

    def stage_banker(prob, cnt, n, pc, bc, p3):
        bt = sum(bc) % 10
        if draws_banker(bt, p3):
            for v in range(10):
                p, c, m = take(cnt, n, v)
                finish(prob * p, pc, bc + [v])
        else:
            finish(prob, pc, bc)

    rec(Fraction(1), counts, total, [], [])

    pp, pb, pt = res['player'], res['banker'], res['tie']
    assert pp + pb + pt == 1
    # 1単位あたりの期待値（タイのときプレイヤー・バンカーへの賭けは引き分け）
    ev = {
        'banker_5pct': Fraction(95, 100) * pb - pp,
        'player': pp - pb,
        'tie_8to1': 8 * pt - (1 - pt),
        'tie_9to1': 9 * pt - (1 - pt),
        'nocomm_3card7_push': (pb - res['banker_3card7']) - pp,
        'nocomm_six_half': pb - Fraction(1, 2) * res['banker_six'] - pp,
    }
    # ペア（プレイヤー側の最初の2枚が同じ rank、11倍払い）。rank ごとに 4×デッキ数枚。
    same = Fraction(4 * decks - 1, 52 * decks - 1)
    ev['pair_11to1'] = 11 * same - (1 - same)

    return {
        'decks': decks,
        'prob': {k: float(v) for k, v in res.items()},
        'house_edge': {k: float(-v) for k, v in ev.items()},
    }


def main():
    """8デッキ（記事・試験の基準）の結果を odds.json に書く。比較用に 6デッキの結果も "decks6" に入れる。"""
    decks = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    out = enumerate_odds(decks)
    six = enumerate_odds(6)
    out['decks6'] = {'prob': six['prob'], 'house_edge': six['house_edge']}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'odds.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
