// Group-price form handler (done by Claude Duet acting as Chief IT Officer).
// Runs as a small Cloudflare Worker on the route <domain>/api/quote. Not deployed.
// Pages Functions cannot use the send-email binding (checked 16 Dec 2026 on
// developers.cloudflare.com/pages/functions/bindings), so this is a Worker, not a Pages Function.
// Settings Mr P adds in Cloudflare at go-live (website/GO-LIVE.md). None are in this file:
//   TURNSTILE_SECRET  secret    Turnstile secret key
//   SITE_HOST         variable  the shop's host name, for example acacialantern.com
//   QUOTE_TO          variable  the verified company inbox that receives requests
//   QUOTE_FROM        variable  a sending address on our own domain
//   SEND_EMAIL        binding   Cloudflare Email Sending binding (free when sending to a verified address)
// Nothing is stored. Rate limiting is a Cloudflare WAF rule on /api/quote (GO-LIVE.md).

export const FIELDS = { name: 100, organisation: 150, country: 80, email: 200, quantity: 20, message: 2000 };
const LABELS = { name: "your name", organisation: "your school, church or shop", country: "your country", email: "your email address", quantity: "how many copies", message: "your message" };
const REQUIRED = ["name", "organisation", "country", "email", "quantity"];
const EMAIL_RE = /^[^\s@<>"]{1,64}@[^\s@<>"]{1,190}\.[A-Za-z]{2,24}$/;
const MAX_BODY = 10000;

function clean(v) {
  // plain text only; strip control characters except newlines (kept only in the message)
  return String(v ?? "").replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, "").trim();
}

function page(status, title, msg) {
  // title and msg are always our own fixed text, never what the visitor typed.
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${title} - Acacia Lantern Publishing</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/css/site.css"></head><body><main class="wrap" id="main"><h1>${title}</h1><p>${msg}</p><p><a href="/bulk/">Go back to the form</a></p></main></body></html>`;
  return new Response(html, { status, headers: {
    "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store",
    "Content-Security-Policy": "default-src 'none'; style-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'",
    "X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin" } });
}
const problem = (status, msg) => page(status, "Please check the form", msg);

function sent(env) {
  return new Response(null, { status: 303, headers: { Location: `https://${env.SITE_HOST}/bulk/sent/`, "Cache-Control": "no-store" } });
}

// makeMessage(from, to, raw) builds the platform's EmailMessage; passed in so tests can run in Node.
export async function handleQuote(request, env, makeMessage, fetchFn = fetch) {
  if (request.method !== "POST") return new Response("Method not allowed", { status: 405, headers: { Allow: "POST" } });
  if (!env.SITE_HOST || !env.QUOTE_TO || !env.QUOTE_FROM || !env.TURNSTILE_SECRET) {
    return page(503, "Form not ready", "This form is not switched on yet. Please try again later.");
  }
  // Only accept posts from our own pages (browsers always send Origin on a cross-site form post).
  const origin = request.headers.get("Origin");
  if (origin !== null && origin !== `https://${env.SITE_HOST}`) return problem(403, "The form could not be read. Please try again.");
  const ct = request.headers.get("Content-Type") || "";
  if (!ct.toLowerCase().startsWith("application/x-www-form-urlencoded")) return problem(400, "The form could not be read. Please try again.");
  if (Number(request.headers.get("Content-Length") || 0) > MAX_BODY) return problem(413, "The form was too long to send.");
  const text = await request.text();               // also catches bodies sent without a length
  if (text.length > MAX_BODY) return problem(413, "The form was too long to send.");
  const form = new URLSearchParams(text);

  if (clean(form.get("website"))) return sent(env); // honeypot: pretend it worked

  const check = await fetchFn("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
    method: "POST",
    body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: String(form.get("cf-turnstile-response") || ""),
                                remoteip: request.headers.get("CF-Connecting-IP") || "" }),
  }).then(r => r.json()).catch(() => ({ success: false }));
  if (!check.success || (check.hostname && check.hostname !== env.SITE_HOST)) {
    return problem(400, "Please go back and complete the check that you are a person.");
  }

  const data = {};
  for (const [f, max] of Object.entries(FIELDS)) {
    const v = clean(form.get(f));
    if (REQUIRED.includes(f) && !v) return problem(400, `Please fill in ${LABELS[f]}.`);
    if (v.length > max) return problem(400, `${LABELS[f][0].toUpperCase()}${LABELS[f].slice(1)} is too long.`);
    data[f] = f === "message" ? v : v.replace(/[\r\n]+/g, " ");
  }
  if (!EMAIL_RE.test(data.email)) return problem(400, "Please check the email address.");
  const books = form.getAll("books").map(clean).filter(b => /^[a-z0-9-]{1,80}$/.test(b)).slice(0, 20);

  const body = [
    "New quote request from the website.", "",
    `Name: ${data.name}`, `Organisation: ${data.organisation}`, `Country: ${data.country}`,
    `Email: ${data.email}`, `Books: ${books.join(", ") || "not chosen"}`, `Quantity: ${data.quantity}`, "",
    "Message:", data.message || "(none)", "",
    "Treat links in this message with care: anyone can type into the form.",
    "Delete this email 12 months after the last contact unless it becomes an order.",
  ].join("\r\n");
  const raw = [
    `From: Acacia Lantern website <${env.QUOTE_FROM}>`, `To: <${env.QUOTE_TO}>`,
    "Subject: Quote request", "MIME-Version: 1.0", "Content-Type: text/plain; charset=utf-8",
    "Content-Transfer-Encoding: 8bit", `Message-ID: <${crypto.randomUUID()}@${env.QUOTE_FROM.split("@")[1]}>`, "", body,
  ].join("\r\n");
  // The visitor's text goes only in the body, never in a header, so it cannot add headers or recipients.
  try {
    await env.SEND_EMAIL.send(makeMessage(env.QUOTE_FROM, env.QUOTE_TO, raw));
  } catch {
    return page(502, "Sorry, that did not go through", "We could not pass your request on just now. Please try again in a few minutes.");
  }
  return sent(env);
}
