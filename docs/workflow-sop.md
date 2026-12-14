# Production SOP: Approval-Based Workflow

Every video has an ID `V###` and a folder `Drive:/YT-Studio/V###/`. Status lives in `pipeline/state.json` (or the Airtable mirror).

## Owner policy: FULL AUTOMATION (owner instruction 2026-12-09, latest)
Owner, verbatim: *"do it all the work which is needed dont ask me anything do the end to end once the videos is publsihed on the youtube let me know"*.
- Claude runs every stage, including **Gate 3 (final)** and **publishing**, without asking. Each final approval is recorded in `pipeline/studio.py` as `by=claude (owner delegation 2026-12-09)`, with Claude's QC notes, so the audit trail shows who decided.
- Claude still enforces every rule in `compliance.md` and the brand bible before publishing: original content only, licences logged, family-friendly, **not made for kids**, no real brands or people, and AI disclosure where YouTube requires it. Anything that fails QC is fixed or held, never published.
- The owner is told after each video goes live (title + link).
- The only owner actions left: connecting the YouTube account once (OAuth link) and anything that needs a password or payment.

## Owner policy (updated 2026-12-09, earlier the same day)
- **Claude picks the topics and writes the scripts** for Panko and channel 2 (see `docs/channel-2.md`). The owner no longer supplies scripts, but owner ideas are always welcome and go to the top of the list.
- **Gates 1 and 2 are approved in bulk** through a **weekly plan** (`docs/weekly-plans/<year>-W<nn>.md`). The owner replies "approve" or "approve except V00X", and Claude records it with `pipeline/studio.py approve-plan <file> [--exclude V00X]`. Claude never runs this without the owner's reply.
- **Gate 3 is unchanged:** the owner watches and approves every finished video. Nothing is published or scheduled without it.

## Stages and gates
| # | Stage | Owner | Output (into `V###/`) | Auto? |
|---|---|---|---|---|
| 1 | Niche research | Research Agent | `00_niche/` (channel-level, done once and refreshed quarterly) | 90% |
| 2 | Topic selection | Research Agent | `01_topic-report.md` (scores + competitor videos) | 90% |
| 3 | Idea generation | Research + Script | 5 angles × 3 titles | 95% |
| — | **GATE 1: Topic approval** | **YOU** | approve, reject or edit the angle | manual |
| 4 | Script draft | Script Agent | `02_script_v1.md` (2 hook options) | 95% |
| 5–7 | Review → feedback → revise | **YOU** + Script Agent | `02_script_vN.md` | — |
| — | **GATE 2: Script approval** | **YOU** | locks `02_script_final.md` | manual |
| 8 | Voiceover | Editing Agent → ElevenLabs API | `03_vo/` (EN, later HI) | 100% |
| 9 | Visual assets | Creative Agent → Leonardo/stock | `04_visuals/` + ledger rows | 80% |
| 10 | Music + SFX | Editing Agent | `05_audio/` + ledger rows | 80% |
| 11 | Edit | Editing Agent / human editor | `06_edit/` long-form + 2–3 Shorts cut-downs | 60% |
| 12 | Thumbnails | Creative Agent | `07_thumbs/` 3 variants | 80% |
| 13 | SEO package | SEO Agent | `08_seo.md` | 100% |
| 14 | Compliance check | Compliance checklist | `09_compliance-report.md` | 70% |
| — | **GATE 3: Final approval** | **YOU** | watch the full cut, pick a thumbnail, approve the publish slot | manual |
| 15 | Upload + schedule | Publisher (n8n) | uploaded as **private → scheduled** | 100% |
| 16 | Monitor | Analytics Agent | 48 h / 7 d / 28 d snapshots | 100% |
| 17 | Report | Analytics Agent | weekly report | 100% |
| 18 | Optimise | All → **YOU** approve changes | title/thumbnail swaps, next topics | 80% |

Publishing is mechanically blocked unless Gate 3 is recorded (`pipeline/studio.py`). The approval record (who, when, note) is kept as the audit trail.

## Required deliverables per video (checklist)
- [ ] Topic research report  - [ ] Competitor analysis (top 5 ranking videos)
- [ ] Approved script        - [ ] Voiceover files + generation log
- [ ] Visual asset package   - [ ] 3 thumbnail variants
- [ ] Music package          - [ ] Copyright compliance report + ledger rows
- [ ] Edited video (+Shorts) - [ ] SEO metadata package
- [ ] Upload schedule        - [ ] Performance dashboard entry + optimisation notes

## Turnaround target (steady state)
Your time per long-form video is about 25 minutes: Gate 1 (2 min), Gate 2 (10 min), Gate 3 (12 min).
Pipeline lead time is 3–5 days. Keep a buffer of **at least 3 approved videos**.

## Feedback format (to make revisions fast)
Comment inline as `[KEEP]`, `[CUT]`, `[REWRITE: …]`, `[FACT?]`, or give a 1–5 score for hook, pacing and tone.

- Thumbnail staging: PUT the JPG to the presigned URL **with `-H "Content-Type: image/jpeg"`**, or YOUTUBE_UPDATE_THUMBNAIL rejects it as application/x-www-form-urlencoded (2026-12-11). Pass the presigned **download_url** (signed) to YOUTUBE_UPDATE_THUMBNAIL — the bare object URL returns 400 (2026-12-14).

## Cinematic pass (from EP012, 2026-12-11)
Free 2.5D look, applied to every edit before render:
1. `python3 pipeline/layers.py art/<EP>/scenes edit/<EP>/assets/img` → fg-NN.png (character cut-out) + bg-NN.jpg (character painted out).
2. Check a fg-on-magenta / bg sheet. Scenes whose cut-out drops an important prop (fork, trophy…) keep the flat `cam()`; the rest use `cam25(scene, cid, start, dur, n, z0, z1, origin, dx, …)` from `pipeline/cinema.py` (fg pushes in, bg moves a third as much the other way, 3 px defocus).
3. `hosts.append(grade(scene, DUR, leaks=(…)))` before the bubbles; bubbles on track 3. Grade = vignette + 12 fps film grain + warm light leaks on 2–3 key cuts (hook→s2, the twist, the payoff). No more than 3 leaks per episode.
Paid image-to-video (Luma Ray 3.2 via Composio, $0.30 per 5 s 720p clip) is OFF: the owner chose to stay free (2026-12-11). Test clip kept at art/EP013/clips/scene-01-luma.mp4.
- layers.py now makes the character's interior fully opaque (fills enclosed holes, erodes 9 px, alpha 255 inside), so white shirts and open mouths no longer show the background plate through them (fixed on EP009, 2026-12-11).
- Image prompts: never name a food after an animal ("pigs in blankets", "toad in the hole") — FLUX draws the animal. Describe the food literally and add "(food only, no animals)". Party/office scenes need "empty office … nobody else in the room" or the model adds human guests (EP015, 2026-12-12).

- Costume rule (EP016): never put a beanie or full hat on Panko — it hides his curly hair, his main identifier. Festive headwear must be small and "perched on top of his curly dark-brown hair so the curls show all around it, ear plaster visible".
