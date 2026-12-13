const STATIC_CACHE = 'daily-word-static-v7';
const DATA_CACHE = 'daily-word-data-v2';

const APP_SHELL = [
  './',
  './index.html',
  './manifest.json',
  './icon-192.png',
  './icon-512.png'
];

self.addEventListener('install', (event) => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(STATIC_CACHE).then((cache) => cache.addAll(APP_SHELL))
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((key) => key !== STATIC_CACHE && key !== DATA_CACHE)
          .map((key) => caches.delete(key))
      )
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);

  if (url.origin === location.origin) {
    event.respondWith(
      fetch(event.request)
        .then((res) => {
          const copy = res.clone();
          caches.open(STATIC_CACHE).then((c) => c.put(event.request, copy));
          return res;
        })
        .catch(() => caches.match(event.request))
    );
    return;
  }

  if (
    url.hostname.includes('bolls.life') ||
    url.hostname.includes('helloao.org') ||
    url.hostname.includes('wikisource.org') ||
    url.hostname.includes('wikipedia.org') ||
    url.hostname.includes('dictionaryapi.dev')
  ) {
    event.respondWith(
      caches.open(DATA_CACHE).then(async (cache) => {
        const cached = await cache.match(event.request);
        if (cached) return cached;
        try {
          const fresh = await fetch(event.request);
          if (fresh && fresh.ok) cache.put(event.request, fresh.clone());
          return fresh;
        } catch (err) {
          return new Response(JSON.stringify({ offline: true }), {
            headers: { 'Content-Type': 'application/json' }
          });
        }
      })
    );
  }
});

// Handle native Android notification tap -> open or focus Daily Word 365
self.addEventListener('notificationclick', (event) => {
  event.notification.close();
  event.waitUntil(
    clients.matchAll({ type: 'window', includeUncontrolled: true }).then((clientList) => {
      for (const client of clientList) {
        if ('focus' in client) return client.focus();
      }
      if (clients.openWindow) return clients.openWindow('./');
    })
  );
});

// Optional background periodic sync reminder if supported by Android Chrome/TWA
self.addEventListener('periodicsync', (event) => {
  if (event.tag === 'daily-word-reminder') {
    event.waitUntil(
      self.registration.showNotification('👑 Daily Word 365 — Study Time', {
        body: 'Your 5-Chapter reading and Deep Study for today are ready!',
        icon: './icon-192.png',
        badge: './icon-192.png',
        tag: 'daily-word-reminder',
        renotify: true
      })
    );
  }
});
