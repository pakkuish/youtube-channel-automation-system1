# Growth Strategy (Growth Manager mandate, owner instruction 2026-12-09)

Owner brief: run the channel as a full-scale growth strategist; schedule every upload at peak audience time; review the name/branding; unique high-CTR thumbnails with constant testing; SEO on every upload; trend + competitor research before each script; data-driven, sustainable growth.

Review cycle: **every Monday** (weekly plan) + **day 28** (first real Analytics read) + **every 28 days** after.

---

## 0. Niche: "Panko's office food wars" (decided 2026-12-10, owner gave full ownership)
**One sentence:** every episode is Panko defending one specific food at work from coworkers, office chaos and the Pigeon, in under 40 seconds.

**Why this niche (evidence):**
- A brand-new channel has no viewer history, so YouTube matches it to an audience by topic. The clearer and narrower the topic, the faster it finds the seed audience; if early viewers don't respond, impressions stop ([vidIQ](https://vidiq.com/blog/post/youtube-algorithm/), [Buffer](https://buffer.com/library/youtube-algorithm/)). Mixing office comedy with science explainers would split that seed audience.
- Original creator-made animated series are a format YouTube is actively promoting, and 63% of 14–24-year-old animation fans watch YouTube-original animated series weekly ([YouTube Culture & Trends via Tubefilter](https://www.tubefilter.com/2026/04/09/youtube-culture-trends-original-animated-series-digital-circus-hazbin-hotel/), [Google/SmithGeiger survey](https://services.google.com/fh/files/misc/yt_motion_report_accessibility.pdf)).
- Office-culture comedy is a proven Shorts topic, but it is almost all live-action, one-off skits ([Fluxnote](https://fluxnote.io/guides/comedy-youtube-shorts-ideas)). The gap: a recurring animated cast with running gags (the Pigeon steals in every episode; "Okay. New plan.") that people subscribe for.
- Food conflict is universally relatable, works without language (bubbles + visual gags), and gives every title a concrete, searchable noun (lasagna, yoghurt, biscuit, Secret Santa chocolates).

**What changes:**
- The "Panko Asks: What If…?" science series (V005–V007) is **paused**: off-niche. Scripts and voice-overs are kept in case data later supports a second format.
- Their slots (14 and 15 Dec) go to EP005 "Who Stole Panko's Yoghurt?" and EP006 "Panko's Secret Santa Disaster" (seasonal search peak).
- Target length drops to **30–40 s** (tighter punchlines, higher completion rate). EP004 (~55 s) is the last long one.
- Every episode: one named food in the title, a conflict in frame 1, a planted fair-play twist, a looped ending, a Pigeon cameo, and a comment prompt ("Where's the Pigeon?").
- **Name stays PankoToons:** it was just changed, it is short, unique and searchable; renaming again would cost recognition. Tagline in the banner/description: "Panko vs. the office snack thieves".

**Review:** after 7 uploads and again at 28 days, compare views per Short, average % viewed, swipe-away rate and subs per 1,000 views by episode type (food heist, mystery, seasonal). Double down on the best type; drop the worst.

## 1. Channel name: CHANGE "Prakash S" → **PankoToons** (handle @PankoToons)
The connected channel (created 2014, 0 videos) is still named after the owner, so viewers can't tell what it is.

| Candidate | Verdict | Evidence (web search 2026-12-09) |
|---|---|---|
| Panko the Panda | ✗ | Another channel already uses it (youtube.com/channel/UCgXArVNXoIGmjKCjyYk_4zg). |
| Panko / Panko Panda | ✗ | "Panko Ch." VTuber (a red panda, **109K subs**, @komachipanko) dominates "Panko" search; @pankopanda1 runs an AI kids series on TikTok. |
| Snack Panda | ✗ | A mobile game and kids' songs. |
| Panko HQ | ✗ | Used by a pet influencer ("Panko A. Cat"). |
| **PankoToons** | ✓ | **No results anywhere.** 10 characters, one word, says *who* (Panko) and *what* (cartoons), easy to say and spell, works as a handle on YouTube/TikTok/Instagram. |

The character keeps the name **Panko**. The channel brand is **PankoToons**. Video titles still use "Panko" so the character itself becomes searchable.
Implementation: the title goes through the API (brandingSettings.channel.title); if YouTube ignores it, the owner changes it in Studio → Customization → Basic info (name + handle, under 1 min). YouTube allows 2 name changes per 14 days, so the name is reviewed no more than every 90 days, only when data show a reason.

**Branding log 2026-12-10 08:12 UTC:** description, keywords, country GB and language en applied via the YouTube API and verified. The API did not change the channel name (still "Prakash S"; YouTube only allows name and handle changes in Studio/app for this channel). Owner action: YouTube Studio → Customisation → Basic info → Name "PankoToons", Handle "@PankoToons".
**Update 09:30 UTC:** channel title now reads "PankoToons" (the API change propagated). Handle is still @prakashs4707 (owner to change in Studio). Custom thumbnails blocked until the channel is phone-verified at youtube.com/verify.
**Update 2026-12-10:** owner verified the channel and changed the handle to @PankoToons; custom thumbnails set on V001-V003. (API still reported @prakashs4707 right after the change; handle updates can take a while to show.)

## 2. Posting schedule: one daily slot at **14:30 UTC**
Who we're for: English-speaking general audience, with a British voice cast. The biggest YouTube audiences: India (573M ad reach, Statista Oct 2026), then the US, then the UK.

| Source (2026) | Finding |
|---|---|
| Virlo, 10,827 Shorts (Oct 2026) | Best window **8–11 am ET (12:00–15:00 UTC)**; but the spread between windows is only ~7%. Time of day is a tie-breaker, not a strategy. |
| FeedHive, 8,000 Shorts (Nov 2026) | **8 am–noon local** wins (+18% views at day 7); 2–4 pm second. Evenings only average. |
| Buffer, 1.8M videos | Friday 4–7 pm local strongest; Thursday/Saturday next. |
| Bytecap (Oct 2026) | Use Studio "When your viewers are on YouTube" once there are 28 days of data. |

**14:30 UTC hits all three markets at a good hour at once:** 9:30 am New York (inside the best ET window), 2:30 pm London, 8:00 pm India (evening phone peak). The previous slot (00:00 UTC) was 5:30 am in India and midnight in the UK, so it is dropped.
- Long-form: Saturday 14:30 UTC (weekend + Buffer's late-week strength).
- **Test plan:** from upload 11, alternate 14:30 vs 23:00 UTC (6 pm ET, Buffer's evening peak) on matched days; compare views at 48 h and 7 days. After day 28, YouTube Studio's own audience-activity report replaces all averages.
- Uploads go in as private + scheduled (`publishAt`) so the slot is hit exactly, even when the workspace is offline.

## 3. Competitors and content gaps
| Channel | What works for them | Gap we take |
|---|---|---|
| Under Studio (FB/TikTok office-comedy animation) | "Finding a job: 1976 vs 2026", "Job market 2006 vs 2026": then-vs-now framing gets huge shares | They run human characters with no recurring cast. **A Panko "then vs now" series** with recurring characters builds subscriptions, not just one-off views. |
| TheOdd1sOut, GoonCartoons, FASH | Relatable school/work stories, strong recurring characters | They post long, infrequent, hand-animated videos. We post **daily** 30–60 s episodes with the same characters. |
| AI kids series (@pankopanda1, "panda chef") | Volume | Kid-targeted, same-y, templated. We stay general audience, scripted jokes, original scripts each time (also protects monetization under the July 2026 inauthentic-content policy). |
| Meme animatics (anijam, Dec 2026: fastest-moving Shorts category) | Reusable audio + motion template spreads fast | Panko reacts to an original sound we make, never a copyrighted song. |

New backlog topics from this research (added to the weekly plan pool):
1. **"Office lunch: 2006 vs 2026"** (Panko then-vs-now).
2. **"Secret Santa at work, as told by Panko"** (seasonal, Dec 14–24 search peak).
3. **"New Year's resolution: day 1 vs day 3"** (seasonal, late Dec / early Jan).
4. **"Where's the pigeon?"** compilation Short every 10 episodes (comment driver).

## 4. Every video: the growth checklist (enforced before upload)
- **Research first:** trend + competitor check before writing the script (≤ $0.01 per search batch).
- **Hook:** the payoff or the conflict is in frame 1; title card ≤ 1.5 s; first spoken line under 2 s.
- **Length test:** Shorts at 30–45 s vs 55–60 s; keep whichever wins on "viewed vs swiped" and average % viewed.
- **Loop:** the last line sets up a rewatch (ends near where it started).
- **Retention review:** in every package's retention-risk table; cut any beat longer than 3 s without new information or a joke.
- **Thumbnail:** `pipeline/thumbnail.py`; unique (hash check); face + one emotion + ≤ 5 words. Long-form uses YouTube Studio "Test & Compare" with 3 variants.
- **Title:** ≤ 50 characters, character name + conflict + curiosity ("Panko Guards His Lasagna Like Treasure"). No clickbait that the video doesn't deliver.
- **Description:** first 2 lines restate the hook with the main keyword; then a 1-line series blurb, the playlist link, 3–5 hashtags (#shorts, #animation, #comedy + 1–2 topic tags).
- **Tags:** 8–15, mixing character (panko, pankotoons), format (animated short, cartoon comedy), topic (lasagna, office lunch) and long tail.
- **Copyright:** music, SFX, fonts and images logged in templates/asset-ledger.csv with licence evidence.
- **Brand:** brand-bible locks (character design, colours, type); each upload differs in topic, layout and thumbnail.

## 5. KPI loop (data, not guesses)
At 48 h, 7 days and 28 days, per video: impressions, CTR, viewed vs swiped (Shorts), average % viewed, subs gained, likes/comments per 1,000 views. Pulled with the YouTube Analytics API. Triggers and actions are in growth-playbook.md (e.g. CTR < 5% at 48 h → new thumbnail; viewed < 70% → rewrite the hook formula).
Every Monday the weekly plan says what changed and why.

## 6. Known constraint
The YouTube API connection runs on a shared daily quota (it was exhausted on 2026-12-09, resets 08:00 UTC). Uploads cost far more quota than reads, so reads are kept to a minimum. If quota keeps blocking uploads, the fix is the owner's own Google Cloud project for the YouTube connection (one-time setup).

## Video generation test (2026-12-10)
- Wan2.2 TI2V-5B Q4 (Apache-2.0) via stable-diffusion.cpp on this 4-core cloud CPU: 13 frames (0.5 s) at 288x512, 8 steps = 597 s, peak RAM 14 GB (cannot run beside image generation).
- Quality at that budget: Panko melts after ~0.3 s (face and ear plaster morph). Acceptable quality needs ~25 steps at 352x640+, i.e. hours per 2-s clip here. Not viable for daily uploads on this machine.
- Viable routes: (1) owner's NVIDIA GPU via a local Claude Code session (free; minutes per clip), (2) paid image-to-video API (needs owner OK on spend). Gemini Omni via Composio is text-only (no reference image), so characters would drift off-model.

### KPI log — 2026-12-12 14:35 UTC
| Video | Live for | Views | Likes | Comments | Subs | Avg view % |
|---|---|---|---|---|---|---|
| EP001 Lasagna (FPn3kIwlOps) | 48 h | 5 | 2 | 1 ("Funny", viewer) | 0 | not yet reported |
| EP002 Fridge (T-7yoQNlTNU) | 24 h | 1 | 0 | 0 | 0 | not yet reported |
Channel: @pankotoons confirmed, 0 subscribers. Read: the test audience YouTube gives a brand-new channel hasn't opened up yet (normal for the first 5–10 uploads); there is no retention data yet to judge the content.
**Change for next episodes:** front-load the visual gag even harder — the first frame now carries the payoff object (food + Panko's reaction) and the first spoken line lands by 0.3 s (already true for EP013+). Next check: 7-upload comparison on 16 Dec with analytics (avg view %, viewed vs swiped).

## Owner decision (2026-12-15): organic growth only
The owner does not want the channel shared from personal accounts or groups. Growth must come from YouTube's own recommendations (Shorts feed, search, suggested). Do not suggest manual sharing again. Levers to use instead: hook strength in the first 1–2 s, completion/loop rate, title and thumbnail CTR, search-friendly titles and tags, posting consistency, and topic choice driven by Analytics.

## Week-1 analytics (pulled 2026-12-16 15:05 UTC) — DONE; next pull Wed 2026-12-23
Channel: 15 views total, 0 subscribers, 7 Shorts live (10–16 Dec, 14:30 UTC).
| Live | Video | Views (public) | Analytics views | Avg viewed | Engaged | Likes |
|---|---|---|---|---|---|---|
| 10 Dec | Lasagna | 7 | 5 | 85.9% | 3 | 2 (+1 comment) |
| 11 Dec | Fridge diet | 3 | 1 | 15.1% | 1 | 0 |
| 12 Dec | Printer | 6 | 4 | (not yet reported) | 0 | 0 |
| 13 Dec | Biscuit | 0 | 0 | – | – | 1 |
| 14 Dec | Yoghurt | 0 | 0 | – | – | 0 |
| 15 Dec | Secret Santa | 0 | 0 | – | – | 0 |
| 16 Dec | Noodles | 0 | 0 | – | – | 0 |
Findings:
- Far too little data to compare episode types (largest sample: 5 views). No content changes are justified by these numbers yet.
- The one usable signal is good: viewers of the lasagna episode watched 86% of it on average.
- The real problem is reach: the four newest Shorts have had zero views, so YouTube is not yet showing them in the Shorts feed. That is a distribution problem, not (yet) a content one.
Decision rule for the 23 Dec pull:
- If the 13–19 Dec Shorts still average under 10 views each, test two changes one at a time (each for one week): (1) upload as public at the slot time instead of private-then-scheduled (unproven hypothesis — test, don't assume); (2) move the slot to 23:00 UTC as planned in the time-slot test.
- Keep the content formula unchanged until a video has 100+ views to judge it on.

## Reach diagnosis (2026-12-29)
Traffic sources 10–28 Dec (≈18 live Shorts): YouTube search 7, Shorts feed 6, external links 4, channel page 2, sound page 1. Countries: not reported (too few views).
Retention of the few viewers is fine (lasagna 86% avg viewed, printer 52%), so the problem is that the Shorts feed is not testing the videos at all — a new Shorts channel normally gets a few dozen to a few hundred test views per upload.
Likely causes, most to least likely:
1. The feed reads our Shorts as low-effort / repetitive: still images with camera moves, the same TTS voices and the same layout every day. YouTube's 2025 "inauthentic content" rule (mass-produced, repetitive) also threatens monetisation, so this matters twice.
2. Brand-new Shorts identity on an old personal channel with no history in this niche.
3. Weak first-second hook in the feed (the feed decides on swipe-away in the first 1–2 s).
Experiments, in order (one change at a time, 7 uploads each, judged on Shorts-feed views and "viewed vs swiped away"):
A. More real motion in the first 2 s of every episode (character entrance, big action, not a slow push-in) and a different opening shot type each day.
B. Vary the voice cast delivery and the music style more between days.
C. Test the 23:00 UTC slot against 14:30 UTC.
If after A–C the feed is still near zero, propose a format change to the owner (e.g. fully animated clips from the GPU computer) before making more of the same.
