// Shows alerts only. No page caching here, so a new version of the app always loads at once.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let d = {}; try { d = e.data.json(); } catch (x) {}
  if (d.badge && self.navigator.setAppBadge) self.navigator.setAppBadge(1).catch(() => {});
  e.waitUntil(Promise.all([
    self.registration.showNotification(d.title || 'Shot Cam', {body: d.body || '', icon: 'icon-192.png', badge: 'icon-192.png', tag: d.tag || 'shotcam', data: {url: d.url || './'}}),
    self.clients.matchAll({type: 'window'}).then(w => w.forEach(c => c.postMessage('refresh')))]));
});
self.addEventListener('notificationclick', e => {
  e.notification.close(); const url = new URL(e.notification.data.url, self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({type: 'window', includeUncontrolled: true}).then(async w => {
    if (!w.length) return self.clients.openWindow(url);
    const c = await w[0].focus(); return c.navigate ? c.navigate(url).catch(() => self.clients.openWindow(url)) : null;
  }));
});
