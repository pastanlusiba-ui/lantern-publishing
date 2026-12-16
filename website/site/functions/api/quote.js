// Cloudflare Pages Function for the bulk-quote form (done by Claude Duet acting as Chief IT Officer).
// Not deployed. Mr P sets the secrets and bindings in Cloudflare at go-live (website/GO-LIVE.md):
//   TURNSTILE_SECRET  (secret)   Turnstile secret key
//   QUOTE_TO          (variable) the verified company inbox that receives requests
//   QUOTE_FROM        (variable) a sending address on our own domain
//   SEND_EMAIL        (binding)  Cloudflare Email Routing "send email" binding
// [TO VERIFY at go-live] that Pages Functions accept the send_email binding; if not, the same
// code runs as a small Worker on the route /api/quote.
// Nothing is stored. Rate limiting is a Cloudflare WAF rule on /api/quote (GO-LIVE.md).
import { EmailMessage } from "cloudflare:email";

const FIELDS = { name: 100, organisation: 150, country: 80, email: 200, quantity: 20, message: 2000 };
const LABELS = { name: "your name", organisation: "your school, church or shop", country: "your country", email: "your email address", quantity: "how many copies", message: "your message" };
const REQUIRED = ["name", "organisation", "country", "email", "quantity"];
const EMAIL_RE = /^[^\s@<>"]{1,64}@[^\s@<>"]{1,190}\.[A-Za-z]{2,24}$/;

function clean(v) {
  // plain text only; strip control characters except newlines in the message
  return String(v || "").replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, "").trim();
}

function problem(status, msg) {
  // msg is always our own fixed text, never what the visitor typed.
  const page = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Please check the form - Acacia Lantern Publishing</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/css/site.css"></head><body><main class="wrap" id="main"><h1>Please check the form</h1><p>${msg}</p><p><a href="/bulk/">Go back to the form</a></p></main></body></html>`;
  return new Response(page, { status, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
}

export async function onRequestPost({ request, env }) {
  const len = Number(request.headers.get("content-length") || 0);
  if (len > 10000) return problem(413, "The form was too long to send.");
  const ct = request.headers.get("content-type") || "";
  if (!ct.startsWith("application/x-www-form-urlencoded")) return problem(400, "The form could not be read. Please try again.");
  const form = await request.formData();

  if (clean(form.get("website"))) return Response.redirect(new URL("/bulk/sent/", request.url), 303); // honeypot

  const token = form.get("cf-turnstile-response");
  const ip = request.headers.get("CF-Connecting-IP") || "";
  const check = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
    method: "POST",
    body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: String(token || ""), remoteip: ip }),
  }).then(r => r.json()).catch(() => ({ success: false }));
  if (!check.success) return problem(400, "Please go back and complete the check that you are a person.");

  const data = {};
  for (const [f, max] of Object.entries(FIELDS)) {
    const v = clean(form.get(f));
    if (REQUIRED.includes(f) && !v) return problem(400, `Please fill in ${LABELS[f]}.`);
    if (v.length > max) return problem(400, `${LABELS[f]} is too long.`);
    data[f] = f === "message" ? v : v.replace(/\n/g, " ");
  }
  if (!EMAIL_RE.test(data.email)) return problem(400, "Please check the email address.");
  const books = form.getAll("books").map(clean).filter(b => /^[a-z0-9-]{1,80}$/.test(b)).slice(0, 20);

  const body = [
    "New quote request from the website.", "",
    `Name: ${data.name}`, `Organisation: ${data.organisation}`, `Country: ${data.country}`,
    `Email: ${data.email}`, `Books: ${books.join(", ") || "not chosen"}`, `Quantity: ${data.quantity}`, "",
    "Message:", data.message || "(none)", "",
    "Delete this email 12 months after the last contact unless it becomes an order.",
  ].join("\r\n");
  const raw = [
    `From: Acacia Lantern website <${env.QUOTE_FROM}>`, `To: <${env.QUOTE_TO}>`,
    "Subject: Quote request", "MIME-Version: 1.0", "Content-Type: text/plain; charset=utf-8",
    "Content-Transfer-Encoding: 8bit", `Message-ID: <${crypto.randomUUID()}@${String(env.QUOTE_FROM).split("@")[1]}>`, "", body,
  ].join("\r\n");
  // The visitor's address goes only in the body, never in a header, so it cannot inject headers.
  await env.SEND_EMAIL.send(new EmailMessage(env.QUOTE_FROM, env.QUOTE_TO, raw));
  return Response.redirect(new URL("/bulk/sent/", request.url), 303);
}

export async function onRequest() {
  return new Response("Method not allowed", { status: 405, headers: { Allow: "POST" } });
}
