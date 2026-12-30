/* Serviço do painel da Açaí na Garrafa Teofilândia: recebe os avisos de novo pedido (push). Não guarda cache nem mexe nas páginas. */
self.addEventListener("install", function () { self.skipWaiting(); });
self.addEventListener("activate", function (e) { e.waitUntil(self.clients.claim()); });
self.addEventListener("push", function (e) {
  var d = {};
  try { d = e.data ? e.data.json() : {}; } catch (x) { d = { body: e.data ? e.data.text() : "" }; }
  e.waitUntil(self.registration.showNotification(d.title || "Novo pedido", {
    body: d.body || "",
    icon: "/icone-192.png",
    tag: d.tag || "teo",
    renotify: true,
    data: { url: d.url || "/painel.html" }
  }));
});
self.addEventListener("notificationclick", function (e) {
  e.notification.close();
  var url = new URL((e.notification.data && e.notification.data.url) || "/painel.html", self.location.origin).href;
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(function (list) {
    for (var i = 0; i < list.length; i++) {
      var c = list[i];
      if (c.url.indexOf(self.location.origin + "/painel") === 0 && "focus" in c) return c.focus();
    }
    return self.clients.openWindow(url);
  }));
});
