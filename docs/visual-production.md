# Visual Production: Comic + Animation Pipeline

## Production model: "animated comic" first, AI video for hero shots
AI video generation is the most expensive step and the hardest to keep consistent. A mixed approach keeps the look professional within $50–150/month:

| Layer | What | Tool | Share of shots |
|---|---|---|---|
| A. Animated comic panels | Still keyframes with parallax, camera push, speech bubbles popping in, onomatopoeia, smears and shakes | **HyperFrames** (installed) / CapCut | ~60% |
| B. AI image-to-video | 5–10 s clips of the strongest beats: the twist, the physical gag, the reaction | Kling / Hailuo (MiniMax) / Runway / Veo (pick one after a test, see below) | ~30% |
| C. Signature loops | Reusable animated assets: the slow blink, the Pigeon steal, the pocket reveal, the "Okay. New plan." sting | Generated once, reused | ~10% |

This keeps the comic identity (panels, bubbles, lettering), which suits the brand, and reduces video-generation cost by about 70%.

## Character consistency method
1. **Model sheet (one-time, owner approves):** front / ¾ / side / back turnaround plus 12 expressions (happy, deadpan, shocked, panic-squeak, guilty side-eye, food-in-love, sleepy, determined, crying-laughing, smug, sad, slow-blink). Generate many, then curate and touch up so all the design-lock markers match.
2. **Reference-driven generation:** every scene uses the model sheet as the **character reference** using the **OpenAI image API's multi-reference editing** (chosen tool): every scene request sends the approved model-sheet images (turnaround + the relevant expression) plus the CHARACTER LOCK text. Keep 2–4 reference images per call; more costs more input tokens.
3. **Prompt structure (always in this order):** `[CHARACTER LOCK] + [action & expression] + [setting] + [camera] + [STYLE STRING] + [negative list]`
4. **Character lock text:** see `.claude/skills/panda-episode/SKILL.md`. It's the same text every time.
5. **QC before animating:** curly brown hair, plaster on the right ear, oval eye patches, bamboo-green zip hoodie, round pear body; for Ziggy, sneakers with no logos. Reject and regenerate if any is missing.
6. Build a **library** (`Drive:/YT-Studio/_library/`) of approved poses and backgrounds (office, apartment, airport, Nai Nai's house) and reuse them. This is faster and more consistent.

## Video-generation tool test (week 1)
Generate the same 3 shots in each candidate (≈$5–10 of credits each) and score them 1–5 on character consistency, motion quality, comedic timing, cost per 5 s, and the commercial-use terms of the plan. Keep the winner. Re-test every quarter, because these tools change fast.

## Formats
| Format | Ratio | Length | Shots | Structure |
|---|---|---|---|---|
| Short / Reel / TikTok | 9:16 1080×1920 | 25–50 s | 8–14 | Hook 0–2 s → escalation → twist at ~75% → button + loop line |
| Long-form episode | 16:9 1920×1080 | 6–10 min | 60–100 | Cold open → title sting → 3 acts → heart beat → end screen |
| Long-form compilation | 16:9 | 8–15 min | — | Allowed once a month only, with **new** linking story segments (avoids reused-content flags) |

Shorts are designed in 9:16 first and keep the safe zones clear: top 15% and bottom 20% stay free of key action and captions.

## Sound
- **Music:** YouTube Audio Library / Pixabay / Mixkit, playful categories (pizzicato, ukulele, kazoo, marimba, lo-fi). Make one recurring theme the **"Panko theme"**: commission it or license it once with full rights, because it's a brand asset.
- **SFX:** Mixkit / Pixabay / the Ghost Editor kit (installed, Mixkit licence). Signature sounds: boing, squeak, record scratch, slide whistle, bubble pop, crowd "ooh", crickets.
- **Mix:** VO −14 LUFS integrated. Music ducked 18–22 dB under dialogue. SFX are allowed to punch above.
Every track and SFX goes into `templates/asset-ledger.csv`.
