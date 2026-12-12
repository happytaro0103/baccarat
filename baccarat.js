/*
 * バカラ（プント・バンコ）の判定。
 * ブラウザでは window.Baccarat、Node では require('./baccarat.js') で使う。
 * 理由の文章は RULE_TEXT に言語ごとに持つ（日本語・英語・スペイン語・繁体字・韓国語。簡体字は画面の側で繁体字を変換する。無い言語は英語、それも無ければ日本語）。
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
    },
    en: {
      natural: 'One hand has 8 or 9 with its first two cards (a natural), so both hands stand (no third card).',
      p_draw: 'The Player draws on 0–5.',
      p_stand: 'The Player stands on 6 or 7.',
      b_ps_draw: 'When the Player stands, the Banker draws on 0–5.',
      b_ps_stand: 'When the Player stands, the Banker also stands on 6 or 7.',
      b_0_2: 'On 0–2, the Banker always draws.',
      b_3: 'On 3, the Banker stands only when the Player\'s third card is 8 (otherwise draws).',
      b_4: 'On 4, the Banker draws when the Player\'s third card is 2–7.',
      b_5: 'On 5, the Banker draws when the Player\'s third card is 4–7.',
      b_6: 'On 6, the Banker draws only when the Player\'s third card is 6 or 7.',
      b_7: 'On 7, the Banker stands.'
    },
    es: {
      natural: 'Una mano tiene 8 o 9 con sus dos primeras cartas (natural), así que las dos se plantan (sin tercera carta).',
      p_draw: 'El Jugador pide con 0–5.',
      p_stand: 'El Jugador se planta con 6 o 7.',
      b_ps_draw: 'Cuando el Jugador se planta, la Banca pide con 0–5.',
      b_ps_stand: 'Cuando el Jugador se planta, la Banca también se planta con 6 o 7.',
      b_0_2: 'Con 0–2, la Banca siempre pide.',
      b_3: 'Con 3, la Banca se planta solo si la tercera carta del Jugador es 8 (si no, pide).',
      b_4: 'Con 4, la Banca pide si la tercera carta del Jugador es 2–7.',
      b_5: 'Con 5, la Banca pide si la tercera carta del Jugador es 4–7.',
      b_6: 'Con 6, la Banca pide solo si la tercera carta del Jugador es 6 o 7.',
      b_7: 'Con 7, la Banca se planta.'
    },
    // 簡体字（zh-Hans）は、画面の側で繁体字を変換して使う
    'zh-Hant': {
      natural: '任一方前兩張牌是8或9點（例牌），所以雙方都停牌（不補第三張牌）。',
      p_draw: '閒家0～5點補牌。',
      p_stand: '閒家6、7點停牌。',
      b_ps_draw: '閒家停牌時，莊家0～5點補牌。',
      b_ps_stand: '閒家停牌時，莊家6、7點也停牌。',
      b_0_2: '莊家0～2點一定補牌。',
      b_3: '莊家3點時，只有閒家第三張牌是8才停牌（其他都補牌）。',
      b_4: '莊家4點時，閒家第三張牌是2～7就補牌。',
      b_5: '莊家5點時，閒家第三張牌是4～7就補牌。',
      b_6: '莊家6點時，只有閒家第三張牌是6或7才補牌。',
      b_7: '莊家7點停牌。'
    },
    ko: {
      natural: '어느 한쪽이 처음 2장으로 8이나 9(내추럴)이므로 양쪽 모두 스탠드(세 번째 카드를 받지 않음).',
      p_draw: '플레이어는 0~5면 드로우.',
      p_stand: '플레이어는 6·7이면 스탠드.',
      b_ps_draw: '플레이어가 스탠드했을 때는 뱅커도 0~5면 드로우.',
      b_ps_stand: '플레이어가 스탠드했을 때는 뱅커도 6·7이면 스탠드.',
      b_0_2: '뱅커가 0~2면 항상 드로우.',
      b_3: '뱅커가 3이면 플레이어의 세 번째 카드가 8일 때만 스탠드(그 밖에는 드로우).',
      b_4: '뱅커가 4면 플레이어의 세 번째 카드가 2~7일 때 드로우.',
      b_5: '뱅커가 5면 플레이어의 세 번째 카드가 4~7일 때 드로우.',
      b_6: '뱅커가 6이면 플레이어의 세 번째 카드가 6·7일 때만 드로우.',
      b_7: '뱅커가 7이면 스탠드.'
    }
  };

  function ruleText(id, lang) {
    var t = RULE_TEXT[lang] || RULE_TEXT.en;
    return t[id] || RULE_TEXT.en[id] || RULE_TEXT.ja[id];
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
