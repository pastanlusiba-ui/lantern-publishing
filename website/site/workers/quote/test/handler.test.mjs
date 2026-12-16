// Tamper tests for the group-price form (done by Claude Duet acting as Chief Security Officer).
// Run: node --test website/site/workers/quote/test/handler.test.mjs  (Node 18+, no packages needed)
import test from "node:test";
import assert from "node:assert/strict";
import { handleQuote } from "../src/handler.js";

const ENV = () => {
  const sent = [];
  return { sent, SITE_HOST: "acacialantern.com", QUOTE_TO: "orders@example.com", QUOTE_FROM: "website@acacialantern.com",
    TURNSTILE_SECRET: "test-secret-not-real", SEND_EMAIL: { send: async m => { sent.push(m); } } };
};
const mk = (from, to, raw) => ({ from, to, raw });
const ok = async () => ({ json: async () => ({ success: true, hostname: "acacialantern.com" }) });
const bad = async () => ({ json: async () => ({ success: false }) });
const good = { name: "Ann", organisation: "St Mark School", country: "Uganda", email: "ann@school.example", quantity: "30",
  message: "Hello", "cf-turnstile-response": "tok", books: "big-love-little-one" };
const req = (fields, headers = {}, method = "POST") => new Request("https://acacialantern.com/api/quote", {
  method, headers: { "Content-Type": "application/x-www-form-urlencoded", Origin: "https://acacialantern.com", ...headers },
  body: method === "POST" ? (typeof fields === "string" ? fields : new URLSearchParams(fields).toString()) : undefined });

test("good request sends one email and redirects to our own thank-you page", async () => {
  const env = ENV(); const r = await handleQuote(req(good), env, mk, ok);
  assert.equal(r.status, 303); assert.equal(r.headers.get("Location"), "https://acacialantern.com/bulk/sent/");
  assert.equal(env.sent.length, 1); assert.equal(env.sent[0].to, "orders@example.com");
});
test("GET is refused", async () => { assert.equal((await handleQuote(req(null, {}, "GET"), ENV(), mk, ok)).status, 405); });
test("post from another website is refused", async () => {
  const env = ENV(); const r = await handleQuote(req(good, { Origin: "https://evil.example" }), env, mk, ok);
  assert.equal(r.status, 403); assert.equal(env.sent.length, 0);
});
test("JSON body is refused", async () => {
  assert.equal((await handleQuote(req(JSON.stringify(good), { "Content-Type": "application/json" }), ENV(), mk, ok)).status, 400);
});
test("oversized body is refused even without a length header", async () => {
  const env = ENV(); const r = await handleQuote(req({ ...good, message: "x".repeat(20000) }), env, mk, ok);
  assert.equal(r.status, 413); assert.equal(env.sent.length, 0);
});
test("failed person check sends nothing", async () => {
  const env = ENV(); assert.equal((await handleQuote(req(good), env, mk, bad)).status, 400); assert.equal(env.sent.length, 0);
});
test("person check token from another site is refused", async () => {
  const other = async () => ({ json: async () => ({ success: true, hostname: "evil.example" }) });
  const env = ENV(); assert.equal((await handleQuote(req(good), env, mk, other)).status, 400); assert.equal(env.sent.length, 0);
});
test("person-check outage fails closed", async () => {
  const boom = async () => { throw new Error("down"); };
  const env = ENV(); assert.equal((await handleQuote(req(good), env, mk, boom)).status, 400); assert.equal(env.sent.length, 0);
});
test("honeypot filled: pretends success, sends nothing", async () => {
  const env = ENV(); const r = await handleQuote(req({ ...good, website: "http://spam" }), env, mk, ok);
  assert.equal(r.status, 303); assert.equal(env.sent.length, 0);
});
test("header injection through name and email is impossible", async () => {
  const env = ENV();
  await handleQuote(req({ ...good, name: "Ann\r\nBcc: victim@example.com" }), env, mk, ok);
  const r2 = await handleQuote(req({ ...good, email: "a@b.co\r\nBcc: victim@example.com" }), env, mk, ok);
  assert.equal(r2.status, 400);
  const headers = env.sent[0].raw.split("\r\n\r\n")[0];
  assert.ok(!/bcc/i.test(headers)); assert.equal(env.sent[0].to, "orders@example.com");
  assert.match(env.sent[0].raw, /Name: Ann Bcc: victim@example.com/); // flattened into the body as plain text
});
test("missing required field is refused", async () => {
  const { quantity, ...rest } = good; assert.equal((await handleQuote(req(rest), ENV(), mk, ok)).status, 400);
});
test("script in a field is not echoed back", async () => {
  const r = await handleQuote(req({ ...good, email: "<script>alert(1)</script>" }), ENV(), mk, ok);
  assert.equal(r.status, 400); assert.ok(!(await r.text()).includes("<script>alert"));
});
test("odd book values are dropped", async () => {
  const env = ENV(); await handleQuote(req({ ...good, books: "../../etc/passwd" }), env, mk, ok);
  assert.match(env.sent[0].raw, /Books: not chosen/);
});
test("form switched off when settings are missing", async () => {
  const env = ENV(); delete env.TURNSTILE_SECRET; assert.equal((await handleQuote(req(good), env, mk, ok)).status, 503);
});
test("email service failure gives a friendly page, not an error dump", async () => {
  const env = ENV(); env.SEND_EMAIL.send = async () => { throw new Error("E_RECIPIENT_NOT_ALLOWED"); };
  const r = await handleQuote(req(good), env, mk, ok);
  assert.equal(r.status, 502); assert.ok(!(await r.text()).includes("E_RECIPIENT"));
});
