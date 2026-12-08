# YT Studio — Panko the Panda: AI-Assisted Animated Comedy Channel

Faceless channel: long-form plus Shorts. English (US/UK/CA/AU) first, with a Hindi version later. Tool budget: $50–150/month.
**Rule zero: nothing is published without the owner's explicit approval.** The pipeline enforces this (see `pipeline/`).

## Architecture

```
 ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
 │ Research Agt │──▶│  Script Agt  │──▶│ GATE 1/2:    │  owner approves topic + script
 └──────────────┘   └──────────────┘   │ Topic/Script │
        ▲                              └──────┬───────┘
        │                                     ▼
 ┌──────┴───────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
 │ Analytics Agt│◀──│  Publisher   │◀──│ GATE 3:      │◀──│ Voice/Creative│
 │ (weekly loop)│   │ (scheduled)  │   │ Final review │   │ /Editing/SEO  │
 └──────────────┘   └──────────────┘   └──────────────┘   └──────────────┘
                 Orchestration: n8n (self-hosted VPS)   State: Airtable or Notion + this repo
                 Files: Google Drive /YT-Studio/<video-id>/   Audit: templates/asset-ledger.csv
```

## Layout
| Path | Purpose |
|---|---|
| `docs/brand-bible.md` | Panko's character, cast, catchphrases, running gags, arcs, family-friendly rules |
| `docs/visual-production.md` | Comic + animation production model, character consistency, formats, sound |
| `docs/publishing-schedule.md` | Audience (made-for-kids) decision, cadence, posting times, weekly grid |
| `.claude/skills/panda-episode/` | Idea/script → full 12-part production package |
| `episodes/` | `_inbox/` for your ideas; one folder per episode (EP000 = sample) |
| `pipeline/analytics.py` | Ranks pillars, cast, twists and hooks; recommends the next content mix |
| `docs/stack.md` | Tool stack and monthly costs within budget |
| `docs/workflow-sop.md` | The 18-step production SOP, approval gates, deliverables per video |
| `docs/compliance.md` | Copyright, reused/inauthentic-content, AI disclosure and advertiser-friendly rules |
| `docs/growth-playbook.md` | Cadence, Shorts→long-form funnel, KPI targets, Hindi expansion |
| `docs/automation.md` | n8n workflows, triggers, exception reporting, disaster recovery |
| `agents/` | System prompts for the 6 specialist agents |
| `templates/` | Script, SEO package, asset/licence ledger, approval checklist, weekly report |
| `pipeline/` | `studio.py`: per-video state machine that blocks publishing without approval |

## Quick start
```bash
python3 pipeline/studio.py new "Video working title"
python3 pipeline/studio.py status
python3 pipeline/studio.py advance <id>            # moves to the next stage; stops at gates
python3 pipeline/studio.py approve <id> --gate script --note "ok"
```

## Status
- [x] Operating system, SOPs, compliance and agent prompts
- [x] Niche: original panda character comedy (Panko)
- [x] Audience: general audience, not made for kids (2026-12-08)
- [x] Name, design lock and cast approved (2026-12-08)
- [ ] **Owner approvals:** voice (see brand-bible.md, publishing-schedule.md)
- [ ] Owner scripts → `episodes/_inbox/`
- [ ] Brand kit (name, logo, colours, voice)
- [ ] Tool accounts and API keys (owner creates them; keys are never stored in the repo)
- [ ] First 4 scripts → pilot video
