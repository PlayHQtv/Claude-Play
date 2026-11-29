# Reach log (anonymized)

## 2026-11-24 – view drop analysis
- Early Nov build posts: 4k–12k views, 84–97 % from TikTok search (long keyword captions).
- Since short captions (11.11.): build posts 235–1,100 views, search share down to 20–79 %.
- Other factors: Season 1 launch hype over, GTA 6 launch (19.11.), niche weapons (Axion, Cronen Squall).
- Change: SEO CAPTIONS v2 (long keyword captions) from 25.11. Test window 25.11.–01.12.; compare search share + views at day 3 against 17.–24.11.
- Next test after that: topic choice (high-search meta weapons vs niche).

## 2026-11-25 – early warning run
- ALARM (search share): last 3 posts Rezi 12 34 %, best LMG 40 %, Cronen Squall 36 % search share vs 80–97 % on early-Nov build posts. Views at the same age: Rezi 219 (age 1, worst at age 1), color settings 304 at age 3 = below 50 % of the age-3 median (780).
- Cause (same as 24.11.): short captions (11.11.–24.11.) + niche guns/topics with low search demand (Rezi, Cronen Squall, Axion, color settings). Fix already live: SEO CAPTIONS v2 on all scheduled posts since 24.11. Test window runs to 01.12.; first v2 posts go live today 12:00.
- Topic fix: new slots only use CSI terms with volume (type 73 mw4 164K, mw4 aim assist 278K rising) – no niche guns.
- Process fix: the pre-post re-check found that the Nov 23 DMZ tuning nerfed the Patriot XMR in DMZ, while today's caption said "after 3 Season 1 buffs" for MP + DMZ. Caption corrected. New rule: the re-check must read the newest patch notes for EVERY mode a post mentions (MP, Warzone, DMZ), not only the mode of the buff.

## 2026-11-25 – slot test 10:00 vs 12:00 (user approved: "Ja")
- Metricool best-time (TikTok, Berlin time, week 23.–29.11.): weekday peaks 10:00 > 18:00 ≈ 12:00 (e.g. Wed 1432 / 1386 / 1359, Thu 1471 / 1378 / 1299); weekend about 40 % lower, peaks 10:00 + 12:00.
- Own data 01.–24.11.: no clear difference 12:00 vs 18:00 – topic decides (search share 85–97 % on top posts).
- TEST 26.11.–02.12.: midday slot at 10:00 instead of 12:00, evening slot stays 18:00. Everything else unchanged (one variable).
- Measure on 03.12.: views + For You share of the 10:00 posts at day 1 and day 3 vs the 12:00 posts of 17.–25.11. at the same age (docs/reach-snapshots.csv). Keep 10:00 only if clearly better (For You share / early views), otherwise back to 12:00.

## 2026-11-26 – early warning run
- ALARM (continues from 25.11.): (1) search share of the last 3 posts below 50 % (pistol ranking 11 % at ~14 h, Patriot XMR 31 % at age 1, Rezi 12 37 % at age 2) while early-Nov build posts sit at 86–97 %; (2) color settings 316 views at age 4 = 35 % of the age-4 median (892). Rezi 12 is the worst post at age 2 (264 vs median 415).
- Likely cause: young posts (search share builds over days: Rezi 34 % -> 37 % in 1 day), niche topics with low search demand (color settings, Rezi, pistols), and the SEO v2 captions only live since 25.11. (too early to judge). No status problem: no post near 0 views (pistol 214 after ~14 h).
- First signal for SEO v2: Patriot XMR (first v2 caption) 390 views at age 1 = best age-1 value of the last week (median 298). n = 1, keep watching.
- Fix in this run: Sat 28.11. filled only with high-demand topics: KG-7 Vulcan build (#1 sniper in MP + Warzone, CSI 'Mw4 snipers' 213K) at 10:00 and 'movement settings mw4' (CSI 421K / 724K, never posted) at 18:00. Scheduled posts 26.–27.11. re-checked: captions v2, wallpaper renders, no patch notes after Nov 23 -> no change needed. Slot test 10:00 untouched.
- Rule added (process): render.py slide names use the image basename (subfolder paths like mw4/w_X.png crashed the render); single-gun build posts must use build_render.py (per-build mode badges) – the verifier caught WARZONE badges on MP/DMZ slides from render.py.

## 2026-11-27 – autopilot run: posts parked, no new posts scheduled
- Found: the 4 CoD posts for 27.–28.11. (Type 73 build, MW4 aim assist, KG-7 Vulcan build, movement settings) were changed on 26.11. ~11:00 to Metricool DRAFTS dated 28./29.12. (same "parking" pattern as the paused GTA posts). No note in the repo or reach log explains it → treated as a deliberate pause; the autopilot did NOT re-schedule or fill slots and asked the user.
- Numbers (no alarm): SEO v2 posts Oden 561 (age 1, 68 % search), Mosin 495 (age 1), Patriot 460 (age 2) vs pre-v2 Rezi 320 / LMG 443 at similar age. No post near 0 views, statuses all PUBLISHED.
- Rule: any run that parks/pauses posts must log the reason in docs/reach-log.md so the next run knows whether to fill the slots.

## 2026-11-28 – autopilot run (no alarm)
- Found: only the user-approved GTA cheat codes post (29.11. 10:00) was scheduled -> 5 empty CoD slots (28.11. 10:00 + 18:00, 29.11. 18:00, 30.11. 10:00 + 18:00). The 4 parked drafts (Type 73, aim assist, KG-7, movement settings) stay parked (overlap rule).
- Numbers (Metricool, age ~1 day): perks 686 (best age-1 value of the week, 42 % search), weapon XP 303 at ~0.6 days (25 % search, 67 % of the age-1 median ~450 -> no alarm). Build posts keep the highest search share (Oden 73 %, Mosin 61 %, Cronen Squall 65 %); explainer posts get more For You (weapon XP 75 %, perks 57 %).
- Topic choice: all high-search meta guns are already posted -> remaining unposted guns ranked by meta data (codmunity pick rate/tier): CSG-35 (#12, free S1 SMG), X-58 Nyx, MAR-9 (B tier). Warlord skipped (weakest, stale codmunity page). Non-build slots: CSI 'Mw4 tips and tricks' 286K (+1000 %) and 'rewasd mw4' 30.1K (+1000 %).
- Process rule (new): hero/cover images must not carry baked-in logos -> mv_* screenshots and gfx_x01 (MW4/DMZ logo in the corner) are excluded; clean official screenshots: gfx_backstab/canyon/lithium/mumbai/nyc/reactor/sentry/shoothouse.
- Process note: qa.py re-opens _build/*.html, so a QA re-run after another prep.sh render checks the wrong slides -> always re-run the full prep.sh for that post.

## 2026-11-29 – autopilot run (search-share alarm, no post change)
- Slots: all filled through 02.12. (29.11. tips & tricks 10:00 + MAR-9 build 18:00, 30.11. CSG-35 + reWASD, 01.12. Warlord + GTA money guide, 02.12. prestige + .50 GS); 03.12. reserved for the Reloaded watcher. Nothing new scheduled.
- ALARM (search-share criterion only): last 3 CoD posts X-58 Nyx 21 % (age 1), weapon XP 39 %, perks 35 % search vs 70–97 % on early-Nov builds. Views are NOT weak: X-58 475 at age 1 (age-1 median 368), perks 878 / weapon XP 423 at age 2 (median 419), Oden 837 + Mosin 1,085 at age 3 (median 475) = best values at their age in the file. No post near 0 views.
- Cause: 2 of the 3 are explainer topics (For You heavy: 57–63 %), X-58 is a niche gun with low search demand and only 1 day old (search share builds over days). No caption/status problem (all SEO v2, all published).
- Fix: none needed on scheduled posts (v2 captions, 1 build post per day already). Topic rule reinforced: after Reloaded prefer new Reloaded guns (status NEW in docs/trends) over remaining niche guns once reliable build data exists.
- GTA: all 61 cheat codes 804 views at <1 day (49 % search) – strongest young post this week.
- News check: no weapon tuning since 23.11. (IW 26.11. holiday fixes = bug fixes only, Double XP until 30.11. 19:00 CET); scheduled facts still current. No official Reloaded blog yet (watcher 07:14).
