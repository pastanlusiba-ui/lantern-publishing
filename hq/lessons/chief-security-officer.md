# Lessons: HQ Chief Security Officer

## 2026-12-12 Security review: ArtCraft creative apps (6 cleared for trial) plus Poppler and Ghostscript
- Worked: threat-modelled first (young unaudited code, undocumented signing, auto-updating Launcher, hostile files, alpha data loss, agent automation over MCP), then turned each threat into one plain condition. Made notarization plus a recorded pinned version a precondition, so an app with a blank install row is not cleared. Rejected the Launcher and ArtCraft Studio on concrete grounds (auto-update bypasses review; account, paid credits, third-party uploads, unlicensed assets).
- Returned / went wrong: three group skills were written before this conditions file existed, so they reference it without matching it in places (outside files such as ICC profiles, cover templates and licensed media; an AI music tool in a test case). PdfCraft and SoundCraft licences were not confirmed in the evidence (marked TO VERIFY). Chief IT Officer co-sign still pending; install results not yet in.
- Next time: publish the conditions file before any skill references it. Define an "outside file intake" route (official source, checked, saved to repo with source noted) whenever a tool must read files we did not make. Check every repo's licence individually rather than assuming siblings match. Fill the install record and re-check skills when Claude reports the install.

## 2026-12-13 Overnight sprint: finalise responsibilities, review decodable_check.py
- Worked: read the script whole before judging; checked imports, file opens, writes and subprocess use. Cleared it for local use with `python3 -I`. Added "code in title folders" and the G5/G7 file check to my role, because books now come with scripts (Learning) and soon puzzle generators (Play).
- Returned / went wrong: Play puzzle scripts not written yet, so not reviewed. Drive sharing check not done tonight (Mr P's devices closed).
- Next time: keep a one-page script-review checklist (imports, network, writes, subprocess, secrets, run with -I); if I use it three times, draft a skill.

## 2026-12-16 All-books run: lessons merged from the title folders (done by Claude Duet acting as lantern-group-head-of-operations)
Books: Tam = Tam and the Big Red Bus; Rooftop = The Rooftop Detectives; Kinyo = Kinyo and Haraka: The Big Hide; Solar System = Our Solar System, Planet by Planet; Big Lantern = Big Lantern Activity Book; Worry = Worry Came Too; Hippo = Hippo Goes to Bed at Breakfast.
- Copy Tam's script verdict into hq/security/reviews/ and record it in hq/security/tool-reviews.md (same hash and conditions as the CITO entry). (Tam)
- Order is review, freeze hashes, then run: Big Lantern's scripts ran before their review was written (harmless here: offline, local files). This is the third use of the script-review checklist (decodable_check 13 Dec, Tam, Big Lantern). (Big Lantern, Tam) Skill candidate: group-review-title-script.
- Fonts were downloaded from Google Fonts' official repository (OFL) with SHA-256 recorded; consider one group font folder so titles do not each download fonts. (Big Lantern)
- ChatGPT is still not vetted (security.md rule 5); Tam now depends on it for all art. Carried as an open item, not a block. (Tam)
