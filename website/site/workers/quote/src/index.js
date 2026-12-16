// Worker entry point (done by Claude Duet acting as Chief IT Officer). See handler.js.
import { EmailMessage } from "cloudflare:email";
import { handleQuote } from "./handler.js";

export default {
  fetch(request, env) {
    return handleQuote(request, env, (from, to, raw) => new EmailMessage(from, to, raw));
  },
};
