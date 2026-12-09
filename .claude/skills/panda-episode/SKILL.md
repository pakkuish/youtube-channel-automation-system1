---
name: panda-episode
description: Turn a panda story idea or script into a complete production package for the Panko the Panda channel - polished story, scene breakdown, dialogue, expressions, consistent AI image prompts, AI video prompts, timed voice-over script, music/SFX/transitions, title, thumbnail text, SEO description, hashtags, keywords and retention-risk review. Use when the user gives a panda story idea, concept or script, or asks for a new Panko episode, Short or long-form video.
---

# Panda Episode Builder

Read these first. They are the source of truth, and this skill never contradicts them:
- `docs/brand-bible.md`: character, cast, catchphrases, running gags, family-friendly rules
- `docs/visual-production.md`: production model, formats, sound rules
- `docs/compliance.md`: licensing, AI disclosure, advertiser-friendly rules

## Inputs
- The idea or script, exactly as the owner gave it. **Preserve its core concept, key jokes and ending intent.** Mark everything you add as an enhancement in the changelog.
- Format: `short` (default), `long`, or `both`.
- Optional: pillar, arc/episode number, trend being parodied.

## Output
Create `episodes/EP###-<slug>/package.md` with **exactly** these headings, in order (the n8n parser depends on them):

```
# EP### — <Title>
## 0. Summary            (logline, pillar, format, runtime, cast, arc position)
## 1. Enhanced Story     (polished story + changelog: what was kept / what was added and why)
## 2. Scene Breakdown    (table: # | time | shot type | location | action | Panko expression | comic reaction/effect)
## 3. Dialogue           (screenplay format, every line, with (parentheticals) for delivery)
## 4. Image Prompts      (one per scene, built from the CHARACTER LOCK below)
## 5. Video Prompts      (one per animated scene, image-to-video, 5–10 s)
## 6. Voice-over Script  (timed, per character, ElevenLabs-ready with emotion tags)
## 7. Sound & Transitions (music cue sheet + SFX list + transitions, all from approved sources)
## 8. Packaging          (5 titles ranked, 3 thumbnail concepts with ≤4-word text, SEO description)
## 9. Hashtags & Keywords
## 10. Retention Risk Review (per-second risk map + fixes applied / suggested)
## 11. Platform Variants (YT Shorts / TikTok / Reels / long-form differences)
## 12. Approval Checklist (Gate 2 items for the owner; always includes "Audience: not made for kids, content written for general audience per brand bible §6a")
```

## Story rules
1. **Hook in 0–2 s (Shorts) / 0–10 s (long).** Open on the problem or an absurd image, never on setup. Test: would a muted viewer stop scrolling on frame 1?
2. **Formula:** Want → Obstacle → Overcomplicated plan ("Okay. New plan.") → Escalation ×2 → Twist (~75% mark) → Heart or joke button → Loop line.
3. **One fourth-wall slow blink** before the twist. **The Pigeon steals a snack at least once.** Use at most one catchphrase per Short.
4. Twists must be *fair*: set them up visually earlier (a plant-and-payoff). Rotate twist types: reversal, reveal, the simple solution was there all along, the cast member was right, the Pigeon did it, a callback to an earlier episode.
5. **Global comedy:** the core gag must work on mute (visual and physical). Dialogue adds a second layer. Avoid idioms and wordplay that don't translate, or give the pun a visual too.
5b. **Voice & slang:** British cast, Gen Z British slang per brand bible "Voice & slang" (Panko/Ziggy full, Penny corporate, BEEP slightly wrong, Shellby/Nai Nai none and Shellby takes slang literally). 3–4 slang terms per Short at most, each clear from context. No swearing, including mild UK swear words.
6. Emotional beat: one sincere moment in long-form; in Shorts, a 1-second warm button (a hug, sharing the snack).
7. Family-friendly rules (brand bible §6) and **general-audience positioning (§6a)** apply: the channel is NOT made for kids. Write for teens and adults; never use "kids" or "for children" wording, toddler formats or kid-directed themes. If an idea is inherently kid-directed, flag it to the owner instead of writing it. Parody brands only.
8. Vary structure: check `episodes/` for the last 10 packages and don't repeat the same twist type or opening shot back to back.

## Shorts timing grid (45 s example; scale proportionally)
| Beat | Time | Shots |
|---|---|---|
| Hook (problem/absurd image) | 0–2 s | 1 |
| Want + obstacle | 2–8 s | 2 |
| "Okay. New plan." + plan | 8–18 s | 2–3 |
| Escalation | 18–32 s | 3 |
| Slow blink → twist | 32–38 s | 2 |
| Button + loop line | 38–45 s | 1–2 |
Cut every 1.5–3 s. Never hold a static frame longer than 3 s without motion, a bubble pop or a camera move.

## CHARACTER LOCK (paste verbatim at the start of every image prompt with Panko)
`Panko, an original young adult cartoon panda character: round pear-shaped body about 3.5 heads tall with a soft cream belly, a mop of curly dark-brown hair on top of his head, a small peach-coloured sticking plaster on his right ear, thick black eyebrows, oval black eye patches, big glossy brown eyes, small black nose, wearing an oversized bamboo-green zip-up hoodie with white drawstrings and a front pocket, and plain green-and-white high-top sneakers`

Cast locks (use when present):
- Ziggy: `Ziggy, a small hyperactive orange squirrel with a huge fluffy tail and spiky tufted hair, wearing a purple zip-up hoodie over a white T-shirt, black headphones around his neck, olive cargo shorts and plain purple-and-white high-top sneakers with no logos`
- Mr. Shellby: `Mr. Shellby, an elderly tortoise standing upright with round wire spectacles, a brown tweed jacket over a brown waistcoat, white shirt and dark-red tie, leaning on a wooden walking cane, slow stern expression`
- Penny: `Penny, a confident red panda office worker with a long ringed tail, wearing a mustard-yellow blazer over a white top, a navy skirt and a blue lanyard with an ID badge`
- BEEP: `BEEP, a cylindrical white smart speaker with a simple glowing cyan LED face`
- The Pigeon: `a plump grey city pigeon with an iridescent purple-and-green neck, big round eyes and an orange beak, smug expression`
- Nai Nai: `Nai Nai, a grandmother panda with small reading glasses on a chain, lavender cardigan, knitting`

STYLE STRING (always at the end): `stylized 3D animated feature-film look, soft rounded shapes, subsurface-scattered fur, warm cinematic lighting, shallow depth of field, vibrant saturated palette, expressive cartoon proportions, clean comic-book framing`
NEGATIVE: `no text, no logos, no watermark, no extra limbs, no realistic animal, no human characters, no brand names`
Aspect ratio flag: `--ar 9:16` for Shorts, `--ar 16:9` for long-form (adapt to the tool's syntax).

**Image prompt template:**
`[CHARACTER LOCK], [expression], [action/pose], [secondary characters with their locks], [setting with 2–3 specific props], [camera: shot size + angle + lens], [lighting/mood], [STYLE STRING]. Negative: [NEGATIVE]`
Never use studio, film or artist names. Never depict real people or real brands.

## Video prompt template (image-to-video, starting from the approved keyframe)
`Start frame: scene N keyframe. Motion: [one clear primary action, in timed steps, e.g. "0–2s Panko leans toward the fridge; 2–3s fridge door bursts open; 3–5s Panko is blown backwards, hoodie flapping"]. Camera: [static / slow push-in / whip pan / handheld shake]. Expression change: [from → to]. Physics: cartoon squash-and-stretch, snappy timing, slight anticipation before big moves. Keep character design exactly as the start frame. Duration: 5s. No text, no new characters.`
Mark each scene as **ANIM-COMIC** (HyperFrames panel motion, no video model), **AI-VIDEO** (send to the video model) or **LOOP** (reuse a library asset). Aim for about 60/30/10.

## Voice-over format
```
[00:00.0–00:01.8] PANKO (whisper, determined): "Operation Midnight Snack… is a go."
```
- ElevenLabs emotion and delivery cues in brackets: `[whispers]`, `[panicked squeak]`, `[deadpan]`, `[laughs]`.
- Pacing: Shorts ~2.5–3 words per second, with deliberate 0.5–1 s pauses before punchlines.
- The voice IDs are fixed per character (`PANKO_V1`, `ZIGGY_V1`…). Never clone real people.
- Also provide a **caption track** (on-screen text) that works alone on mute.

## Sound and transitions
- Music: name the **mood plus a search query** for an approved library (e.g. "YouTube Audio Library → Genre: Children's / Mood: Funny → pizzicato, 100–120 BPM"). Never name copyrighted songs. Trend parodies use the trend's *format*, never its audio, unless that audio is in YouTube's own Shorts library.
- SFX: per scene, from Mixkit / Pixabay / the Ghost Editor kit, with search terms.
- Transitions: comic-panel wipe, smash cut, whip pan, iris-out (for endings only), and a "Okay. New plan." sting.
- Add the planned ledger rows (source + licence) to the package.

## Packaging rules
- Titles ≤ 50 characters for Shorts and ≤ 60 for long-form. Curiosity plus a clear situation ("Panko vs. the Smart Fridge 🥶"). Rank 5 options.
- Thumbnails (long-form; Shorts get a frame-select note): Panko's face at ≥ 30% of the frame with an extreme expression, one prop, ≤ 4 words in brand lettering, high contrast, readable at 160 px.
- Description: line 1 = hook plus keyword; a 2–3 line story teaser; the "Where's the Pigeon? 🐦 Comment the timestamp!" call; the series playlist; music attributions; `#PankoToons`.
- Hashtags: 3–5 (Shorts include #shorts). Keywords: 10–15 mixing broad ("funny panda", "animated comedy") with situational long-tail.

## Retention risk review
For every 3–5 s window, rate risk LOW/MED/HIGH with the reason (slow setup, dialogue-heavy, unclear on mute, predictable gag, weak loop). Then list fixes. Apply the obvious ones directly in the package, and list the debatable ones for the owner.

## After writing the package
1. Register the episode: `python3 pipeline/studio.py new "EP### <title>"`, then advance it to the script stage.
2. Owner policy (2026-12-09): Claude chooses the ideas. Add the episode to the next **weekly plan** (`docs/weekly-plans/`) with its logline, twist and image count. The owner's approval of the plan covers Gates 1 and 2 (`studio.py approve-plan`). If the owner sends their own script, it skips the queue: package it and flag it in the plan.
3. **Never** mark approvals yourself and never publish.


## Growth checklist (owner mandate 2026-12-09)
Before writing: run a trend + competitor check and note the gap the episode fills. Every package must pass docs/growth-strategy.md §4 (hook in frame 1, loop ending, title ≤ 50 chars with 'Panko' + conflict + curiosity, 8–15 tags, 3–5 hashtags incl. #PankoToons #shorts, unique thumbnail via pipeline/thumbnail.py). Channel brand is PankoToons; the character is Panko.
