#!/usr/bin/env python3
"""解説ガイドのページを生成する（本文はデータ、ページの枠はここで組み立てる）。

ブラックジャック基本戦略トレーナーの tools/build_pages.py の仕組みを写して作り替えたもの。
6言語（日本語・en/・zh-hans/・zh-hant/・ko/・es/）。簡体字は繁体字（content_zh.py）を変換して作る。
変換表はトレーナー（index.html）の T2S_PAIRS・T2S_PHRASES をそのまま読む（対応表を1か所にするため）。

使い方: python3 tools/build_pages.py
"""
import datetime
import html
import json
import os
import re
import sys

NS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(NS)
sys.path.insert(0, NS)
import content_ja  # noqa: E402
import content_en  # noqa: E402
import content_es  # noqa: E402
import content_ko  # noqa: E402
import content_zh  # noqa: E402

BASE = "https://happytaro0103.github.io/baccarat/"
CSS_VER = "11"          # guide.css を変えたら上げる（古い見た目が残らないように）
ICON_VER = "4"         # ロゴ・アイコンの画像を差し替えたら上げる（Safari などに古いロゴが残らないように）
NOINDEX = False        # True にすると全ページに noindex（検索に載せない）を付ける

HUB = "guide.html"     # 解説ガイドの目次
# 順に読む記事（上から順に。まだ書いていない記事は content にないので、自動で飛ばす）
ARTICLES = ["rules.html", "points.html", "third-card.html", "house-edge.html", "variants.html"]
EXTRA = ["myths.html", "betting-systems.html", "glossary.html", "chemin-de-fer.html"]   # さらに学ぶ（目次の下の一覧。左上は「目次」）
HOWTO = "how-to-use.html"
# 規約・プライバシー・お問い合わせは、親ページの全アプリ共通のページ（日本語は一番上、ほかの言語は en/ などの下）。文面は親ページの tools/legal_content.py
SITE = "https://happytaro0103.github.io/"
# ヘッダーの「ゲーム学習トレーナー / バカラ」（親ページの名前と、このアプリの短い名前。ブラックジャック版と同じ形）
PARENT = {l: ("ゲーム学習トレーナー" if l == "ja" else "Game Learning Trainer") for l in ("ja", "en", "zh-Hans", "zh-Hant", "ko", "es")}
APP = {"ja": "バカラ", "en": "Baccarat", "zh-Hant": "百家樂", "zh-Hans": "百家乐", "ko": "바카라", "es": "Baccarat"}
ORDER = ["ja", "en", "zh-Hans", "zh-Hant", "ko", "es"]   # 解説ページのある言語（言語の選択の並びはブラックジャック版と同じ順）
TRAINER_LANGS = ORDER   # トレーナーの言語（sitemap の ?lang=…）


# ---- 繁体字 → 簡体字（トレーナーの対応表を読む） ----
def _load_t2s():
    src = open(os.path.join(REPO, "index.html"), encoding="utf-8").read()
    pairs = re.search(r"const T2S_PAIRS = '([^']*)'", src).group(1)
    phrases = json.loads(re.search(r"const T2S_PHRASES = (\[.*?\]);", src).group(1))
    return {pairs[i]: pairs[i + 1] for i in range(0, len(pairs), 2)}, phrases


T2S, T2S_PHRASES = _load_t2s()


def to_hans(v):
    if isinstance(v, dict):
        return {k: to_hans(x) for k, x in v.items()}
    if isinstance(v, list):
        return [to_hans(x) for x in v]
    if not isinstance(v, str):
        return v
    r = "".join(T2S.get(ch, ch) for ch in v)
    for a, b in T2S_PHRASES:
        r = r.replace(a, b)
    return r
LANG = {
    "ja": {
        "dir": "", "site": "バカラ", "short": "バカラ", "locale": "ja_JP",
        "menu": "メニュー", "toc": "目次", "guide": "解説ガイド", "next": "次に読む",
        "finish": "トレーナーで練習しましょう", "index": "解説ガイドの目次", "order": "順番に読む", "list": "一覧で見る", "more": "さらに学ぶ",
        "howto": "使い方", "privacy": "規約・プライバシー", "contact": "お問い合わせ", "toguide": "解説ガイドへ",
        "disc": "当サイトは、バカラのルールと確率を学ぶための学習サイトです。実際の金銭を賭けるギャンブルを勧めるものではありません。どの賭け方にも控除率があり、続けるほど損をする仕組みです。",
        "name": "日本語",
    },
    "en": {
        "dir": "en/", "site": "Baccarat", "short": "Baccarat", "locale": "en_US",
        "menu": "Menu", "toc": "Contents", "guide": "Guide", "next": "Read next",
        "finish": "Practice with the trainer", "index": "Guide contents", "order": "Read in order", "list": "At a glance", "more": "Learn more",
        "howto": "How to use", "privacy": "Terms & Privacy", "contact": "Contact", "toguide": "Go to the guide",
        "disc": "This site is for learning the rules and odds of baccarat. It does not encourage gambling with real money. Every bet has a house edge, so the longer you play, the more you lose on average.",
        "name": "English",
    },
    "zh-Hant": {
        "dir": "zh-hant/", "site": "百家樂", "short": "百家樂", "locale": "zh_TW",
        "menu": "選單", "toc": "目錄", "guide": "解說指南", "next": "下一篇",
        "finish": "用訓練器練習吧", "index": "解說指南目錄", "order": "依序閱讀", "list": "一覽", "more": "深入學習",
        "howto": "使用方法", "privacy": "條款與隱私", "contact": "聯絡我們", "toguide": "前往解說指南",
        "disc": "本網站用於學習百家樂的規則與機率，不鼓勵以真錢賭博。每種下注都有莊家優勢，玩得越久，平均損失越多。",
        "name": "繁體中文",
    },
    "ko": {
        "dir": "ko/", "site": "바카라", "short": "바카라", "locale": "ko_KR",
        "menu": "메뉴", "toc": "목차", "guide": "해설 가이드", "next": "다음에 읽기",
        "finish": "트레이너로 연습해 보세요", "index": "해설 가이드 목차", "order": "순서대로 읽기", "list": "한눈에 보기", "more": "더 배우기",
        "howto": "사용 방법", "privacy": "약관·개인정보", "contact": "문의", "toguide": "해설 가이드로",
        "disc": "이 사이트는 바카라의 규칙과 확률을 배우기 위한 곳입니다. 실제 돈을 건 도박을 권하지 않습니다. 모든 베팅에는 하우스 엣지가 있어, 오래 할수록 평균적으로 더 많이 잃습니다.",
        "name": "한국어",
    },
    "es": {
        "dir": "es/", "site": "Baccarat", "short": "Baccarat", "locale": "es_ES",
        "menu": "Menú", "toc": "Índice", "guide": "Guía", "next": "Siguiente lectura",
        "finish": "Practica con el entrenador", "index": "Índice de la guía", "order": "Lee en orden", "list": "De un vistazo", "more": "Aprende más",
        "howto": "Cómo usar", "privacy": "Términos y privacidad", "contact": "Contacto", "toguide": "Ir a la guía",
        "disc": "Este sitio sirve para aprender las reglas y las probabilidades del baccarat. No fomenta apostar dinero real. Toda apuesta tiene ventaja de la casa, así que cuanto más juegas, más pierdes en promedio.",
        "name": "Español",
    },
}
LANG["zh-Hans"] = to_hans(LANG["zh-Hant"])
LANG["zh-Hans"].update(dir="zh-hans/", locale="zh_CN", name="简体中文")
CONTENT = {"ja": content_ja.PAGES, "en": content_en.PAGES, "zh-Hant": content_zh.PAGES, "ko": content_ko.PAGES, "es": content_es.PAGES}
CONTENT["zh-Hans"] = to_hans(content_zh.PAGES)
for _l in ORDER:
    assert set(CONTENT[_l]) == set(CONTENT["ja"]), (_l, set(CONTENT[_l]) ^ set(CONTENT["ja"]))

GLOBE = ('<svg class="globe" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">'
         '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/>'
         '<path d="M2 12h20M12 2c2.8 2.9 4.2 6.2 4.2 10S14.8 19.1 12 22M12 2C9.2 4.9 7.8 8.2 7.8 12s1.4 7.1 4.2 10" '
         'fill="none" stroke="currentColor" stroke-width="1.8"/></svg>')


def rel(from_lang, to_lang, fn):
    """from_lang のページから見た to_lang の fn への相対パス"""
    up = "./" if LANG[from_lang]["dir"] == "" else "../"
    return up + LANG[to_lang]["dir"] + fn


def trainer_rel(lang):
    """解説ページから見た、同じ言語のトレーナー"""
    up = "./" if LANG[lang]["dir"] == "" else "../"
    return up if lang == "ja" else up + "?lang=" + lang

TABLE_ICON = ('<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2">'
              '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16"/></svg>')
GEAR_SVG = '<svg class="gear-inline" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>'

# 控除率・確率は数え上げの結果（tools/odds.json）から差し込む。本文では {{edge.banker_5pct}} のように書く
ODDS = json.load(open(os.path.join(NS, "odds.json"), encoding="utf-8"))


import betting_sim  # noqa: E402
_SIM = None


def fill_sim(text, lang):
    """{{sim.chart.x}}（持ち点の動きの線）と {{sim.table}}（まとめの表）を差し込む。計算は1回だけ"""
    global _SIM
    if "{{sim." not in text:
        return text
    if _SIM is None:
        _SIM = betting_sim.simulate()
    T = CONTENT[lang]["_sim"]
    top = max(100, -(-max(max(max(p) for p in v["paths"]) for v in _SIM.values()) // 100) * 100)
    text = re.sub(r"\{\{sim\.chart\.([a-z0-9]+)\}\}", lambda m: betting_sim.chart_svg(_SIM[m.group(1)]["paths"], top, T["names"][m.group(1)]), text)
    sg = lambda v: ("+" if v > 0 else "−" if v < 0 else "±") + f"{abs(v):.1f}"
    rows = "".join(f'<tr><td>{T["names"][k]}</td><td>{sg(v["avg"])}</td><td>{v["up"]:.0%}</td><td>{v["broke"]:.0%}</td><td>{v["wager"]:.0f}</td><td>{v["loss_rate"]:.1%}</td></tr>'
                   for k, v in _SIM.items())
    head = "".join(f"<th>{h}</th>" for h in T["head"])
    return text.replace("{{sim.table}}", f'<div class="table-wrap"><table class="sim-table"><tr>{head}</tr>{rows}</table></div>')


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
    dm, sm = T.get("dmark", "D"), T.get("smark", "S")   # 表の記号（トレーナーの表と同じ。中国語は 補／停、スペイン語は P／S）
    head = f'<tr><th class="bs-corner">{T["corner"]}</th>' + "".join(f'<th scope="col">{c if c is not None else T["none"]}</th>' for c in cols) + "</tr>"
    body = ""
    for b, r in enumerate(rows):
        cells = "".join(f'<td class="{"act-hit" if ch == "D" else "act-stand"}">{dm if ch == "D" else sm}'
                        f'<span class="bs-sr">{T["draw"] if ch == "D" else T["stand"]}</span></td>' for ch in r)
        body += f'<tr><th scope="row">{b}</th>{cells}</tr>'
    return (f'<ul class="bs-legend"><li><span class="bs-sw act-hit">{dm}</span>{T["draw_l"]}</li>'
            f'<li><span class="bs-sw act-stand">{sm}</span>{T["stand_l"]}</li></ul>'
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
        # 見出しの下線と「次に読む」形の上線が重なって線が2本になるので、ほかの一覧と同じ行の形にする（番号の代わりに表のアイコン）
        chart = (f'\n<h2>{L["list"]}</h2>\n<ol class="guide-index"><li><a href="./{CHART}"><span class="gi-num">{TABLE_ICON}</span>'
                 f'<span><span class="gi-title">{c[CHART][0]}</span><span class="gi-desc">{c[CHART][1]}</span></span></a></li></ol>')
    more = "".join(f'<li><a href="./{f}"><span class="gi-num">+</span><span><span class="gi-title">{c[f][0]}</span>'
                   f'<span class="gi-desc">{c[f][1]}</span></span></a></li>' for f in EXTRA if f in c)
    more = f'\n<h2>{L["more"]}</h2>\n<ol class="guide-index guide-more">{more}</ol>' if more else ""
    return c[HUB][2] + f'\n<h2>{L["order"]}</h2>\n<ol class="guide-index">{lis}</ol>' + chart + more


def page(lang, fn):
    L, c = LANG[lang], CONTENT[lang]
    title, desc, body = c[fn]
    if fn == HUB:
        body = hub_body(lang)
    body = fill_odds(fill_sim(body.replace("{{chart}}", chart_table(lang)), lang))
    full_title = f"{title} | {L['short']}"
    if len(full_title) > 65:
        full_title = title
    url = BASE + L["dir"] + fn
    up = "./" if L["dir"] == "" else "../"
    trainer = trainer_rel(lang)
    # 本文のトレーナーへのリンク（./#round など）は、同じ言語のトレーナーへ
    body = body.replace('href="./#', f'href="{trainer}#')
    arts, _ = pages_for(lang)
    in_guide = fn in arts or fn == CHART or fn in EXTRA
    back_href = f"./{HUB}" if in_guide else trainer
    back_label = L["toc"] if in_guide else L["menu"]
    prog = ""
    after = ""
    if fn in arts:
        i = arts.index(fn)
        n = len(ARTICLES)
        prog = (f'<div class="tut-prog" role="img" aria-label="{i + 1}/{n}">'
                + "".join('<i class="d"></i>' if k < i else ('<i class="c"></i>' if k == i else '<i></i>') for k in range(n)) + '</div>')
        if i + 1 < len(arts):
            nf = arts[i + 1]
            after += (f'\n<a class="next-card" href="./{nf}"><span class="next-label">{L["next"]}</span>'
                      f'<span class="next-title">{c[nf][0]}</span></a>')
        else:
            after += f'\n<a class="next-card" href="{trainer}"><span class="next-title">{L["finish"]}</span></a>'
        after += f'\n<p class="back-link"><a class="series-back" href="./{HUB}">{L["index"]}</a></p>'
    if fn in EXTRA:
        others = "".join(f'<li><a href="./{f}">{c[f][0]}</a></li>' for f in EXTRA if f != fn and f in c)
        after += f'\n<h2>{L["more"]}</h2>\n<ul class="more-list">{others}</ul>'
    if fn == HOWTO:
        after += f'\n<a class="next-card" href="./{HUB}"><span class="next-title">{L["toguide"]}</span></a>'
    if fn == CHART or fn in EXTRA:
        after += f'\n<p class="back-link"><a class="series-back" href="./{HUB}">{L["index"]}</a></p>'
    # 構造化データ: パンくず（トレーナー > 解説ガイド > 記事）と記事の情報
    crumbs = [(L["site"], BASE + ("" if lang == "ja" else "?lang=" + lang))]
    if fn not in (HUB, HOWTO):
        crumbs.append((L["guide"], BASE + L["dir"] + HUB))
    crumbs.append((title, url))
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "name": nm, "item": u} for k, (nm, u) in enumerate(crumbs)]}]
    person = {"@type": "Person", "name": "happytaro0103", "url": "https://github.com/happytaro0103"}
    if fn in arts or fn in EXTRA or fn in (CHART, HOWTO):
        graph.append({"@type": "Article", "headline": title, "description": desc, "inLanguage": lang, "url": url,
                      "mainEntityOfPage": url, "author": person, "publisher": person})
    elif fn == HUB:
        graph.append({"@type": "CollectionPage", "name": title, "description": desc, "inLanguage": lang, "url": url})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    # フッター：規約・プライバシー・お問い合わせ（親ページの共通のページ。灰色・矢印なし）
    footer = "".join(f'<a href="{SITE}{L["dir"]}{f}">{L[k]}</a>' for f, k in (("terms.html", "privacy"), ("contact.html", "contact")))
    # 言語の選択（ブラックジャック版と同じ。選ぶと言語を覚えて、その言語の同じページへ）
    options = "".join(f'<option value="{l}" lang="{l}" data-href="{rel(lang, l, fn)}"{" selected" if l == lang else ""}>{LANG[l]["name"]}</option>' for l in ORDER)
    # 他の言語版（検索エンジン向け）
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE + LANG[l]["dir"] + fn}">' for l in ORDER)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{BASE + fn}">'
    # 保存済みの言語（バカラ版、なければブラックジャック版）→ なければ端末の言語で、その言語のページへ移る（ブラックジャック版と同じ）。
    # 解説ページがない言語は英語のページへ。検索ロボットは移動させない
    relmap = json.dumps({l: rel(lang, l, fn) for l in ORDER})
    redirect = ("<script>(function(){try{var M=" + relmap + ",P='" + lang + "';"
                "var w=localStorage.getItem('bacLang')||localStorage.getItem('bjLang');"
                "if(!w){if(/bot|crawl|spider|slurp|mediapartners|google-inspectiontool|lighthouse/i.test(navigator.userAgent))return;"
                "var n=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase();"
                "w=n.indexOf('ja')===0?'ja':n.indexOf('es')===0?'es':n.indexOf('ko')===0?'ko':n.indexOf('zh')===0?(/hant|tw|hk|mo/.test(n)?'zh-Hant':'zh-Hans'):'en';}"
                "if(!M[w])w='en';"
                "if(w!==P)location.replace(M[w]);}catch(e){}})();</script>")
    badge = L["howto"] if fn == HOWTO else L["guide"]
    robots = '\n<meta name="robots" content="noindex">' if NOINDEX else ""
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">{robots}
<meta name="google-adsense-account" content="ca-pub-8958269603705149">
<script>/* トレーナーで選んだ文字の大きさを、表示前に反映する */try{{var t=parseFloat(localStorage.getItem('bacTextScale'));if(t>=0.85&&t<=1.8)document.documentElement.style.setProperty('--ts',t);}}catch(e){{}}</script>
<title>{full_title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{PARENT[lang]}">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:title" content="{html.escape(full_title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#0a3d2e">
<link rel="icon" href="{up}icon-192.png?v={ICON_VER}">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png?v={ICON_VER}">
<meta property="og:image" content="{BASE}icon-512.png?v={ICON_VER}">
<link rel="stylesheet" href="{up}guide.css?v={CSS_VER}">
<script type="application/ld+json">{ld}</script>
{redirect}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8958269603705149" crossorigin="anonymous"></script>
</head>
<body>
<header class="site">
  <div class="site-title"><a class="site-parent" href="{SITE}{L['dir']}">{PARENT[lang]}</a><span class="sep"> / </span><a class="crumb-app" href="{trainer_rel(lang)}">{APP[lang]}</a><span class="sep"> / </span><span class="crumb-cur">{badge}</span></div>
  <div class="play-header"><a class="back-btn" href="{back_href}">{back_label}</a>{prog}<span class="mode-badge">{badge}</span></div>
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
<footer>
  <p class="footer-links">{footer}</p>
  <label class="lang-picker" title="Language">{GLOBE}<select aria-label="Language / 言語" onchange="try{{localStorage.setItem('bacLang',this.value)}}catch(e){{}}location.href=this.options[this.selectedIndex].dataset.href">{options}</select></label>
</footer>
<script>/* 記事の進み具合のバー：今の記事の線は、記事のどこまで見たか（画面の下端の位置）まで塗る（入門のレッスン中と同じ見せ方。ブラックジャック版と同じ） */
(function(){{var c=document.querySelector('.tut-prog i.c'),s=document.querySelector('.page-content');if(!c||!s)return;
function u(){{var h=s.scrollHeight,p=h>0?Math.min(1,(s.scrollTop+s.clientHeight)/h):1;c.style.setProperty('--p',Math.round(p*100)+'%');}}
s.addEventListener('scroll',u,{{passive:true}});window.addEventListener('resize',u);u();}})();</script>
</body>
</html>
'''


def main():
    count = 0
    groups = [[(l, BASE + ("" if l == "ja" else "?lang=" + l)) for l in TRAINER_LANGS]]
    for lang in ORDER:
        d = os.path.join(REPO, LANG[lang]["dir"])
        os.makedirs(d, exist_ok=True)
        arts, others = pages_for(lang)
        for fn in arts + others:
            with open(os.path.join(d, fn), "w", encoding="utf-8") as f:
                # 本文の歯車の絵文字「⚙」は、トレーナーと同じ線画の SVG に置き換える（絵文字は端末で絵が変わるため）
                f.write(page(lang, fn).replace("\u2699", GEAR_SVG))
            count += 1
    for fn in pages_for("ja")[0] + pages_for("ja")[1]:
        groups.append([(l, BASE + LANG[l]["dir"] + fn) for l in ORDER])
    # サイトマップ（トレーナーと全ページ。親ページの「サイトマップの目次」から読まれる）
    today = datetime.date.today().isoformat()
    # 言語違いのページは、互いを xhtml:link で示す（ブラックジャック版と同じ）
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    n = 0
    for g in groups:
        alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{html.escape(u)}"/>' for l, u in g)
        for _, u in g:
            sm.append(f"  <url>\n    <loc>{html.escape(u)}</loc>\n    <lastmod>{today}</lastmod>{alt}\n  </url>")
            n += 1
    sm.append("</urlset>\n")
    with open(os.path.join(REPO, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm))
    print("generated", count, "pages,", n, "sitemap urls")


if __name__ == "__main__":
    main()
