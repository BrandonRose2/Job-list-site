const html = Bun.file(new URL("./index.html", import.meta.url));

Bun.serve({
  port: Number(process.env.PORT) || 3000,
  fetch(req) {
    const { pathname } = new URL(req.url);
    if (pathname === "/health") return new Response("ok");
    if (pathname === "/" || pathname === "/index.html") {
      return new Response(html, {
        headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-cache" },
      });
    }
    return new Response("Not found", { status: 404 });
  },
});

console.log(`Serving jobs page on port ${Number(process.env.PORT) || 3000}`);
