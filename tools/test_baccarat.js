#!/usr/bin/env node
/*
 * baccarat.js の試験。
 * 1. 3枚目のルールを、仕様書の表（下の BANKER_TABLE）と全マス照合する。
 * 2. playRound で全部の組み合わせを数え上げ、tools/enumerate.py の結果（tools/odds.json）と照合する。
 * 使い方: python3 tools/enumerate.py && node tools/test_baccarat.js
 */
'use strict';
const path = require('path');
const B = require(path.join(__dirname, '..', 'baccarat.js'));
const odds = require(path.join(__dirname, 'odds.json'));

let fails = 0;
function check(cond, msg) {
  if (!cond) { fails++; console.error('NG: ' + msg); }
}

// --- 1. 表との照合 ---
// 行：バンカーの点数 0〜7、列：プレイヤーの3枚目 0〜9。D=引く、S=引かない。
const BANKER_TABLE = [
  'DDDDDDDDDD', // 0
  'DDDDDDDDDD', // 1
  'DDDDDDDDDD', // 2
  'DDDDDDDDSD', // 3：8 のときだけ引かない
  'SSDDDDDDSS', // 4：2〜7
  'SSSSDDDDSS', // 5：4〜7
  'SSSSSSDDSS', // 6：6・7
  'SSSSSSSSSS'  // 7
];
for (let b = 0; b <= 7; b++) {
  for (let p3 = 0; p3 <= 9; p3++) {
    const r = B.bankerRule(b, p3);
    check(r.draw === (BANKER_TABLE[b][p3] === 'D'), `バンカー ${b} × 3枚目 ${p3}`);
    check(typeof B.ruleText(r.rule, 'ja') === 'string', `理由の文章がない: ${r.rule}`);
  }
  // プレイヤー側が引かなかったとき
  check(B.bankerRule(b, null).draw === (b <= 5), `バンカー ${b}（プレイヤー側は引かなかった）`);
}
for (let p = 0; p <= 7; p++) check(B.playerRule(p).draw === (p <= 5), `プレイヤー ${p}`);
check(B.cardValue(1) === 1 && B.cardValue(9) === 9 && B.cardValue(10) === 0 && B.cardValue(13) === 0, 'cardValue');
check(B.handTotal([7, 8]) === 5 && B.handTotal([13, 9]) === 9 && B.handTotal([5, 5]) === 0, 'handTotal');

// --- 2. 数え上げとの照合 ---
// 山札の中身を点数ごとの枚数で持ち、playRound に配る順を与えて全部の分かれ道をたどる。
const decks = odds.decks;
const NEED_MORE = {};
const sum = { player: 0, banker: 0, tie: 0, banker_3card7: 0, banker_six: 0 };

function walk(prefix) {
  let i = 0;
  let result;
  try {
    result = B.playRound(() => {
      if (i >= prefix.length) throw NEED_MORE;
      const v = prefix[i++];
      return v === 0 ? 10 : v; // 点数 0 は 10 の札で代表させる
    });
  } catch (e) {
    if (e !== NEED_MORE) throw e;
    for (let v = 0; v <= 9; v++) walk(prefix.concat(v));
    return;
  }
  if (i !== prefix.length) return; // ここまで深く配られない分かれ道（上の段で数えている）
  // この並びが出る確率
  const cnt = [16 * decks].concat(Array(9).fill(4 * decks));
  let n = 52 * decks, prob = 1;
  for (const v of prefix) { prob *= cnt[v] / n; cnt[v]--; n--; }
  sum[result.winner] += prob;
  if (result.winner === 'banker') {
    if (result.bankerTotal === 7 && result.banker.length === 3) sum.banker_3card7 += prob;
    if (result.bankerTotal === 6) sum.banker_six += prob;
  }
}
walk([]);

for (const k of Object.keys(sum)) {
  check(Math.abs(sum[k] - odds.prob[k]) < 1e-12, `確率 ${k}: JS ${sum[k]} / Python ${odds.prob[k]}`);
}
const edge = {
  banker_5pct: -(0.95 * sum.banker - sum.player),
  player: -(sum.player - sum.banker),
  nocomm_3card7_push: -((sum.banker - sum.banker_3card7) - sum.player),
  nocomm_six_half: -(sum.banker - 0.5 * sum.banker_six - sum.player)
};
for (const k of Object.keys(edge)) {
  check(Math.abs(edge[k] - odds.house_edge[k]) < 1e-12, `控除率 ${k}: JS ${edge[k]} / Python ${odds.house_edge[k]}`);
}

if (fails) { console.error(`${fails} 件の不一致`); process.exit(1); }
console.log('OK：3枚目のルール（表）と、確率・控除率（数え上げ）がすべて一致');
for (const k of Object.keys(sum)) console.log(`  ${k}: ${(sum[k] * 100).toFixed(4)}%`);
