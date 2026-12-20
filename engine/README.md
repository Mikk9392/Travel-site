# Content Opportunity Engine (since 20 Dec 2026)
Answers one question every day: **what video should we make next?** It looks for real demand, weak existing content, momentum and something we can show better visually. Niche: AI news that changes something 18-23 year olds use.

## Modules → files
| Module | Where |
|---|---|
| Data collection | `collect.py` (YouTube search, YouTube autocomplete, Google Trends RSS, own channel view counts) + WebSearch/WebFetch for news |
| Trend detection | autocomplete + Trends RSS + news recency (`age_days` per source) |
| Competitor analysis + content gap | `comp.py "<query>"` → videos in last 14 days, their views, top videos by views/day |
| Audience psychology | `psychology` per candidate: stop / watch / comment / save / share, each separately |
| Opportunity scoring | `score.py` – weights in `config.json`; `calculate_opportunity_score()` is the exact weighted formula |
| Evidence validation | `confidence()` in score.py (source count, reliability, recency, platform data, 2+ sources for facts); missing dimension → PROVISIONAL, never 0 |
| Ranking + eligibility | `score.py` → `ranked.json` + `report.md` (eligible = score ≥55, confidence ≥55, max risk ≤70, not used before) |
| Creative brief | `data/cycles/<date>/brief.md` (top 3 concepts + full brief for #1) |
| Performance tracking | `data/performance.jsonl`; `learn.py snapshot` (free YouTube views), `learn.py add/update` |
| Algorithm optimisation | `learn.py fit` (needs ≥10 videos with real 24h data; max ±20 % per weight per update; history in `data/weights_history.json`) |

## Daily use (in the video slots)
1. Slot 1 (08:20) runs a full cycle into `data/cycles/<date>/` (≥50 discovered where evidence allows → 20 deep → rank 10 → 3 concepts → 1 brief). Slot 2 (13:25) reuses today's ranking, refreshes the last 24 h, and takes the best eligible topic that does not overlap slot 1.
2. Portfolio: aim ~70 % validated / 20 % emerging / 10 % experimental over each 10 videos (look at `bucket` in performance.jsonl).
3. At publish, append the video to performance.jsonl with its cycle, scores, opportunity, hook, format, duration and publish time.
4. Every run: `python3 learn.py snapshot` (free). When vidIQ credits exist (renew 1 Jan, 150/month): `vidiq_instagram_my_post_analytics` once a week (5 credits) for Instagram views, watch time, shares and saves → `learn.py update`. Mikkel can also paste numbers.
5. `learn.py fit` once a week; apply only with `--apply` once n ≥ 10. Never fit on one video.

## Honesty rules
No invented search volumes, metrics or trend data. Every data point keeps its source, date and reliability. Unavailable = null + said so. Sources that don't work right now: TikTok/Instagram search (vidIQ credits), Reddit (blocked), Google Trends Explore (no API).
