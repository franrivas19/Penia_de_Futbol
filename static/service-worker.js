const CACHE_NAME = 'flask-pwa-cache-v1';
const urlsToCache = [
  '/',
  '/static/css/styles.css',
  '/static/icons/icon-192x192.png',
  '/static/icons/icon-512x512.png',
  // Añadir cualquier archivo adicional que desees cachear
];

// Instalación del Service Worker
self.addEventListener('install', (event) => {
  console.log('Service Worker instalado');
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => {
        return cache.addAll(urlsToCache);
      })
  );
});

// Activación del Service Worker
self.addEventListener('activate', (event) => {
  console.log('Service Worker activado');
  event.waitUntil(self.clients.claim());  // Asegura que el Service Worker controle las páginas inmediatamente
});

// Interceptación de solicitudes
self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request)
      .then((cachedResponse) => {
        if (cachedResponse) {
          return cachedResponse; // Devuelve desde la caché si está disponible
        }
        return fetch(event.request); // Si no está en la caché, realiza la solicitud normalmente
      })
  );
});
