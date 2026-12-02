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

## 2026-11-29 – WEEKLY self-improvement run (Reichweiten-Optimierung)
- Data: Metricool TikTok posts 01.–29.11. (TKPO02/05/07/08/10/16/20/21/22) + best time (TikTok, Berlin, 30.11.–06.12.). Caveat: search posts keep growing for weeks, so week totals favour older posts; fair comparisons use docs/reach-snapshots.csv at the same age.
- Week totals: posts 22.–28.11. = 8,929 views (14 posts, median 571, avg search share 49 %); posts 15.–21.11. = 16,358 (15 posts, median 722, 51 %) – but last week's posts are 7 days older and include 2 outliers (GTA editions 3.8k, Warzone loadout 3.4k).
- Same age (day 3): SEO v2 posts (from 25.11.) median 837 (Mosin 1,085 / Oden 837 / Patriot 533) vs pre-v2 posts 21.–24.11. median 480 (VEL 1,035, Cronen 556, Warzone settings 524, Axion 506, LMG 443, sniper 436, Rezi 320, color 304). Build posts only: v2 837 vs pre-v2 531. Positive, n = 3; SEO v2 test ends 01.12. -> final verdict in the next weekly run (keep for now).
- Top 3 of the week: Mosin-Nagant build 1,085 (meta sniper, MW4 + Warzone in line 1, 71 % search), Cronen Squall build 899 (new S1 gun, 67 % search), perks 878 (evergreen MP topic, For You 63 %). Bottom 3: color settings 327 (niche settings, 9 % search), weapon XP 423 / pistol ranking 423 (explainer/ranking, low search demand), Rezi 12 434 (niche shotgun).
- Drivers: (1) topic search demand is still the #1 factor – the early-Nov meta guns (PPSh 12.7k, Oris 11.7k, Osprey 6.8k, Kastov 6.4k) are all posted; remaining guns are niche. (2) Builds that target Warzone in the search line beat MP-only builds at the same age: Warzone-in-line-1/tags builds (VEL 46 1,035 @3, ISO Nightshade 1,090 @4, Mosin 1,085 @3) median ~1,085 vs MP-only builds (Axion 506, Cronen 556, Rezi 320, Patriot 533, Oden 837 @3; M4 693 @4) median ~545. Our best non-launch post of the month is "Best Warzone loadout" (3.4k, 86 % search) and CSI "meta warzone mw4" = 1.03M (biggest MW4 term). Confounded with gun popularity (VEL/ISO/Mosin are meta) -> needs a clean test. (3) Hashtags/first comment: no measurable difference this month. (4) Wallpaper design (from 25.11.): no visible effect on search share; not a reach lever (design untouched).
- SLOT TEST 10:00 (runs 26.11.–02.12., NOT changed): first numbers only. Day 1: 10:00 posts Mosin 495 / X-58 Nyx 475 (median 485) vs 12:00 posts 23.–25.11. 361 / 374 / 390 (median 374). Day 3: Mosin 1,085 vs 12:00 posts median 506. Looks good but overlaps with SEO v2 (all 10:00 posts are v2) -> decide on 03.12. only.
- Best time (Metricool, 30.11.–06.12.): weekdays 10:00 peak (Mon 1,089, Tue 1,136, Wed 1,432, Thu 1,471) ≥ 18:00 ≥ 12:00; weekend ~40 % lower, 10:00 still the peak.
- ONE REACH CHANGE (variable = Warzone search targeting on build posts): every build post whose verified data has a Warzone build puts "Warzone" in the search line: TikTok title "Best <gun> build MW4 + Warzone: 3 loadouts + codes", caption line 1 "Best <gun> build MW4 + Warzone 🔥", hashtags "#mw4 #<gun> #mw4loadout #warzoneloadout #warzone". Only when the slides really contain a Warzone build (no Warzone build = keep MP wording). Applied to the scheduled CSG-35 (30.11.), Warlord (01.12.) and .50 GS (02.12.) posts (same media, only title/caption line 1/hashtags). Overlaps with the slot test + SEO v2 (all posts in both arms have v2 captions; both arms run in both slots).
- Hypothesis: Warzone has the bigger search audience (meta warzone mw4 1.03M), so the same build ranks for more queries -> higher search share and views at the same age.
- Measure (next weekly run 06.12., final 13.12.): views + search share at day 3 of Warzone-targeted builds (CSG-35, Warlord, .50 GS + later ones) vs MP-only builds 22.–29.11. (Axion, Cronen, Rezi, Patriot, Oden, MAR-9 line 1 MP) at the same age. Keep if median day-3 views ≥ +20 % and search share ≥ the MP-only median; otherwise roll back to "Best <gun> build MW4".
- Compliance fix (not a test): the prestige post (02.12.) had #callofduty, which HASHTAGS v3 bans as too broad -> replaced with #mw4multiplayer. Broad tags slipped in repeatedly (many Nov posts) -> automatic check added (see quality).
- QUALITY (repeated mistakes -> automatic checks, all tested): (1) qa.py --caption now lints full captions: exactly 5 hashtags, no broad tags (#callofduty, #fyp, #gaming …), no duplicates, 250–650 characters before the hashtags. (2) qa.py: ERROR when _build/<slide>.html is newer than the slide (another render overwrote it; incident 28.11. "QA re-run checked the wrong slides"). (3) bin/prep.sh stops when a data JSON uses an image from templates/meta-carousel/img_blocklist.txt (baked-in logos: mv_*, gfx_x01; incident 28.11.).

## 2026-11-30 – autopilot run (no alarm, nothing new scheduled)
- Slots: all filled through 02.12. (30.11. CSG-35 10:00 + reWASD 18:00, 01.12. Warlord 10:00 + GTA money guide 18:00, 02.12. prestige 10:00 + .50 GS 18:00); 03.12. reserved for the Reloaded watcher (no official Reloaded blog yet, launch-watch 07:15).
- Numbers (Metricool 30.11. morning, same-age CoD medians from reach-snapshots.csv): MW4 tips and tricks 748 at age 1 (2.0x median 374, 94 % For You), MAR-9 build 297 after ~14 h (0.79x, but 84 % search = best young search share this week), X-58 581 @2 (1.38x), perks 941 @3 (1.83x), Mosin 1,350 / Oden 1,003 @4 (2.46x / 1.83x). GTA: all 61 cheat codes 1,807 @2. Only old known flops below 50 % (color settings 22.11., GTA beginner tips 19.11.) -> no new alarm. Search-share criterion off (MAR-9 84 %).
- News (last 24 h): no new MW4/WZ patch since 23.11. (DMZ-only damage pass); Reloaded still expected 03.12. ~07:00 Berlin via in-game countdown, no official blog. Scheduled facts still current; captions pass qa.py --caption.

## 2026-12-01 – autopilot run (no alarm, nothing new scheduled)
- Slots: all filled through 02.12. (01.12. Warlord 10:00 + GTA money guide 18:00, 02.12. prestige 10:00 + .50 GS 18:00); 03.12. reserved for the Reloaded watcher. Captions of the scheduled CoD posts pass qa.py --caption.
- Numbers (same-age CoD medians, reach-snapshots.csv): MW4 tips and tricks 1,157 @2 (2.74x, best at its age, 96 % For You), CSG-35 build 423 @1 (1.13x), reWASD 423 @<1 (1.13x), MAR-9 build 358 @2 (0.85x). GTA cheat codes 2,724 @3. No post < 50 % of median, no ~0-view post.
- Search share soft signal: CSG-35 15 %, MAR-9 20 %, reWASD 43 % (young posts, builds at age 1–2 usually 20–60 %) -> no alarm, watch on 02.12. Data caveat: MAR-9 search share was logged as 83.5 % on 30.11. but Metricool now gives 20.3 % (TKPO21) – the 30.11. value was likely read from the For You column; check column order (TKPO16 = For You, TKPO21 = search) every run.
- Learned: explainer posts with high-demand evergreen terms (tips & tricks, perks) now beat niche-gun builds at the same age – keep mixing them with meta-gun builds.
- News (last 24 h): no new MW4/WZ tuning patch; no official Reloaded blog yet (watcher's job).

## 2026-12-02 – autopilot run (ALARM: 2 posts with a failed For You start)
- Slots: 02.12. AK74u 10:00 + Juggernaut 18:00 (scheduled), 03.12. reserved for the Reloaded watcher (ONE post, launch moved to Wed 02.12. 18:00 Berlin), 04.12. prestige 10:00 + EMPTY 18:00 -> filled with "Best AR MW4" (all 9 assault rifles ranked by tier, no builds = no overlap).
- ALARM: Warlord build 113 views at age 1 = 0.29x the CoD age-1 median (390, n=15) = worst CoD post at age 1 in the file; GTA money guide 85 views at <1 day vs 804 for the GTA cheat codes post at the same age (0.11x). Both have a normal search share (61 % / 75 %) but almost no For You views (27 % / 18 % of very low totals) -> the For You seed test failed for 2 posts in a row. Statuses PUBLISHED.
- Likely cause: (1) Warlord = weakest/niche gun (B tier on metaradar, skipped on 28.11. for that reason) -> low demand; (2) GTA interest fading 2 weeks after launch + money/robbery topic; (3) Metricool lag possible (Metricool data for <24 h posts was too low before). Not caused by caption/hashtags (both SEO v2, 5 tags).
- Fix (allowed changes): next free slot gets a high-demand class ranking (best AR, SMG ranking was 4.2k) instead of another niche gun; no more niche-gun builds (Warlord / .50 GS / Hyeon Auto-type guns) – rule reinforced. User asked to check both posts in TikTok Studio (For You eligibility / account check) – app only.
- Rest normal: reWASD 478 @2 (1.13x), CSG-35 465 @2 (1.10x), MAR-9 419 @3 (0.79x), MW4 tips and tricks 1,351 @3 (2.53x, still best explainer).
- 04.12. 18:00 Best AR MW4: codmunity + warzoneloadout tiers (both 24.11., same order), QA 0/0, verifier FAIL -> 8 fixes -> PASS on re-check items, byte check 7/7, playhq/tmp cleaned. MUST be re-checked in the Fri 04.12. run against the Season 1 Reloaded patch notes + updated tiers (M16 Burst Apex for the M4 is an Event Pass reward).
- Process: s1_render guns slides can now carry explain rows under the guns (no half-empty slides). Verifier caught a repeated Apex tip + a repeated M4 build stat -> NO OVERLAP also covers single stats of earlier build posts.
