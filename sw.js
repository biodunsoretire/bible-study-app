const CACHE_NAME = "daily-word-365-v74";
const ASSETS = [
  "./",
  "./index.html",
  "./LICENSE",
  "./COPYRIGHT.md",
  "./TRADEMARKS.md",
  "./BIBLE_TRANSLATION_CATALOG.md",
  "./dictionaries/README.md",
  "./dictionaries/WEBSTER-1828-LICENSE.txt",
  "./dictionaries/strongs.json",
  "./dictionaries/webster1828-01.csv",
  "./dictionaries/webster1828-02.csv",
  "./dictionaries/webster1828-03.csv",
  "./dictionaries/webster1828-04.csv",
  "./dictionaries/webster1828-05.csv",
  "./dictionaries/webster1828-06.csv",
  "./dictionaries/webster1828-07.csv",
  "./dictionaries/webster1828-08.csv",
  "./dictionaries/webster1828-09.csv",
  "./dictionaries/webster1828-10.csv",
  "./dictionaries/webster1828-11.csv",
  "./dictionaries/webster1828-12.csv",
  "./dictionaries/webster1828-13.csv",
  "./dictionaries/webster1828-14.csv",
  "./dictionaries/smith/a.json",
  "./dictionaries/smith/b.json",
  "./dictionaries/smith/c.json",
  "./dictionaries/smith/d.json",
  "./dictionaries/smith/e.json",
  "./dictionaries/smith/f.json",
  "./dictionaries/smith/g.json",
  "./dictionaries/smith/h.json",
  "./dictionaries/smith/i.json",
  "./dictionaries/smith/j.json",
  "./dictionaries/smith/k.json",
  "./dictionaries/smith/l.json",
  "./dictionaries/smith/m.json",
  "./dictionaries/smith/n.json",
  "./dictionaries/smith/o.json",
  "./dictionaries/smith/p.json",
  "./dictionaries/smith/q.json",
  "./dictionaries/smith/r.json",
  "./dictionaries/smith/s.json",
  "./dictionaries/smith/t.json",
  "./dictionaries/smith/u.json",
  "./dictionaries/smith/v.json",
  "./dictionaries/smith/w.json",
  "./dictionaries/smith/y.json",
  "./dictionaries/smith/z.json",
  "./manifest.json",
  "./offline-library/manifest.json",
  "./icon.svg",
  "./icon.svg",
  "./icon-512.png"
];

self.addEventListener("install", (event) => {
  // Install only the lightweight app shell. Large Bible/commentary packs are
  // cached on demand, so first installation is not held hostage by the library.
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS))
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;
  const url = new URL(event.request.url);

  // API/licensing endpoints must remain live network requests. They are not
  // required to render the locally bundled app shell or downloaded resources.
  if (url.hostname === "silent-cherry-b51a.biodunsoretire.workers.dev" ||
      url.hostname === "pkg.api.bible" ||
      url.hostname === "fums.api.bible") {
    event.respondWith(fetch(event.request));
    return;
  }

  if (url.origin === location.origin) {
    event.respondWith((async () => {
      const cache = await caches.open(CACHE_NAME);
      const cached = await cache.match(event.request);

      // Serve local bytes immediately. Refresh the cache in the background
      // whenever a connection is available.
      const refresh = fetch(event.request).then((response) => {
        if (response && response.ok) {
          cache.put(event.request, response.clone()).catch(() => {});
        }
        return response;
      });

      if (cached) {
        refresh.catch(() => {});
        return cached;
      }

      try {
        return await refresh;
      } catch (error) {
        if (event.request.mode === "navigate") {
          const shell = await cache.match("./index.html");
          if (shell) return shell;
        }
        return new Response("This resource is not available offline yet.", {
          status: 503,
          headers: { "Content-Type": "text/plain; charset=utf-8" }
        });
      }
    })());
    return;
  }

  event.respondWith(
    caches.match(event.request).then((cached) => {
      if (cached) return cached;
      return fetch(event.request)
        .then((response) => {
          if (response && response.status === 200) {
            const copy = response.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
          }
          return response;
        })
        .catch(() => new Response(JSON.stringify({ offline: true }), {
          headers: { "Content-Type": "application/json" }
        }));
    })
  );
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  event.waitUntil(
    clients.matchAll({ type: "window", includeUncontrolled: true }).then((clientList) => {
      for (const client of clientList) {
        if ("focus" in client) return client.focus();
      }
      if (clients.openWindow) return clients.openWindow("./index.html");
    })
  );
});

self.addEventListener("periodicsync", (event) => {
  if (event.tag === "daily-word-reminder") {
    event.waitUntil(
      self.registration.showNotification("Daily Word 365", {
        body: "Your daily 5-Chapter reading and Deep Study chapter are ready.",
        icon: "./icon.svg",
        badge: "./icon.svg",
        tag: "daily-word-reminder"
      })
    );
  }
});