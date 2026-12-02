#!/usr/bin/env python3
"""解説ガイドのページを生成する（本文はデータ、ページの枠はここで組み立てる）。

ブラックジャック基本戦略トレーナーの tools/build_pages.py の仕組みを写して作り替えたもの。
今は日本語だけ。言語を足すときは LANG と content_<言語>.py を足す。

使い方: python3 tools/build_pages.py
"""
import html
import json
import os
import re
import sys

NS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(NS)
sys.path.insert(0, NS)
import content_ja  # noqa: E402

BASE = "https://happytaro0103.github.io/baccarat-trainer/"
CSS_VER = "2"          # guide.css を変えたら上げる（古い見た目が残らないように）
NOINDEX = True         # 公開の準備ができるまで、検索に載せない（外す時期は依頼者と相談）

HUB = "guide.html"     # 解説ガイドの目次
# 順に読む記事（上から順に。まだ書いていない記事は content にないので、自動で飛ばす）
ARTICLES = ["rules.html", "points.html", "third-card.html", "house-edge.html", "variants.html"]
ORDER = ["ja"]
LANG = {
    "ja": {
        "dir": "", "site": "バカラ トレーナー", "short": "バカラ トレーナー", "locale": "ja_JP",
        "menu": "メニュー", "toc": "目次", "guide": "解説ガイド", "next": "次に読む",
        "finish": "トレーナーで練習しましょう", "index": "解説ガイドの目次", "order": "順番に読む", "list": "一覧で見る",
        "disc": "当サイトは、バカラのルールと確率を学ぶための学習サイトです。実際の金銭を賭けるギャンブルを勧めるものではありません。どの賭け方にも控除率があり、続けるほど損をする仕組みです。",
    },
}
CONTENT = {"ja": content_ja.PAGES}

# 控除率・確率は数え上げの結果（tools/odds.json）から差し込む。本文では {{edge.banker_5pct}} のように書く
ODDS = json.load(open(os.path.join(NS, "odds.json"), encoding="utf-8"))


def fill_odds(text):
    """{{edge.x}}・{{prob.x}}（8デッキ）、{{edge6.x}}・{{prob6.x}}（6デッキ）を数字にする"""
    def sub(m):
        group, key = m.group(1), m.group(2)
        src = ODDS["decks6"] if group.endswith("6") else ODDS
        v = src["house_edge" if group.startswith("edge") else "prob"][key] * 100
        return f"{v:.2f}" if group.startswith("edge") else f"{v:.1f}"
    return re.sub(r"\{\{(edge6|prob6|edge|prob)\.([a-z0-9_]+)\}\}", sub, text)


# ---- 3枚目のルール表 ----
CHART = "third-card-chart.html"
from enumerate import draws_banker  # noqa: E402  数え上げと同じ判定から表を作る


def chart_table(lang):
    """バンカー側の表（行＝バンカーの点数 0〜7、列＝プレイヤーの3枚目 0〜9・なし）。
    tools/test_baccarat.js の BANKER_TABLE（トレーナーの判定と照合済み）とも一致を確かめる。"""
    cols = list(range(10)) + [None]
    rows = []
    for b in range(8):
        rows.append("".join("D" if draws_banker(b, p3) else "S" for p3 in cols[:10]) + ("D" if draws_banker(b, None) else "S"))
    js = open(os.path.join(NS, "test_baccarat.js"), encoding="utf-8").read()
    expect = re.findall(r"'([DS]{10})',?\s*// \d", js)
    assert [r[:10] for r in rows] == expect, "3枚目のルール表がトレーナーの判定と合わない"
    T = CONTENT[lang]["_chart"]
    head = f'<tr><th class="bs-corner">{T["corner"]}</th>' + "".join(f'<th scope="col">{c if c is not None else T["none"]}</th>' for c in cols) + "</tr>"
    body = ""
    for b, r in enumerate(rows):
        cells = "".join(f'<td class="{"act-hit" if ch == "D" else "act-stand"}">{"D" if ch == "D" else "－"}'
                        f'<span class="bs-sr">{T["draw"] if ch == "D" else T["stand"]}</span></td>' for ch in r)
        body += f'<tr><th scope="row">{b}</th>{cells}</tr>'
    return (f'<ul class="bs-legend"><li><span class="bs-sw act-hit">D</span>{T["draw_l"]}</li>'
            f'<li><span class="bs-sw act-stand">－</span>{T["stand"]}</li></ul>'
            f'<p class="bs-note">{T["axis"]}</p>'
            f'<div class="bs-wrap"><table class="bs-chart"><caption>{T["caption"]}</caption><thead>{head}</thead><tbody>{body}</tbody></table></div>')


def pages_for(lang):
    c = CONTENT[lang]
    return [f for f in ARTICLES if f in c], [f for f in c if f not in ARTICLES and not f.startswith("_")]


def hub_body(lang):
    L, c = LANG[lang], CONTENT[lang]
    arts, _ = pages_for(lang)
    lis = "".join(
        f'<li><a href="./{f}"><span class="gi-num">{i + 1}</span><span><span class="gi-title">{c[f][0]}</span>'
        f'<span class="gi-desc">{c[f][1]}</span></span></a></li>' for i, f in enumerate(arts))
    chart = ""
    if CHART in c:
        chart = (f'\n<h2>{L["list"]}</h2>\n<a class="next-card" href="./{CHART}"><span class="next-title">{c[CHART][0]}</span>'
                 f'<span class="next-label">{c[CHART][1]}</span></a>')
    return c[HUB][2] + f'\n<h2>{L["order"]}</h2>\n<ol class="guide-index">{lis}</ol>' + chart


def page(lang, fn):
    L, c = LANG[lang], CONTENT[lang]
    title, desc, body = c[fn]
    if fn == HUB:
        body = hub_body(lang)
    body = fill_odds(body.replace("{{chart}}", chart_table(lang)))
    full_title = f"{title} | {L['short']}"
    if len(full_title) > 65:
        full_title = title
    url = BASE + L["dir"] + fn
    up = "./" if L["dir"] == "" else "../"
    trainer = up
    arts, _ = pages_for(lang)
    in_guide = fn in arts or fn == CHART
    back_href = f"./{HUB}" if in_guide else trainer
    back_label = L["toc"] if in_guide else L["menu"]
    prog = ""
    after = ""
    if fn in arts:
        i = arts.index(fn)
        n = len(ARTICLES)
        prog = (f'<div class="tut-prog" role="img" aria-label="{i + 1}/{n}">'
                + "".join('<i class="d"></i>' if k <= i else '<i></i>' for k in range(n)) + '</div>')
        if i + 1 < len(arts):
            nf = arts[i + 1]
            after += (f'\n<a class="next-card" href="./{nf}"><span class="next-label">{L["next"]}</span>'
                      f'<span class="next-title">{c[nf][0]}</span></a>')
        else:
            after += f'\n<a class="next-card" href="{trainer}"><span class="next-title">{L["finish"]}</span></a>'
        after += f'\n<p class="back-link"><a class="series-back" href="./{HUB}">{L["index"]}</a></p>'
    if fn == CHART:
        after += f'\n<p class="back-link"><a class="series-back" href="./{HUB}">{L["index"]}</a></p>'
    # 構造化データ: パンくず（トレーナー > 解説ガイド > 記事）と記事の情報
    crumbs = [(L["site"], BASE)]
    if fn != HUB:
        crumbs.append((L["guide"], BASE + L["dir"] + HUB))
    crumbs.append((title, url))
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "name": nm, "item": u} for k, (nm, u) in enumerate(crumbs)]}]
    person = {"@type": "Person", "name": "happytaro0103", "url": "https://github.com/happytaro0103"}
    if fn in arts or fn == CHART:
        graph.append({"@type": "Article", "headline": title, "description": desc, "inLanguage": lang, "url": url,
                      "mainEntityOfPage": url, "author": person, "publisher": person})
    elif fn == HUB:
        graph.append({"@type": "CollectionPage", "name": title, "description": desc, "inLanguage": lang, "url": url})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    robots = '\n<meta name="robots" content="noindex">' if NOINDEX else ""
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">{robots}
<script>/* トレーナーで選んだ文字の大きさを、表示前に反映する */try{{var t=parseFloat(localStorage.getItem('bacTextScale'));if(t>=0.85&&t<=1.8)document.documentElement.style.setProperty('--ts',t);}}catch(e){{}}</script>
<title>{full_title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{L['site']}">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:title" content="{html.escape(full_title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#0a3d2e">
<link rel="stylesheet" href="{up}guide.css?v={CSS_VER}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="site">
  <div class="site-title">{L['site']}</div>
  <div class="play-header"><a class="back-btn" href="{back_href}">{back_label}</a>{prog}<span class="mode-badge">{L['guide']}</span></div>
</header>
<div class="page-content">
<main>
<article>
<h1>{title}</h1>
{body.strip()}
</article>{after}
</main>
<p class="disclaimer">{L['disc']}</p>
</div>
</body>
</html>
'''


def main():
    count = 0
    for lang in ORDER:
        d = os.path.join(REPO, LANG[lang]["dir"])
        os.makedirs(d, exist_ok=True)
        arts, others = pages_for(lang)
        for fn in arts + others:
            with open(os.path.join(d, fn), "w", encoding="utf-8") as f:
                f.write(page(lang, fn))
            count += 1
    print("generated", count, "pages")


if __name__ == "__main__":
    main()
