# Tool review: token-saving plugins (2026-12-13)

Reviewer: Chief Security Officer. Co-sign needed: Group Chief IT Officer (policy rule 5).
Scope: six plugins proposed to cut Claude credit use. Facts supplied by the requester; no independent testing done (low-cost review).
Tests applied: Mr P's rule (official or reputable source only); does it send prompts or content to a third party (unpublished manuscripts); what it can change; cost traps.

| # | Tool | Source (official?) | Licence / commercial use | Data it can reach | Data it sends out | Cost traps | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Microsoft TokenEconomizer | Official: github.com/microsoft/TokenEconomizer | Not checked yet; confirm in clone before install | Session transcripts and tool calls via Python hooks; writes `.claude/settings.local.json` and `.git/info/exclude`; stores data in `~/.tokeneconomizer` | Nothing by default; two optional LLM helpers do send content | Optional LLM helpers use paid API calls | Approve with conditions (pilot) |
| 2 | receipts | Official: Anthropic, Anthropic Directory | Anthropic terms | Local transcripts, read-only | None | None | Approve with conditions |
| 3 | Token Shield | Community, unknown publisher | Unknown | Local (reach contained); opt-in scripts | None stated | None stated | Reject |
| 4 | AgentOne Token Compression (Iterate.ai) | Community listing; vendor company | Unknown | Every prompt and tool output (hooks) plus MCP server | Prompts and tool outputs to a remote server | Likely vendor service | Reject |
| 5 | token-usage | Community, unknown publisher | Unknown | Usage data via MCP server and Stop hooks | Remote reach | Unknown | Reject |
| 6 | headroom | Already enabled on Mr P's account; not previously reviewed here | Not recorded | Files Claude is asked to read (local) | None known | None known | Approve with conditions (retroactive) |

## Reasons and conditions

1. **TokenEconomizer: Approve with conditions (pilot).** Reputable official source and local-only by default, but it runs code on every session and changes which tools agents may use, and it is built for coding, not writing; the 18-31% saving is the authors' own claim.
   - Chief IT Officer reads the hooks and confirms the licence in the clone, then pins the install to that commit. No auto-update.
   - Both optional LLM helpers stay off. Turning one on is a new review.
   - Pilot in one HQ coding/IT session for two weeks; measure the saving with receipts before any wider use.
   - Chief IT Officer checks the tool-deny rules it writes weekly; any rule that blocks a tool a role or gate needs is removed (`/tokeneconomizer:toolprune restore`).
   - Never let `settings.local.json` or `~/.tokeneconomizer` be committed or synced to Drive.
2. **receipts: Approve with conditions.** Anthropic-published, read-only, nothing leaves the machine; it measures, so it is the baseline for judging every other saver.
   - Install only from the Anthropic Directory.
   - Reports stay local or in `hq/`; never paste transcript extracts (may hold manuscript text) into Drive or other AI tools.
3. **Token Shield: Reject.** Unknown community publisher fails Mr P's source rule, and it duplicates receipts plus headroom. Its playbook ideas can be written as our own skill instead.
4. **AgentOne Token Compression: Reject.** Sends every prompt and tool output to a third-party server: direct exposure of unpublished manuscripts. Hooks on every prompt are also an injection and tampering path.
5. **token-usage: Reject.** Unknown community publisher, remote reach, and receipts already does usage reporting locally.
6. **headroom: Approve with conditions (retroactive).** Low risk (local outlining of large files) and genuinely useful for long manuscripts, but it was enabled without a review.
   - Chief IT Officer records its publisher and source in this file within 7 days; if it is not official or reputable, disable it.
   - Confirm it makes no network calls; if it does, disable and re-review.

## Not covered
No plugin here was installed or run during this review. Cost terms of the Iterate.ai service were not checked because the tool is rejected on data grounds.

## Install record (2026-12-13, Mr P approved in writing)
- claude CLI 2.1.346 (Anthropic installer, ~/.local/bin on PATH via ~/.zshrc); Python 3.12.10 (python.org, PSF-signed, notarized).
- TokenEconomizer v0.1.0, commit ec8ff5ec7ed5924520ee71b705a920ee64fe2918, MIT licence. Hooks (SessionStart, UserPromptSubmit, PostToolUse, Stop) run one local Python script; no HTTP, socket, URL or subprocess code found in the hook library. Paid LLM helpers left off. TE_PYTHON=/usr/local/bin/python3.12 set in ~/.claude/settings.json.
- receipts c976f697a0dd-246fe3f4 from the Anthropic plugin directory.
- Open: the Chief IT Officer still needs to co-sign, and the 2-week pilot needs measuring with receipts.
