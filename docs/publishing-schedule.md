# Publishing Schedule

## Audience setting: DECIDED, general audience, **not made for kids** ✅
Owner decision (2026-12-08): the channel is a **family-safe comedy for a general audience (teens and adults)**. Every upload is set to **"No, it's not made for kids"**. This keeps comments, notifications, personalised ads, end screens and full Shorts reach.

The label has to stay *true*, so every script is written for a general audience (rules in brand-bible.md §6a), and every video is re-checked at Gate 3:
- If an episode turns out to be primarily aimed at young children, it gets set to "made for kids" (or reworked). Never mislabel: the penalties are legal (COPPA/FTC), not just reach.
- YouTube can override the setting. If it does, review the flagged video against §6a instead of fighting it blindly.
- TikTok and Instagram: post from standard (non-kids) accounts with normal age settings.

## DAILY UPLOAD RULE (owner instruction 2026-12-09) ✅
"Upload content consistently on a daily basis." Every day, at least **one** video goes live on the primary channel.
- **Fixed slot:** **14:30 UTC daily** (9:30 am New York, 2:30 pm London, 8:00 pm India). Evidence and test plan: growth-strategy.md §2. A second daily slot is only added once the buffer is 5+ videos and the data shows it doesn't cannibalise the first.
- **Buffer:** keep at least 3 finished, approved videos uploaded as *private + scheduled* (`publishAt`). A finished video is never published early just to fill the queue; it takes the next free daily slot.
- **Order:** never two "Panko Asks: What If…?" videos back to back; alternate with story episodes.
- **If the buffer runs dry** (image generation is slow: ~15 min/image on CPU), the fallback is a re-cut from existing approved assets (e.g. a 15-25 s "best moment" Short with a new hook and thumbnail), never a re-upload of the same file.
- **Thumbnail:** every upload gets a unique thumbnail from `pipeline/thumbnail.py` (rules in brand-bible.md, "Thumbnails"). No upload goes out without one.
- Each publish is logged in the tracker with time, video id, link and thumbnail used, and the owner is told the title and link.

## Cadence
| Phase | Shorts (YT + TikTok + Reels) | Long-form | Notes |
|---|---|---|---|
| Launch, wk 1–4 | **1/day minimum (owner rule)** | 1 every 2 weeks | Test pillars; build the library of poses and loops |
| Growth, mo 2–6 | 1–2/day | 1/week | Season 1 arc; the Pigeon mini-arc |
| Scale, mo 6+ | 2/day | 1–2/week | Localised audio tracks (Hindi, Spanish, Portuguese) via YouTube multi-language audio |

## Posting times (starting hypothesis for a global audience; Analytics replaces it after 30 days)
| Platform | Slot (ET) | Why |
|---|---|---|
| YouTube Shorts | 12:00 and 19:00 | US lunch and evening; 19:00 ET = 05:30 IST for India's morning scroll |
| TikTok | 13:00 | Different cut/caption from the YT version, never the same file with a watermark |
| Instagram Reels | 18:00 | |
| Long-form | Saturday 10:00 | Weekend family viewing, which also suits TV-screen watching |

## Weekly template (growth phase)
| Day | Short 1 (12:00) | Short 2 (19:00) | Long-form |
|---|---|---|---|
| Mon | Office | Tech | — |
| Tue | Daily-life | Arc episode | — |
| Wed | Tech | Friendship | — |
| Thu | Office | Trend parody | — |
| Fri | Daily-life | Arc episode | — |
| Sat | Travel | — | **Episode** 10:00 |
| Sun | Life lesson | Best-of teaser for the long-form | — |

Every long-form video gets 3 Shorts that tease it, each linked via "Related video".
All uploads go out as **private + scheduled** after Gate 3 approval (see workflow-sop.md).
