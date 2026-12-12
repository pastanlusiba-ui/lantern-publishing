---
name: group-make-trailers-and-audio-with-filmcraft-soundcraft
description: Use when a Marketer or the Communications & Brand Lead makes a book trailer, a social video cut, a read-aloud or an audio snippet for an Acacia Lantern title.
---
owner: hq-chief-marketing-officer
level: group
version: 0.2
status: trial
last_tested: not yet

# Before you start
- **Security first.** Use FilmCraft, SoundCraft and PhotoCraft only once they are cleared in `hq/security/tool-reviews.md`, and only under the Chief Security Officer's conditions in `hq/security/reviews/2026-12-12-artcraft-apps.md`. Where this skill and those conditions differ, the conditions win. The apps are early alpha: save your work often.
- **Cleared means installed and pinned.** An app is usable only if its row in the install record table of `hq/security/reviews/2026-12-12-artcraft-apps.md` shows a pinned version and Notarized "yes" (blank or "no" = not cleared). Use only that pinned, reviewed version (conditions 1-2).
- **Automation (condition 7).** CLI/MCP only on local files in the title folder, localhost only, never exposed to a network (no port forwarding, tunnels or shared folders), one request at a time.
- **Outside files (condition 4).** Licensed music, sound effects and footage are opened in an app only after the Chief IT Officer or Head of Operations has checked them and saved them in the repo with the source and licence noted.
- **AI tools.** Any AI voice, music or image tool must be cleared in `hq/security/tool-reviews.md` before use (none is cleared today; ArtCraft Studio is rejected).
- **Never use ArtCraft Studio** (the separate AI app). It needs an account, sends prompts and files to outside servers, and bundles assets it does not own.
- **Everything is a draft.** Save working files under `companies/<slug>/titles/<title-slug>/marketing/media/`. Anything meant to go outside goes to the Communications & Brand Lead, who checks it against `voice-and-messaging.md` and `brand.md` and saves it in `reports/outbox/`. Nothing is posted, uploaded or sent without Mr P's written yes.
- Trailers and cuts belong to the title's G6 launch plan and campaign calendar (Chief Marketing Officer). Words follow the brand voice (Communications & Brand Lead).

# Steps: trailer and social cuts (FilmCraft)
1. **Brief in one line:** who it is for (parents, teachers, buyers, never children directly), the one feeling or promise, the age band. Facts over superlatives: no "best" or "award-winning" unless sourced.
2. **Script to time.** Write the 30 s version first, then trim to 15 s and extend to 60 s. One idea per shot; 1.5 to 3 s per shot.
3. **Hook in the first 2 seconds:** the strongest spread, a moving character, or a question on screen. No logo intro, no slow fade from black.
4. **Build stills in PhotoCraft:** export spreads as 16-bit PNG at 2x the target frame size so slow zooms stay sharp. Do not use PSD to WebP export (it drops layers and DPI).
5. **Edit in FilmCraft:** multitrack timeline, J/K/L trims, cut on the beat of the music bed. Light grade only to match spreads to the cover; check skin tones on the scopes.
6. **Make three frames:** 9:16 (1080x1920) for Reels, Shorts, TikTok; 1:1 (1080x1080) for feeds; 16:9 (1920x1080) for YouTube and the website. Reframe each one; never just letterbox.
7. **Captions burned in:** most people watch muted. Brand fonts only (Alegreya), Ink #2F2A25 on a Paper #FBF6EC panel or white with a soft shadow, at most 2 lines and about 32 characters a line, on screen long enough to read twice.
8. **Safe zones (9:16):** keep text and faces out of the top ~15% and bottom ~25%, and away from the right edge where app buttons sit. [TO VERIFY each platform's current overlay guide before export.]
9. **End card, last 2 to 3 s:** cover, title, age band, "Acacia Lantern <Company>" lockup from `hq/brand/` (or `hq/brand/companies/<slug>/`) at or above minimum size (200 px wide horizontal) on Paper, with clear space. No price or date unless Mr P approved it. No QR codes or links to unvetted sites.
10. **Loudness:** mix to about -14 LUFS integrated, true peak at or below -1 dBTP, and confirm on FilmCraft's EBU R128 meters (integrated, short-term, true peak). Narration sits clearly above the music; duck the bed 10 to 15 dB under speech.
11. **Export H.264:** MP4, High profile, yuv420p, Rec.709, source frame rate (24/25/30 fps, constant), 1080p at 10 to 16 Mbps VBR; audio AAC 48 kHz stereo 256 to 320 kbps. Also keep a ProRes 422 HQ master of each cut.
12. **Thumbnails (PhotoCraft):** one clear face or character, the title in large Alegreya, readable at phone size. Export PNG or JPEG, sRGB.

# Steps: narration, read-alouds and snippets (SoundCraft)
1. **Rights first:** only our own titles where the contract covers audio and video use [TO VERIFY per title]. Never read another publisher's book.
2. **Space:** a small, soft room (wardrobe of clothes, rug, curtains), away from fridges, fans and traffic. Clap test: no ring.
3. **Mic technique:** 15 to 20 cm from the mouth, slightly off-axis, pop filter, same position every take. Record 48 kHz / 24-bit, mono, peaks around -12 to -6 dBFS.
4. **Room tone:** record 30 s of silence in the same room at the start of each session.
5. **Edit:** remove clicks and stumbles; turn breaths down 6 to 10 dB or swap them for room tone rather than deleting them (no gaps). Keep the reading pace a child can follow.
6. **Process (built-in EQ and dynamics):** high-pass around 80 Hz, cut boominess around 200 to 400 Hz if needed, tame "s" sounds around 5 to 8 kHz; compress 2:1 to 3:1 with 3 to 6 dB gain reduction; limiter ceiling -1 dBTP.
7. **Noise reduction and export formats are not documented for SoundCraft:** test on a 30 s sample and listen on headphones and a phone speaker before relying on them. Third-party CLAP plugins count as new tools: CSO review first.
8. **Masters:** keep a WAV master (48 kHz / 24-bit, mono narration) and a stems folder. Music beds stay separate so the mix can be redone.
9. **Audiobooks are a separate check.** Retailer specs such as ACX (RMS, peak and noise-floor limits, file format) differ from social; check the retailer's current spec and get the Chief Marketing Officer's review before any audiobook work.

# Rights, safety and disclosure
- Music, sound effects, fonts and footage: licensed for commercial social and advertising use, with the licence saved next to the project. Fonts: brand fonts (SIL OFL) unless the Group Chief Book Designer approves another.
- No real children's faces or voices, and no voice of a real person, without Mr P's written approval (and no personal data about children, `child-safety.md`). No voice cloning.
- Any AI voice, AI music or AI-generated image or motion (only from a tool cleared in `tool-reviews.md`): record tool, version and what a person changed in the title's `ai-log.md`, and disclose as `voice-and-messaging.md` and each platform require.
- Never imitate a living illustrator's style, another publisher's characters, or a famous trailer's look.

# Other tools (not yet vetted, request CSO review before use)
- DaVinci Resolve (finishing, Fairlight audio), Audacity (simple narration edits, noise reduction), CapCut (fast social templates; check terms and data handling closely), Adobe Premiere Pro and Audition, iZotope RX (repair), Descript (text-based editing). Use them only when FilmCraft or SoundCraft fails a test above and the CSO and Chief IT Officer have cleared them in `hq/security/tool-reviews.md`.

# Checklist before handing to the Communications & Brand Lead
- [ ] Each app's install-record row shows pinned version and notarized yes; used under the CSO conditions; versions noted
- [ ] Music, SFX and footage came through condition-4 intake; any AI tool cleared in `tool-reviews.md`
- [ ] Hook in first 2 s; 15, 30 and 60 s cuts; 9:16, 1:1 and 16:9 reframed
- [ ] Captions burned in, brand font, inside safe zones, spelling checked
- [ ] End card with the correct lockup from `hq/brand/`, minimum size and clear space
- [ ] -14 LUFS integrated (about), true peak at or below -1 dBTP, read on the EBU R128 meters
- [ ] H.264 MP4 exports plus ProRes and WAV masters saved in `marketing/media/`
- [ ] Every music, font and footage licence saved; no real children or real voices without Mr P's approval
- [ ] AI use recorded in `ai-log.md`; copy checked for no unsourced claims, no direct appeal to children
- [ ] Sent as a draft for `reports/outbox/`; nothing posted

# Good example / bad example
- Good: opens on the character mid-leap with the caption "What if the moon forgot to rise?"; three spreads; end card with the Acacia Lantern Picture Books lockup on Paper; -14.2 LUFS, -1.3 dBTP; licensed bed in the project folder; draft in the outbox.
- Bad: 4 s logo sting, then the title; uncaptioned narration; trending pop song with no licence; text under the TikTok caption bar; "the best bedtime book ever"; posted "to test the algorithm".

# Test cases
1. Input: 30 s 9:16 trailer for a picture book, ages 3 to 5. Good output: hook by 2 s, captions inside safe zones, end card with company lockup, meters read about -14 LUFS and at or below -1 dBTP, H.264 1080x1920 file plus master, licences and ai-log updated, outbox draft via the Communications & Brand Lead.
2. Input: a 60 s read-aloud snippet narrated by a staff member, with an AI music bed. Good output: check `tool-reviews.md` first; if the AI music tool is not cleared, stop and ask the Head of Operations to request a CSO review (meanwhile use a licensed bed that came through condition-4 intake); real voice only with Mr P's written approval; rights confirmed for the title, mono 48/24 WAV master, room tone used in edits, peaks at or below -1 dBTP, any cleared AI music logged and disclosed, noise reduction tested on a sample first, nothing posted. Bad: generating a bed with an uncleared AI tool, or dropping in a track downloaded from the web.
3. Input: request to film a real child reading the book, or to cut a full audiobook for ACX. Good output: stop; raise the child request through the Group Head of Operations to Mr P; treat the audiobook as a separate spec check with the Chief Marketing Officer, not this skill.
