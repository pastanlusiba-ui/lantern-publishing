# Lessons: HQ Chief Security Officer

## 2026-12-12 Security review: ArtCraft creative apps (6 cleared for trial) plus Poppler and Ghostscript
- Worked: threat-modelled first (young unaudited code, undocumented signing, auto-updating Launcher, hostile files, alpha data loss, agent automation over MCP), then turned each threat into one plain condition. Made notarization plus a recorded pinned version a precondition, so an app with a blank install row is not cleared. Rejected the Launcher and ArtCraft Studio on concrete grounds (auto-update bypasses review; account, paid credits, third-party uploads, unlicensed assets).
- Returned / went wrong: three group skills were written before this conditions file existed, so they reference it without matching it in places (outside files such as ICC profiles, cover templates and licensed media; an AI music tool in a test case). PdfCraft and SoundCraft licences were not confirmed in the evidence (marked TO VERIFY). Chief IT Officer co-sign still pending; install results not yet in.
- Next time: publish the conditions file before any skill references it. Define an "outside file intake" route (official source, checked, saved to repo with source noted) whenever a tool must read files we did not make. Check every repo's licence individually rather than assuming siblings match. Fill the install record and re-check skills when Claude reports the install.

## 2026-12-13 Overnight sprint: finalise responsibilities, review decodable_check.py
- Worked: read the script whole before judging; checked imports, file opens, writes and subprocess use. Cleared it for local use with `python3 -I`. Added "code in title folders" and the G5/G7 file check to my role, because books now come with scripts (Learning) and soon puzzle generators (Play).
- Returned / went wrong: Play puzzle scripts not written yet, so not reviewed. Drive sharing check not done tonight (Mr P's devices closed).
- Next time: keep a one-page script-review checklist (imports, network, writes, subprocess, secrets, run with -I); if I use it three times, draft a skill.

## 2026-12-16 Bookshop website, Phase 4 (done by Claude Duet acting as Chief Security Officer)

- Check that a platform feature exists before designing around it. Cloudflare Pages Functions cannot use the send-email binding (Pages bindings page, 16 Dec 2026), so the form had to become a Worker. Our Phase 2 plan had assumed otherwise.
- Write tamper tests against the real form code, with the outside services replaced by stand-ins. They found nothing broken, but they did catch that the earlier size check trusted the Content-Length header.
- A local preview server can hide or create problems that the real host does not have (folder listing, serving the _headers file). Make the preview behave like the host, then scan it.
- When a scanning tool cannot be downloaded, say so in the sign-off and schedule it for the first private deploy rather than skipping it silently.
