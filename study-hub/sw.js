// Study Hub Service Worker — Network-First (luôn cập nhật khi có mạng, chạy offline 100% khi mất mạng)
const CACHE_PREFIX = self.registration.scope + 'study-hub-';
const CACHE_NAME = CACHE_PREFIX + 'v1';
const CORE_ASSETS = [
  './',
  './index.html',
  './manifest.json',
  './subjects.json',
  './icon-192.png',
  './icon-512.png',
  './apple-touch-icon.png'
];

async function cacheAllSubjects(cache) {
  try {
    const res = await fetch('./subjects.json', { cache: 'no-store' });
    if (!res.ok) return;
    await cache.put('./subjects.json', res.clone());
    const list = await res.json();
    const urls = list.map(s => './' + String(s.file || '').replace(/^\.?\//, '')).filter(Boolean);
    await Promise.allSettled(urls.map(u => cache.add(u)));
  } catch (_) {}
}

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    await cache.addAll(CORE_ASSETS);
    await cacheAllSubjects(cache);
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => k.startsWith(CACHE_PREFIX) && k !== CACHE_NAME).map(k => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'CACHE_ALL') {
    event.waitUntil((async () => {
      const cache = await caches.open(CACHE_NAME);
      await cache.addAll(CORE_ASSETS);
      await cacheAllSubjects(cache);
      const clients = await self.clients.matchAll();
      clients.forEach(c => c.postMessage({ type: 'CACHE_DONE' }));
    })());
  }
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  if (!url.href.startsWith(self.registration.scope)) return;

  // Network-first: có mạng thì lấy bản mới nhất và cập nhật cache; rớt mạng thì trả từ cache
  event.respondWith((async () => {
    const cache = await caches.open(CACHE_NAME);
    try {
      const fresh = await fetch(event.request, { cache: 'no-cache' });
      if (fresh && fresh.ok) {
        cache.put(event.request, fresh.clone());
      }
      return fresh;
    } catch (_) {
      const cached = await cache.match(event.request, { ignoreSearch: true });
      if (cached) return cached;
      return cache.match('./index.html');
    }
  })());
});
