// Envia notificação push para os aparelhos cadastrados em adn_push.
// Só aceita chamadas com o cabeçalho x-push-secret correto (vem do banco).
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("método não permitido", { status: 405 });
  const secret = Deno.env.get("PUSH_SECRET");
  if (!secret || req.headers.get("x-push-secret") !== secret) return new Response("proibido", { status: 403 });
  let p: Record<string, unknown> = {};
  try { p = await req.json(); } catch { /* corpo vazio */ }
  const payload = JSON.stringify({
    title: String(p.title || "Novo agendamento").slice(0, 80),
    body: String(p.body || "").slice(0, 200),
    url: String(p.url || "/painel.html"),
    tag: String(p.tag || "adn"),
  });
  webpush.setVapidDetails("https://adonisbarbearia.vercel.app", Deno.env.get("VAPID_PUBLIC")!, Deno.env.get("VAPID_PRIVATE")!);
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data, error } = await sb.from("adn_push").select("id,endpoint,p256dh,auth");
  if (error) return Response.json({ ok: false, erro: error.message }, { status: 500 });
  let enviados = 0, removidos = 0; const erros: string[] = [];
  await Promise.all((data || []).map(async (s) => {
    try {
      await webpush.sendNotification({ endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } }, payload, { TTL: 86400, urgency: "high" });
      enviados++;
    } catch (e) {
      const code = (e as { statusCode?: number }).statusCode;
      if (code === 404 || code === 410) { await sb.from("adn_push").delete().eq("id", s.id); removidos++; }
      else erros.push(String(code || (e as Error).message).slice(0, 80));
    }
  }));
  return Response.json({ ok: true, aparelhos: (data || []).length, enviados, removidos, erros });
});
