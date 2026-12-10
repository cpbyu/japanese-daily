// 離線快取：網頁外框先用快取（秒開）再背景更新；講義資料優先抓最新、抓不到才用快取。
const VERSION = 'jd-v1';
const SHELL = ['./', 'index.html', 'config.js', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png'];
const FIREBASE = 'https://www.gstatic.com/firebasejs/';

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

function fromNetwork(req, cache) {
  return fetch(req).then(res => { if (res && res.ok) cache.put(req, res.clone()); return res; });
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);

  // Firebase 程式庫（網址含版本號，不會變）：有快取就直接用
  if (req.url.startsWith(FIREBASE)) {
    e.respondWith(caches.open(VERSION).then(c => c.match(req).then(hit => hit || fromNetwork(req, c))));
    return;
  }
  if (url.origin !== location.origin) return; // 登入、資料庫等其他服務一律直接連線

  // 講義資料：先抓最新，3 秒沒回應或離線才用快取
  if (url.pathname.includes('/data/')) {
    e.respondWith(caches.open(VERSION).then(c => {
      const net = fromNetwork(req, c);
      const timeout = new Promise(r => setTimeout(r, 3000)).then(() => c.match(req, { ignoreSearch: true }));
      return Promise.race([net, timeout]).then(r => r || net).catch(() => c.match(req, { ignoreSearch: true }));
    }));
    return;
  }

  // 網頁外框、圖示：先給快取（秒開），同時背景更新
  e.respondWith(caches.open(VERSION).then(c => c.match(req, { ignoreSearch: true }).then(hit => {
    const net = fromNetwork(req, c).catch(() => hit);
    return hit || net;
  })));
});
