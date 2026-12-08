# Automation Infrastructure (n8n)

## Workflows
| ID | Trigger | Steps | Human touch |
|---|---|---|---|
| WF1 Trend Scan | Cron, Mon 06:00 | YouTube Data API (search/trending in niche), Google Trends, Reddit API (top/week in niche subs), RSS of industry pubs → Claude Research Agent scores → Airtable "Ideas" | none |
| WF2 Topic Pack | Airtable idea marked "Shortlist" | Research Agent writes topic report + competitor table → Drive → notifies owner (email/Telegram) | **Gate 1** button |
| WF3 Script | Gate 1 approved | Script Agent → `02_script_v1` in Google Docs → notify | **Gate 2** (comments → auto-revise loop) |
| WF4 Production | Gate 2 approved | ElevenLabs TTS → Drive; Creative Agent prompts → Leonardo API → Drive; music shortlist + ledger rows; SEO Agent → `08_seo.md`; thumbnail briefs → Canva | editor assembles the cut |
| WF5 Final Review | Edit uploaded to `06_edit/` | Auto-captions (Whisper) check, compliance checklist pre-fill → notify | **Gate 3** |
| WF6 Publish | Gate 3 approved **only** | YouTube API upload as private + `publishAt`; Shorts queued; cross-post to IG/TikTok/FB at their slots | none |
| WF7 Analytics | Cron daily + weekly Mon | YouTube Analytics API → Sheet → Analytics Agent → weekly report | read it |
| WF8 Health | Cron hourly | Checks failed executions, API quota, expiring OAuth tokens → exception report | only on error |

Gates are implemented as n8n **Wait → Resume via webhook** nodes. The approval link sends `{video_id, gate, decision, note}` and writes the audit record.

## Exception handling
- Every workflow has an Error Trigger → posts to an "Exceptions" Airtable table + notification.
- Retries: 3 with exponential backoff for API calls. Quota errors pause the workflow until the next day.
- YouTube Data API quota: 10,000 units/day by default. Each upload costs ~1,600, so plan at most 5 uploads/day per project.

## Security
- API keys are stored in n8n credentials only, **never** in git. `.env` is gitignored.
- The YouTube OAuth app is in "Production" status (Testing-mode tokens expire after 7 days).
- Owner-only access to the brand Google account, with 2FA on every account.

## Disaster recovery
| Risk | Prevention | Recovery |
|---|---|---|
| VPS loss | Nightly n8n workflow export to this GitHub repo (`automation/n8n-export/`) + DB snapshot | Re-provision, `docker compose up`, import workflows, re-add credentials (≈1 h) |
| Drive deletion | Drive version history + weekly copy to a second account/OneDrive | Restore folder |
| Channel strike/claim | Ledger evidence per asset | Appeal with the evidence. Pause publishing pending review |
| Account compromise | 2FA, brand account with owner as primary owner | Google account recovery. Revoke OAuth tokens |
| Tool outage (ElevenLabs etc.) | Azure TTS fallback voice pre-configured | Switch the provider node |

## Panda series: end-to-end flow
```
 Idea/script ──▶ [Intake]  episodes/_inbox/*.md  or  n8n Form / Telegram message
                    │
                    ▼
 [Enhance]  panda-episode skill (Claude) ──▶ episodes/EP###/package.md (12 sections)
                    │
                    ▼  GATE 2 (owner approves story + title)
 [Keyframes] image prompts ──▶ image API with model-sheet reference ──▶ QC checklist ──▶ 04_visuals/
 [Voice]     VO script ──▶ ElevenLabs (fixed voice IDs) ──▶ 03_vo/*.mp3 + SRT
 [Motion]    AI-VIDEO scenes ──▶ video API ;  ANIM-COMIC scenes ──▶ HyperFrames ;  LOOPs ──▶ library
 [Sound]     cue sheet ──▶ library search ──▶ asset-ledger.csv rows (blocked if licence unclear)
 [Assemble]  HyperFrames / CapCut ──▶ 9:16 master + platform variants ──▶ thumbnails (Canva)
                    │
                    ▼  GATE 3 (owner watches the cut, picks the thumbnail and slot)
 [Publish]   YouTube API (private + publishAt) ; TikTok / IG via scheduler, per publishing-schedule.md
 [Learn]     WF7 exports stats ──▶ templates/performance-log.csv ──▶ pipeline/analytics.py
             ──▶ weekly report + recommended pillar mix ──▶ Research Agent picks next ideas ──▶ owner
```
Tag every video in the performance log with `pillar`, `cast`, `twist_type` and `hook_type` (they're in each package's Summary). That's what lets the analytics learn *which kinds of stories* win, not just which videos.
