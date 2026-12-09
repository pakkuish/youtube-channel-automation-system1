# Tool Stack ($50–150/month)

Prices are approximate as of late 2026. Check them before you subscribe. Start with **Core** and add **Scale** only once the channel shows traction.

## Core (~$70–95/mo)
| Function | Tool | Plan | ~Cost | Why |
|---|---|---|---|---|
| Scripts / research / SEO | Claude (already have) | — | $0 extra | Agents in `agents/` |
| Voiceover (EN + HI) | **ElevenLabs** | Creator | $22 | Best realism. Commercial licence on paid plans. Multilingual v2 voices cover Hindi |
| Voice fallback | Azure Speech (Neural) | Free 0.5M chars/mo | $0 | Backup, and for bulk Shorts |
| Images | **FLUX.2 [klein] 4B, open source (Apache 2.0), run free on the session's CPU via stable-diffusion.cpp** ✅ owner 2026-12-09: free, no paid API. Uses the cast-sheet references for consistency. Previous choice (kept as a fallback): OpenAI image API (GPT Image), chosen 2026-12-08 | Pay-as-you-go API (+ optional ChatGPT Plus for manual tweaks) | ~$5–20 | Official API, so it can be automated; several reference images per call give character consistency. Midjourney was rejected: no official API, and automated access is against its terms |
| Images (alt) | Adobe Firefly (via Express/CC) | — | $0–10 | Trained on licensed data, so the safest commercially |
| Stock B-roll | Pexels / Pixabay / Mixkit | Free | $0 | Commercial-use licences. Log every clip |
| Editing | **CapCut Pro** *or* DaVinci Resolve (free) | — | $0–10 | Resolve for long-form, CapCut for Shorts and auto-captions |
| Thumbnails | **Canva Pro** | Pro | $15 | Brand kit, templates, Magic Resize |
| Automation | **n8n self-hosted** on a VPS (Hetzner/DigitalOcean) | 2 vCPU / 4 GB | $6–12 | Unlimited workflows, no per-task fees |
| Ops database | Airtable Free *or* Notion Free | — | $0 | Content pipeline board |
| Storage | Google Drive (2 TB Google One) | — | $10 | Asset packages per video |
| Keyword / SEO | vidIQ Boost *or* TubeBuddy | — | $0–17 | Keyword scores, competitor tracking |
| Music | YouTube Audio Library, Pixabay, Mixkit | Free | $0 | Lowest Content ID risk (see compliance.md) |

## Scale additions (when monetised, up to ~$150)
- Uppbeat Premium (~$7) or Epidemic Sound ($10–17). Epidemic gives a channel whitelist, so you avoid claims.
- Runway ($15) or another image-to-video tool for short motion shots (chosen after the week-1 test in visual-production.md).
- Descript ($24) for fast transcript-based editing of long-form.
- Upload-Post or Repurpose.io for cross-posting Reels, TikTok and Facebook.

## Approved music sources (risk tier)
| Tier | Source | Notes |
|---|---|---|
| A (safest) | YouTube Audio Library | Check the "attribution required" flag |
| A | Pixabay Music, Mixkit | Free commercial use. A few Pixabay tracks are Content ID registered, so check the track page |
| B | Uppbeat (free tier) | Free tier **requires the credit code in the description** |
| B | Incompetech, Bensound, FMA, Chosic | Licence varies **per track** (CC-BY vs CC-BY-NC). CC-NC is **rejected** |
| B | TuneTank, Audiio | Verify each track's licence page and archive a screenshot |

Rule: if a track's licence can't be documented in `templates/asset-ledger.csv`, don't use it.

## Accounts the owner must create (Claude never handles passwords)
1. Brand Google account → YouTube channel (Brand Account) + Drive
2. ElevenLabs ✅, OpenAI API (platform.openai.com, billing enabled), Canva, vidIQ
3. VPS + n8n. Then the YouTube Data API OAuth client (Google Cloud Console)
4. Instagram Business, TikTok, Facebook Page (all under the brand email)
