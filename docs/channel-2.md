# "What if?" series (picked by Claude, 2026-12-09)

> **UPDATE 2026-12-09 (owner): no second channel.** Everything is published on the **primary channel** (Panko the Panda). To keep one channel coherent for viewers and the algorithm, the "What if?" videos become a **Panko-branded series: "Panko Asks: What If…?"** Panko narrates in his own voice (with Ziggy for the occasional interruption), over code-drawn diagrams and maps, with Panko reaction poses dropped in. It's the same comedy-hypotheticals format, and the same audience as the Panko Shorts. The tracker label `ch2` now just means "What-if series".

> **REVISED 2026-12-09 (owner):** the owner wants channel 2 to be **entertainment**. New niche: **comedy "What if?" hypotheticals**, below. The map-explainer plan further down is kept for reference only (superseded).

## Current pick: comedy "What if?" hypotheticals (working name *Totally Hypothetical*)
Absurd questions played for laughs, such as "What if the Moon was replaced by a giant pizza?" and "What if the UK switched to driving on the right overnight?" A deadpan British narrator walks through the chaos step by step, with real-world logic, cartoon diagrams, maps and kinetic-type gags. It's comedy first, with light facts as the setup.

| Factor | How it scores |
|---|---|
| Category | **Entertainment** (owner's requirement). Comedy, not advice: none of the sensitive topics (health, law, finance, politics) the July 2026 rule singles out |
| Monetization safety | Each episode is a new, original written comedy script, not a fill-in-the-blanks template. Running bits and a recurring narrator personality make it identifiable. Never reupload or compile other people's content |
| Automation | ~95%. Diagrams, maps, labels and simple shape characters are drawn in code (HyperFrames); ElevenLabs narrator; no hand-made images |
| Ad value | Entertainment pays less per view than education, so long-form (6–9 min) carries revenue and Shorts bring discovery |
| Copyright | Original writing and code-drawn visuals; Natural Earth maps (public domain); Mixkit/Pixabay music and sound effects logged in the ledger |

**Note on "Entertainment":** the category you pick in YouTube Studio doesn't protect monetization by itself. YouTube judges the **channel's content**. Original scripts, varied episodes and no reused material are what keep monetization safe, and this plan is built around those.

---
## Superseded: map and data explainers

> The owner delegated the niche choice to Claude on 2026-12-09. Policy: the owner approves a **weekly plan** of topics, and then approves **every finished video** before it is published.

## The pick: animated map and data explainers ("Why is the world like this?")
Each video answers one specific, curious question about places, borders, infrastructure, time and how the world is organised. Examples: "Why do most Canadians live near the US border?" and "Why does the UK drive on the left?" Everything is told with animated maps, charts and kinetic type, and narrated in a British voice.

**Working name:** *Atlas Why* (placeholder). Check the handles, domain and trademark before locking it, as with Panko.

## Why this niche
| Factor | How it scores |
|---|---|
| **Monetization safety** | **Not a sensitive topic.** In July 2026 YouTube clarified its *inauthentic content* policy: monetization is judged channel-wide, and it calls out templated or mass-produced content and AI voices presenting **health, law, finance or politics** ([viibeo](https://www.viibeo.com/blog/faceless-youtube-inauthentic-content-policy-2026), [ViralFaceless](https://viralfaceless.io/blog/faceless-creators-collateral-damage-2026), [New Money Matrix](https://newmoneymatrix.org/youtube-inauthentic-content-policy-explained/)). Geography explainers avoid that list. Finance, the highest-CPM faceless niche ([OutlierKit](https://outlierkit.com/resources/faceless-youtube-channels/)), was **rejected** for this reason. |
| **Ad value** | Educational long-form pays mid-to-high; it's not top-tier finance, but it's well above entertainment. Shorts pay little in every niche (about $0.03–0.20 per 1,000 views, per [ShortSync](https://www.shortsync.app/resources/how-much-do-youtube-shorts-pay-2026)), so **long-form is the earner and Shorts are discovery.** |
| **Automation** | **About 95%, with no manual image step.** Maps, charts and type are drawn in code (HyperFrames: map overlays, charts and kinetic type are already installed). Voice comes from ElevenLabs. Panko, by contrast, needs about 15 hand-made ChatGPT images per episode. |
| **Originality (policy)** | Each video is a researched answer to a different question, with its own map animations. It's not a template with swapped words. Every script cites its sources. |
| **Copyright** | Maps come from **Natural Earth** (public domain); data comes from public sources (World Bank CC-BY 4.0, national statistics offices, Wikipedia facts re-checked against primary sources). No stock footage is needed, so the Content ID risk is close to zero. |
| **Audience** | Global English, strong in the US and UK, evergreen (old videos keep earning), and suits "not made for kids". |
| **Competition** | Proven demand, with established channels in the space. We compete on **precise, animated, 6–9 minute answers** and a consistent visual identity. |

**Rejected:** personal finance and investing (sensitive under the July 2026 rule); Reddit stories (reused text, low originality); AI-animated history and religion (needs many generated images, and accuracy risk); true crime (sensitive, advertiser-limited); prepping and paranormal (high RPM, but weak fit for an evidence-based brand).

## Format
- **Long-form (the earner):** 6–9 min, 16:9, one question per video. Structure: hook map, 3 causes, a twist fact, then a summary map. One per week to start.
- **Shorts (discovery):** 30–50 s, 9:16. Either one surprising fact with one map, or a cut-down of the long-form. Two per week.
- **Voice:** a new original ElevenLabs Voice Design narrator: British, warm and curious, not one of the Panko voices. The owner approves the voice sample.
- **Look:** a clean paper-map palette, one accent colour and the same type system every episode.

## Pipeline (what's automated)
| Step | Who | Tool |
|---|---|---|
| Topic list for the weekly plan | Claude (research) | web search, search demand |
| **Weekly plan approval** | **Owner** | `pipeline/studio.py approve-plan` |
| Research and fact sheet with sources | Claude | web search, primary sources |
| Script and narration | Claude → ElevenLabs | narrator voice |
| Maps, charts, captions, music, sound effects | Claude | HyperFrames, Natural Earth, Mixkit/Pixabay |
| Render, loudness, licence record | Claude | HyperFrames, ffmpeg |
| **Final video approval** | **Owner** | gate `final` |
| Upload and schedule | after the YouTube API is connected, only once the final gate is approved | n8n / YouTube Data API |

## Still needed from the owner to launch
1. Create the channel (brand Google account → new Brand Account channel). Claude never handles passwords.
2. Approve the narrator voice (Claude will design 3 samples).
3. Optional: pick from 3 name options once Claude checks availability.
