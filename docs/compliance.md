# Compliance Rules (non-negotiable)

## 1. Monetisation risk #1 for faceless channels: inauthentic / reused content
YouTube Partner Program reviewers reject or demonetise channels that look mass-produced, template-repetitive, or that re-upload other people's material with little change. Our safeguards:
- **Original scripts** with a clear point of view, research and synthesis. No rewording of a single source.
- **Varied structure.** No two consecutive videos use the same hook formula or scene template. The Script Agent checks the last 10 videos.
- **Human editorial layer** on every video: your approval at Gates 2 and 3, plus a noticeable custom edit (pacing, overlays, original graphics).
- **No raw AI slideshows.** Each video needs at least 30% custom motion graphics, diagrams or annotated visuals.
- No compilations of other creators' clips. No reaction content without substantial commentary.
- Shorts are **re-edited cut-downs**, not crops of the long-form.

## 2. AI disclosure
In YouTube Studio, turn on "Altered or synthetic content" whenever **realistic** AI media could be mistaken for real: a realistic person, a real place or event altered, or a voice clone of a real person. Not needed for clearly stylised illustrations or for AI used only for scripts, captions or ideation. **Never clone a real person's voice or likeness.**

## 3. Asset licensing (audit trail)
Every non-original asset gets a row in `templates/asset-ledger.csv` **before** it goes into an edit:
`asset_id, video_id, type, source, url, licence, attribution_required, attribution_text, commercial_ok, content_id_risk, evidence_path, added_by, date`
- `evidence_path` = a screenshot or PDF of the licence page, saved at download time.
- **Reject** if: the licence is unclear, CC-NC/ND, "editorial use only", a "free" track has no licence page, or there are watermarks.
- AI images and voices: record the tool, plan tier (it must be commercial) and the prompt.

## 4. Content ID response
If a claim lands on a properly licensed track: dispute with the ledger evidence. If unlicensed or unclear: replace the audio with the Studio editor's "Replace song" or trim it. Never re-upload to dodge a claim.

## 5. Advertiser-friendly checklist (Gate 3)
- [ ] No profanity in the first 7 seconds or in the title/thumbnail. Minimal profanity overall
- [ ] No graphic violence, shock imagery, or sensational/misleading thumbnails
- [ ] Claims sourced (sources listed in the description for factual niches)
- [ ] Finance/health topics: "educational, not advice" disclaimer, no guarantees
- [ ] Title/thumbnail match the content (no bait-and-switch)
- [ ] Audience set to **"No, it's not made for kids"** (channel decision) AND the content really is general-audience (brand bible §6a). If not, rework it or set it to MFK
- [ ] Paid promotion box ticked if sponsored

## 6. Platform policies
Follow YouTube Community Guidelines, the YPP policies and the AdSense programme policies. Never buy views, subs or engagement. Never use sub-for-sub or misleading metadata/tag stuffing.
