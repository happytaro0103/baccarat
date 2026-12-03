/*
 * バカラ（プント・バンコ）の判定。
 * ブラウザでは window.Baccarat、Node では require('./baccarat.js') で使う。
 * 理由の文章は RULE_TEXT に言語ごとに持つ（今は日本語のみ。多言語化のときに足す）。
 */
(function (root) {
  'use strict';

  // カードの点数：A=1、2〜9はそのまま、10・J・Q・K=0。rank は 1〜13（1=A, 11=J, 12=Q, 13=K）。
  function cardValue(rank) {
    return rank >= 10 ? 0 : rank;
  }

  // 手札の点数：合計の一の位。cards は rank の配列。
  function handTotal(cards) {
    var sum = 0;
    for (var i = 0; i < cards.length; i++) sum += cardValue(cards[i]);
    return sum % 10;
  }

  function isNatural(total) {
    return total >= 8;
  }

  // 理由の文章。{x} は差し込み。
  var RULE_TEXT = {
    ja: {
      natural: 'どちらかが最初の2枚で8か9（ナチュラル）なので、両方ともスタンド（3枚目を引かない）。',
      p_draw: 'プレイヤー側は0〜5ならドロー。',
      p_stand: 'プレイヤー側は6・7ならスタンド。',
      b_ps_draw: 'プレイヤー側がスタンドしたときは、バンカー側は0〜5ならドロー。',
      b_ps_stand: 'プレイヤー側がスタンドしたときは、バンカー側も6・7ならスタンド。',
      b_0_2: 'バンカー側が0〜2なら、必ずドロー。',
      b_3: 'バンカー側が3なら、プレイヤーの3枚目が8のときだけスタンド（ほかはドロー）。',
      b_4: 'バンカー側が4なら、プレイヤーの3枚目が2〜7のときにドロー。',
      b_5: 'バンカー側が5なら、プレイヤーの3枚目が4〜7のときにドロー。',
      b_6: 'バンカー側が6なら、プレイヤーの3枚目が6・7のときだけドロー。',
      b_7: 'バンカー側が7ならスタンド。'
    }
  };

  function ruleText(id, lang) {
    var t = RULE_TEXT[lang] || RULE_TEXT.ja;
    return t[id] || RULE_TEXT.ja[id];
  }

  // プレイヤー側の3枚目（ナチュラルでないときだけ呼ぶ）。total は 0〜7。
  function playerRule(total) {
    return total <= 5 ? { draw: true, rule: 'p_draw' } : { draw: false, rule: 'p_stand' };
  }

  // バンカー側の3枚目（ナチュラルでないときだけ呼ぶ）。
  // total は 0〜7。playerThird はプレイヤーの3枚目の点数（0〜9）、引かなかったときは null。
  var BANKER_DRAW = {
    // バンカーの点数 → 引くときのプレイヤーの3枚目の点数
    0: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    1: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    2: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    3: [0, 1, 2, 3, 4, 5, 6, 7, 9],
    4: [2, 3, 4, 5, 6, 7],
    5: [4, 5, 6, 7],
    6: [6, 7],
    7: []
  };
  var BANKER_RULE_ID = { 0: 'b_0_2', 1: 'b_0_2', 2: 'b_0_2', 3: 'b_3', 4: 'b_4', 5: 'b_5', 6: 'b_6', 7: 'b_7' };

  function bankerRule(total, playerThird) {
    if (playerThird === null || playerThird === undefined) {
      return total <= 5 ? { draw: true, rule: 'b_ps_draw' } : { draw: false, rule: 'b_ps_stand' };
    }
    return { draw: BANKER_DRAW[total].indexOf(playerThird) >= 0, rule: BANKER_RULE_ID[total] };
  }

  // 1回の勝負を最後まで進める。draw() は次のカードの rank を返す関数。
  // 配る順：プレイヤー、バンカー、プレイヤー、バンカー、（プレイヤーの3枚目）、（バンカーの3枚目）。
  function playRound(draw) {
    var player = [draw()], banker = [draw()];
    player.push(draw());
    banker.push(draw());
    var steps = [];
    var pt = handTotal(player), bt = handTotal(banker);

    if (isNatural(pt) || isNatural(bt)) {
      steps.push({ side: 'both', draw: false, rule: 'natural' });
    } else {
      var pr = playerRule(pt);
      steps.push({ side: 'player', draw: pr.draw, rule: pr.rule, total: pt });
      var playerThird = null;
      if (pr.draw) {
        var c = draw();
        player.push(c);
        playerThird = cardValue(c);
      }
      var br = bankerRule(bt, playerThird);
      steps.push({ side: 'banker', draw: br.draw, rule: br.rule, total: bt, playerThird: playerThird });
      if (br.draw) banker.push(draw());
    }

    pt = handTotal(player);
    bt = handTotal(banker);
    return {
      player: player,
      banker: banker,
      playerTotal: pt,
      bankerTotal: bt,
      winner: pt > bt ? 'player' : bt > pt ? 'banker' : 'tie',
      natural: steps[0].rule === 'natural',
      steps: steps
    };
  }

  var api = {
    cardValue: cardValue,
    handTotal: handTotal,
    isNatural: isNatural,
    playerRule: playerRule,
    bankerRule: bankerRule,
    playRound: playRound,
    ruleText: ruleText,
    RULE_TEXT: RULE_TEXT
  };

  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Baccarat = api;
})(typeof window !== 'undefined' ? window : this);
