# Lessons: HQ Chief IT Officer

## 2026-12-12 Co-sign of CSO review: ArtCraft apps, Poppler, Ghostscript
- Worked: Checked the CSO conditions against the evidence file line by line from the IT side (install source, pinning, updates, storage, automation). Co-signed with short IT conditions added to the review file, rather than rewriting the CSO's conditions.
- Returned / went wrong: The CSO conditions had storage gaps. Condition 4 said outside files are "saved into the repo", which would put licensed music and footage in git. Masters had no set home (repo or Drive). The headless CLI was not pinned separately. MCP set-up had no owner. "No shared folders" could be read as banning Drive.
- Next time: For any creative app review, always settle (1) where large binaries live (Drive masters folder plus a `masters.md` manifest in the repo), (2) pinning of every separate component (app, CLI, launcher, plug-ins), (3) who runs updates, (4) who registers MCP servers and how they are bound. Follow-up open: add `work/` and large-binary file types to `.gitignore` before the first ArtCraft use. This was out of scope today because only three files could be edited.
