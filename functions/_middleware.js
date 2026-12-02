// 2-dec-2026: maldivesscore.com is the only canonical host. The old Cloudflare Pages address (and preview
// deploy URLs) and www redirect permanently to the same path on the apex domain, keeping SEO in one place.
export async function onRequest({ request, next }) {
  const u = new URL(request.url);
  if (u.hostname.endsWith(".pages.dev") || u.hostname === "www.maldivesscore.com") {
    u.hostname = "maldivesscore.com"; u.port = "";
    return Response.redirect(u.toString(), 301);
  }
  return next();
}
