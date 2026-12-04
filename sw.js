// オフライン対応用の Service Worker（ブラックジャック版の sw.js と同じ考え方）
// - 自サイトのファイルは「ネットワーク優先」: 常に最新を取得し、オフライン時だけ保存済みのものを使う
// - 広告など外部サイトへのリクエストには関与しない（古い広告スクリプトを使い回さないため）
// - トレーナーを変えたら、必ず CACHE_NAME の番号を上げる（上げ忘れると古い画面が残る）
// - ブラックジャック版と同じドメイン（happytaro0103.github.io）なので、保存の置き場所（Cache Storage）を共有している。
//   古い保存を消すときは、名前が CACHE_PREFIX で始まるもの（バカラ版のもの）だけを消す
const CACHE_PREFIX = 'bac-trainer-cache-';
const CACHE_NAME = CACHE_PREFIX + 'v58';
const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './baccarat.js',
  './guide.css',
  './manifest.webmanifest',
  './icon-192.png',
  './icon-512.png',
  './apple-touch-icon.png',
  './icon-menu.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS_TO_CACHE))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k.startsWith(CACHE_PREFIX) && k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  if (new URL(req.url).origin !== self.location.origin) return;
  // このアプリの範囲（/baccarat-trainer/）の外のページには関与しない
  if (!req.url.startsWith(self.registration.scope)) return;

  event.respondWith(
    // GitHub Pages はページを10分間ブラウザに保存してよいと配信するため、
    // 'no-cache' で毎回サーバーに更新の有無を確認する（更新がなければ確認だけで済む）
    fetch(req, { cache: 'no-cache' })
      .then((response) => {
        if (response.ok) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, copy));
        }
        return response;
      })
      .catch(() => caches.match(req, { ignoreSearch: true }))
  );
});
