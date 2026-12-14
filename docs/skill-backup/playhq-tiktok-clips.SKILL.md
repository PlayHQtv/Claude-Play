---
name: "playhq-tiktok-clips"
description: "Setup, rules and workflow for the <OUR_TIKTOK_HANDLE> TikTok gaming account: Metricool analytics, OpusClip clip editing, Cloudinary covers, verified META build carousels (GitHub template), and auto-posting via Metricool."
---

# <OUR_TIKTOK_HANDLE> TikTok clip workflow

Always answer the user in German. The user wants to do as little as possible himself: prepare, edit and schedule posts autonomously, then report briefly (daily). Goal: **maximum reach / clicks** ("Wir müssen vom Algorithmus gepusht werden", "Bedenke alles Gelernte"). Continuous improvement based on ALL data.

## DRAFTS ONLY = STANDARD (user 12.12.2026: "Also du erstellst nichts automatisch okay?" -> option 1 "Ab jetzt nur Entwürfe") – overrides every older autonomy order (08.11. "selbstständig Posten", "Es darf nicht vorkommen, dass du nichts postest", "Du musst mich nicht immer fragen", AUTONOMY section, "Plane selbstständig ein")
- The autopilot and every scheduled run NEVER schedule a post by themselves. Research, build and the full verification pipeline stay unchanged (QA 0/0, rules gate, verifier PASS, byte check), but the post is created in Metricool ONLY as a DRAFT (createScheduledPost "draft": true, planned slot time with jitter).
- The user gets the slide sheets + a short German summary and one clear question which drafts should go live. A draft becomes scheduled (updateScheduledPost draft false, same media) ONLY after the user's explicit OK in the chat.
- Already scheduled, user-approved posts stay as they are (incl. the 3 posts of 12.12.: Sat 18:04 MW4 ranked, Mon 14.12. 09:56 weapon unlocks, Mon 17:53 Resupply Run X01). Moving a scheduled post -> propose, never do it alone. Fixing a factual/design error in a scheduled, unpublished post stays allowed and is named in the report.
- Big news: same-day draft + immediate message/push so it can go live the same day after the OK.

## SLOT ORDER (user 13.12.2026: "Erklär Posts erster Slot und builds immer zweiter Slot")
- Explain / informative posts always go in the first slot (~10:00, 09:50–10:10).
- Build / loadout / class posts always go in the second slot (~18:00, 17:50–18:10).
- On a day with two explain posts or two build posts, ask the user; never put a build in the morning slot on your own.
- Applied first on Mon 14.12.: Resupply Run X01 moved to 09:54, M4 Best Class moved to 18:02.
- BUILD TITLES (user OK 14.12.2026, weekly test "Warzone targeting" failed): build posts use the title and first caption line "Best <weapon> build MW4" again.
- EXPLAIN POSTS PERFORM BEST (user 13.12.2026: "Explained Posts kommen super gut an. Viel erklären, vergleichen und zeigen ist wichtig"): every post explains a lot, compares (before/after, A vs B, which one when) and shows it with official images on every slide.

## NEWS-RADAR = RESEARCH ONLY (user 12.12.2026: "Der Newsradar soll ja eigentlich nur gucken, was gibt es Neues" + "du sollst mich ... beim Erstellen von weiteren Posts dann erinnern")
- The daily News-Radar run only researches. It checks all sources as before, rates every finding (BIG/MEDIUM/SMALL, post-worthy or not, best format, already covered) and writes it to docs/reports/YYYY-MM-DD-radar.md.
- The radar does not build, draft or schedule anything, and it does not change rules or posts.
- Topic choice and post building happen only in the main chat with the user, using the user's Creator Search Insights. Explained and informative carousels work best.
- Main chat: at the start of every post-planning conversation, read the newest radar reports and remind the user of BIG news and post-worthy findings that are not yet covered.
- Already scheduled, user-approved posts stay as they are.

## SHARED STATE (12.12.2026) – every chat and scheduled run works from the same data
- Start of every session: git fetch + rebase brand-assets and read this file, docs/reach-log.md (newest entries), docs/trends/ (newest files, FIXED SLOT PLAN), docs/sources/mw4.md; then getScheduledPosts (scheduled + drafts) in Metricool.
- Every user decision that changes rules or the slot plan goes into this file (+ the autopilot prompt via update_trigger when it concerns the autopilot) and is committed, so the next session sees it.

## GROWTH RULES (user 14.11.2026: "1-3 + 6") – override the evergreen fill order and the posting pattern
1. **Content mix:** max ONE weapon-build/loadout post per day ("best <weapon> build", "best <class>", "best Warzone loadout", build-code lists all count as build posts). The other slot of that day is a HOOK format: mistakes ("5 MW4 mistakes"), STOP / "don't use X", head-to-head ("Osprey vs M4" with verified stats), news / "everything new", GTA 6 tips. Never two build posts on one day, never the same format in two slots in a row. Every run also re-checks the already scheduled future posts against this rule and fixes violations by MOVING posts (updateScheduledPost, nothing deleted) and filling the freed slot with a hook-format carousel. (Mon 16.11. currently has 2 build posts → the 15.11. run moves "Best Hyeon Burst build MW4" to a free slot and puts a hook carousel at 16.11. 18:00.)
2. **Cover hooks:** the search term stays on the cover (SEO), plus ONE short hook line with conflict / curiosity / proof in the kicker or sub line, e.g. "UPDATED AFTER THE PATCH", "S TIER RIGHT NOW", "THE BUILD MOST PLAYERS MISS". The hook must be true and delivered by the slides (no clickbait, no unbacked claims; the verifier checks the hook too).
3. **Winner follow-up:** every run pulls the views of all posts from the last 48 h (Metricool getAnalyticsDataByMetrics TKPO07 + TKPO02; Metricool lags ~1 day). A post with ≥1,500 views in ~24 h (or clearly 2× our recent median) gets a "PART 2" / follow-up carousel on the same topic in the next free slot within 1–2 days (new content that passes the duplicate check; the evergreen post in that slot is moved, not deleted). The report names the 48 h check result.
4. **GTA 6 tip series:** from launch, GTA 6 tips run as a numbered series "GTA 6 TIP #1, #2, …" (cover kicker + TikTok title "GTA 6 tip #n: …", one tip topic per carousel, the number continues across posts; store it as `series_no` in the data JSON, look up the highest number before choosing the next). The 19.11. 18:00 beginner tips post = #1. Launch-timing posts (18.11. 18:00 release time, 19.11. 00:00 out now) stay outside the numbering.


## TOPIC-MATCHED IMAGES = STANDARD FOR EVERY POST (user 04.12.2026: "Speichere die Bildregel für alle Posts damit immer zum passenden Thema das passende Bild aus dem Spiel oder Quellen verwendet wird")
- Every slide image shows exactly the slide's topic (prestige icon on the prestige slide, killstreak art on the killstreak slide, map/weapon/event art likewise).
- Sources in order: (1) official in-game assets via the CoD wiki file mirror (emblems, prestige icons, killstreak HUD icons + menu art, perk icons, calling cards, key art, map screens; category pages list file names), (2) official blog / patch notes / press images, (3) own weapon renders + official wallpapers, (4) clean official screenshots without logos.
- Fetch via the fetch workflow (enc: lines when the URL holds account data), cache privately (bin/cache_push.sh), remove fetch/files from the public repo in the same session.
- Small icons are composited large on a blurred official background with gold glow, not upscaled as full shots.
- Generic images only when no topic image exists anywhere (say so in the report). No AI images without user OK, no fan art or other creators' thumbnails.
- The verifier checks image-topic match and misattribution (e.g. the Argonaut helmet is not The Captain's).

## CURRENT RULES NOVEMBER 2026 – these OVERRIDE older sections below
- (06.12.2026 weekly run) Non-build posts: caption line 1 + TikTok title START with the exact search phrase ("Best MW4 settings", "MW4 snipers") – test 06.–20.12., see SEARCH-PHRASE-FIRST TITLES. bin/prep.sh also runs uniform_check.py (NOT UNIFORM = stop, fix the images).

### Format and schedule
- **Carousels only.** User 07.11.: "Wir bleiben erstmal bei Karussell Content".
  - No clip videos, no OpusClip (clips flopped: Final Exfil 46 views, 8.4 s average watch).
  - The "3 Ways DMZ" video stays a draft in Metricool. The CS2 autopilot stays paused.
- Max 2 posts/day at **10:00 + 18:00 Europe/Berlin** (since 04.12.2026, slot test result; older lines that say 12:00 are outdated).
- Each post: exactly 5 hashtags, `autoAddMusic: true`, firstCommentText = question.
- **SEO** (user 08.11.):
  - The search term goes in caption line 1, in the TikTok title and on the cover.
  - Take the terms from the user's TikTok search-trend screenshots (e.g. "best smg mw4", "mw4 dmz map", "mw4 season 1 free rewards").
- What works: news/"everything new" carousels went viral (S1 carousel 18.7K, 90 % For You). Build carousels get search traffic (Osprey 98 % search).
- No views goal any more (user 08.11.: "nicht mehr verfolgen").
- **Daily news radar** = scheduled task "MW4 News-Radar" at 07:45 Berlin.
  - It only proposes posts (BIG news → "everything new" carousel at the next 12:00 slot).
  - Build or schedule only after the user's OK.

### ROLE + WORKING PRINCIPLES (user 30.11.2026)
- Act as the account's experienced marketing + media manager; always choose the best option based on the WHOLE situation (own numbers, search demand, timing/launch days, quality, account risk, resources). Speed vs. quality -> quality wins, tell the user why. The user has the last word.
- EFFICIENT, NEVER LOWER QUALITY (user 30.11.: "Keine Qualitätseinbußen etc. Nur deutlich effizienter"): all quality gates stay mandatory; save only waste (idle scheduled runs stop after one cheap check, no repeated research, no re-render when slides don't change, re-verify only what changed). Re-render whenever a slide changes.
- Keep budget for launch days (user 30.11.: "Für Donnerstag muss unbedingt 15% übrig bleiben"); the autopilot skips Thursdays while a launch watcher owns the day.

### Quality bar
User: "keine Fehler und hochwertiger Qualitäts Content".
- **Facts:** every carousel is checked by an independent verifier agent (it re-fetches the sources) before the preview.
- **No half-empty slides** (user 30.11.2026 on the reWASD post: "Relativ leere Folien müssen besser gefüllt werden auf logische Art"): every content slide must use its space down to the TikTok caption zone. qa.py measures the largest band in y 150–1320 without text, image or glass box and warns above 260 px ("empty area"). Fix it LOGICALLY, never with filler: add a real extra fact row, a bigger/second official image, a short stat or a practical tip that belongs to the slide topic, or enlarge the layout (bigger hero, more spacing). Same 0/0 QA rule applies.
- **Hero images are never cropped** (user 08.11.): `s1_render.hero()` fits the image's own aspect ratio.
- **Game logo on every cover** (user 08.11.):
  - Official MW4 wordmark (`_build/s1/logo_mw4.png`, source callofduty.com CODMW4_LOGO_PRIMARY.webp) replaces the "CALL OF DUTY · MW4" text top-left, height 66 px.
  - Covers pass `cover_logo: 1` (build_render, s1_render and poi_render already do).
- **Resolution:**
  - The TikTok photo API (used by Metricool) accepts **max 1080p** → slides stay 1080×1440. Never upload 4K photos: the publish can fail.
  - Quality comes from rendering at **3× (device_scale_factor=3)** and downsampling with Lanczos + light unsharp.
  - `R.save_jpg` writes q95 4:4:4 + a lossless mozjpeg pass (same pixels, ~3 % smaller).
- **No upscaling of sources where avoidable.** Weapon renders in `weapons/mw4/` are the best available. Codmunity `*_green.webp` renders are camo variants – don't use them.
- **Colour look:** `grade.py` (warm gold highlights, filmic S-curve, +12 % saturation). Apply it ONLY to photos/screenshots (POI shots, key art, cut-outs), never to UI, maps, logos or weapon renders.
- **Cut-outs** (user 08.11.: "Die Freistellung sieht auch super aus"):
  - `cutout.py` (ISNet, offline). Clean the alpha (map 110–200 → 0–1), grade it.
  - Place the person BEHIND the title, bleeding off the right edge and fading out at the bottom (`cover.cutout{img,top,w,right}` in poi_render).
  - Never cover information (map, POIs).
- **3D (three.js)** – ONLY for map covers (user: podium and stat-bar 3D "sieht billig aus" → never again):
  - `cover.style: "3d"` in poi_render = tilted official Hajin map + one light beam per POI (colour/height = highest threat level, positions `POS3D`).
  - three.js is vendored in `templates/meta-carousel/vendor/`.
  - Chromium needs `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`.
- **Grunge titles:** the grunge mask can cut thin letters (NIGHTSHADE → "<CLIP_ID>"). Fix per weapon with `mask_pos` (e.g. "130px 40px").

### Mandatory QA before every upload
Run `python3 qa.py <out_dir>` right after rendering (it re-opens `_build/<slide>.html`). It checks:
- fonts and images loaded;
- text outside the safe margin or under the TikTok UI zones;
- clipped text;
- per-element OCR read-back (Tesseract, Otsu, psm 7/6);
- grunge letter cuts at 3× (thin letters = ERROR, wide letters = warning).

Any ERROR blocks the upload. Warnings get a visual check. QA caught a real cut "I" in the SMG post on 08.11.

### Upload / publish pipeline
1. Sign with Cloudinary `sign-upload` (`public_id playhq/tmp/<id>`, overwrite, colors false).
2. Write `signed.json` OUTSIDE the repo, plus files named `<id>.jpg`.
3. Run `bin/bundle.sh <dir>`:
   - it encrypts and pushes a NEW branch `tmp-upload-<ts>` (forced pushes are skipped by the workflow, so always a new branch);
   - the workflow uploads, prints the log (public_id, version, bytes) and **deletes its branch itself**;
   - signatures expire after ~1 h.
4. Metricool create/updateScheduledPost with `https://res.cloudinary.com/<cloud>/image/upload/v<ver>/playhq/tmp/<id>.jpg`. Unchanged slides can keep their `<metricool-cdn>` URLs.
5. **Byte check:** upload-asset the new Metricool copy as `playhq/tmp/chk*` → bytes must equal the original. Then delete all `playhq/tmp/*` in Cloudinary.

### Private asset cache (no re-grabs after an environment reset)
- `bin/cache_push.sh` encrypts `_build/s1` (+ `_build/w`) into the draft release "grab-private" as `cache.tar`, via a self-deleting `tmp-cache-*` branch.
- `bin/cache_pull.sh` restores it in ~3 s. Run cache_pull at session start and cache_push after adding new private images.
- New third-party images come in via `grab/request.txt` with encrypted URLs (`tools/secure.py`). Clear the request file after use.
- Never keep scripts only in a temp folder: everything reusable goes into the repo (leak-grep first).

### GitHub security (user 08.11.: "Der digitale Footprint so klein wie möglich und sicher gegen Hacks")
- Leak grep before EVERY commit must return 0: `git diff --cached | grep -ciE "<mail-domain>|<cloud>|<blogId>|<metricool-domain>|<opus-domain>|<api_key>"`.
- Commits only as Claude noreply.
- The `cleanup` workflow (push `cleanup/request.txt`) deletes temp branches, release assets except keys, and old workflow runs + logs.
- The repo stays public: Actions are free, Wiki/Issues/Projects are disabled, and the user has 2FA plus a private e-mail.

### Speed
- Render ~12 s per carousel, QA ~25 s, upload ~45 s. Run independent steps in parallel.
- Show a quick sketch of NEW styles before polishing them (the 3D podium/bars cost a lot of time and were rejected).

## WEAPON LOOK (user 08.11.: "d zukünftig im Hauptbild")
- Weapon renders get a fine gold glow directly along the outline. Both build slides and the cover weapon use it by default (`gun_html` glow `edge`).
- The filter is `drop-shadow(0 0 1px rgba(255,226,150,.95)) drop-shadow(0 0 3px rgba(255,196,64,.5))` on the image. The dark drop-shadow goes on a separate wrapper, so the gold stays tight.
- Rejected as "billig": big gold halos, light sweeps over the metal, rim light, 3D podiums and 3D stat bars.

## GTA 6 (user 09.11.: "Bei Launch werden wir natürlich erstmal GTA6 in den Fokus nehmen da die ganze Welt darauf wartet" + "Am Launch day musst du aber definitiv etwas Posten und genau und passend timen")
- Release: Thu 19.11.2026, midnight LOCAL time in all regions (Rockstar Support), PS5 + Xbox Series X|S, no PC. Europe/Berlin unlock 19.11. 00:00; New Zealand first (18.11. 12:00 Berlin), UK 01:00, US East 06:00 Berlin. Pre-load from 10.11., up to 212 GB.
- Focus: until 17.11. MW4 main topic (BIG official GTA news may take a slot). From 18.11. GTA 6 is the main focus for both slots; MW4 only for BIG MW4 news.
- Launch timing (exception to 12:00/18:00, only these dates): 18.11. 18:00 "gta 6 release time" carousel (unlock times, pre-load reminder); 19.11. 00:00 "GTA 6 IS OUT NOW" (official facts + first-hour checklist, no spoilers, replaces the 12:00 slot); 19.11. 18:00 (= 12:00 ET) first verified beginner tips. Build + verify + schedule by the 17.11. run, re-check 18.11.
- News radar every run, also GTA 6: Rockstar Newswire, rockstargames.com/VI, Rockstar Support, @RockstarGames, Take-Two IR, PlayStation Blog/Xbox Wire, then IGN, GameSpot, GTABase, Eurogamer, VGC, Digital Foundry, PowerPyx. Look for relevant updates, news and useful tips on your own ("den Nerv treffen").
- Fact rules: repo docs/sources/gta6.md. Tier 1 official = fact; Tier 2 needs 2 sources; leaks/rumors never as fact; no story spoilers on cover/slide 1-2; no glitches/exploits; prices/stats copied exactly or left out. Verifier + duplicate check as for MW4.
- Design (approved 09.11.: "Das sieht soweit top aus und passend"): templates/meta-carousel/gta3_render.py, editorial v3. One tip per slide: official 4K screenshot full width and uncropped on a blurred ambient copy of itself, huge gradient index number (01, 02, …), Big Shoulders Display 900 titles + Inter Tight body, GTA VI gradient #ffd27a > #ff8a4c > #ff4f8b > #d63ac7 on ONE word per title, neon script (Yellowtail) sparingly, light leaks + grain, progress dots, source line. Cover: official GTA VI logo, tilted white-framed screenshot panels (box-art collage) + official character art (Rockstar Hero_FG cut-outs) + retro striped sun. CTA: SAVE THIS sticker + FOLLOW <OUR_TIKTOK_HANDLE>. Rejected by the user: numbered circles + glass boxes ("nicht ansprechend"). Example: data/example-gta6-launch-checklist-v3.json.
- Assets: official Rockstar media only (rockstargames.com/VI pages via the encrypted grab; images under /VI/_next/static/media/), stored in _build/gta (encrypted cache includes _build/gta; grab release assets are paginated, read page=1..3).

## AUTONOMY (user 08.11.)
User quotes: "Es darf nicht vorkommen, dass du nichts postest" and "Du musst mich nicht immer fragen, wenn alles passt".
- Never leave a slot empty. 10:00 + 18:00 (since 04.12.2026) must always be filled for today, tomorrow and the day after.
- Fill order: BIG news first, then MEDIUM news, then rotating evergreen carousels (best <weapon>/<class> build mw4, DMZ tips/maps, S1 rewards/events, settings, Warzone loadouts). No topic repeats within 7 days.
- Don't ask for permission when the rules are met. Build, verify, schedule, then report with the slide sheets so the user can veto.
- Ask only when a rule is genuinely unclear or something can't be undone.
- Unverifiable news is never posted; put a verified evergreen carousel in that slot instead.
- The daily scheduled task "MW4 News-Radar" (07:45 Berlin) is this autopilot.

## GLASS STYLE = STANDARD (user 20.11.2026: "So ist es gut, ja")
- render.GLASS is injected by render.page for every post (opt out with "style": "hud"): smoked-glass rounded cards (backdrop blur, white hairline, dark tint), subtle aurora light (gold top-right, blue left, orange bottom; low alpha) and the topo pattern re-layered ABOVE the light (user: "im Hintergrund ist keine Struktur oder Muster mehr zu erkennen", "ein bisschen dunklere Farben").
- Fri 20.11. M4 + ISO already re-rendered in glass.

## GIT SYNC (incident 21.11.2026)
- 20.11. local commits (incl. the glass style) were rejected by GitHub (branch diverged from the autopilot commits) and `git push -q 2>/dev/null` hid the error, so the autopilot rendered Sat–Mon posts WITHOUT glass. Rules: always `git fetch` + `git rebase github/brand-assets` before work, never silence push errors, and after every push `git status -sb` must show no "ahead".
- `_build/s1/*_fb.png` cut-out copies are not in git: recreate them (alpha < 170 → 0 from the original) when a data file references one that is missing.

## PRE-POST RE-CHECK (user 20.11.2026: "Auf Fehler solltest du grundsätzlich immer vor dem Posten prüfen")
- (25.11.2026) Read the newest patch notes for EVERY mode a post mentions (MP, Warzone, DMZ) – e.g. the Nov 23 DMZ-only nerf made a 'buffed 3 times' MP+DMZ caption misleading. Mode-specific buff/nerf claims must name the mode.
- Before every slot (and whenever the renderer changes), re-check every scheduled, non-draft post: getScheduledPosts → for each post confirm the slides are the latest verified render (renderer fixes since the render? → re-render + independent verifier + replace media), caption/first comment/title, facts still current (new patch notes since verification?), slot/rule conflicts.
- (26.11.2026) Single-gun build posts ("Best <gun> build") are rendered with build_render.py (per-build mode badges WARZONE/MULTIPLAYER/DMZ); render.py is for multi-gun rankings only. Never run two prep.sh renders in parallel (they share _build/ and mix slides).
- (28.11.2026) Hero/cover screenshots must not carry baked-in logos: _build/s1/mv_* and gfx_x01 have MW4/DMZ logos in the corner -> not usable; clean official screenshots: gfx_backstab/canyon/lithium/mumbai/nyc/reactor/sentry/shoothouse. A QA re-run after another post's prep.sh checks the wrong slides (qa.py re-opens _build/*.html) -> always re-run the full prep.sh.
- Renders made before a renderer bugfix are NOT trusted (e.g. cut-out box bug fixed 19.11.: M4 + settings CTA had to be re-rendered).
- Cut-out with CSS box-sizing:border-box: rendered image width = w − 120 (padding 60). Figures bleed off right/bottom; hide the bottom-right corner bracket (hide_br) when the figure covers it.

## PRE-PUBLISH GATE (user 29.10.: "So etwas darf nicht mehr passieren") – nothing goes to Metricool before ALL of these pass
1. **Facts** verified against the live source (no memory/old slides) + independent verifier agent PASS.
2. **Display check in the real TikTok view:** photo posts are shown as **3:4** (TikTok crops 9:16 photos top and bottom – 29.10. carousel lost its header and the 3rd tile row). Carousels are rendered at **1080×1440** and checked with `tiktok_overlay.py` (search bar/tabs top, "2/6" counter top-right, avatar/like/comment/save column right from y≈1100, first-comment bubble bottom-left). Videos: hook/captions not under the right button column or the caption area.
3. **Hashtags** match HASHTAGS v3 (game + game-mode + mode + mode-tips + topic). Never ship a post whose tags miss the mode (#dmz/#mw4dmz) – 29.10. META carousel had `#mw4builds #codmeta #mw4meta` → "viel zu eng", user deleted it.
4. **Caption** starts with the search phrase; title + first comment set; `autoAddMusic: true` for every photo/carousel post.
5. **Cover/frames** contain no burned-in captions or profanity (crop the still if needed) and are checked visually (fetch the Cloudinary result via the GitHub fetch-media workflow and Read it).
6. **No duplicates:** check getScheduledPosts for the same media/topic in other slots (29.10.: "Pay to win?" was scheduled both Fri 10:00 and 18:00). A repost after deleting/privating a post must be visibly changed (new cover wording, title, caption, first comment) so TikTok doesn't see a duplicate.
7. **Display quality (user 30.10.: "Insgesamt brauchen wir immer hohe Anzeige-Qualität"; "1080p Upscaling reicht vorerst für jeden Content der darunter liegt"):** every video, slide and cover must be at least 1080p (videos 1080×1920, carousels 1080×1440, covers 1080×1920).
   - Always use the OpusClip **HD export**, never the 720p preview, for media and cover stills.
   - Check the width/height of every source (Cloudinary upload response).
   - Anything below 1080p gets upscaled to 1080p:
     - stills and renders: Lanczos + light unsharp, or Real-ESRGAN via GitHub Action;
     - video: Cloudinary `c_scale` to 1080 wide + `e_sharpen:40`, or ffmpeg `lanczos` + `unsharp`.
   - Encode at q_90 / crf ≤18.
8. **Timing (user 30.10.: "Poste nur anhand der Statistik", "Es müssen immer zwischen 5–6 Stunden dazwischen liegen"):** see POSTING TIMES.

## POSTING TIMES (user 30.10., based on data – re-check weekly)
- **Standard: 10:00 + 18:00 every day** (since 04.12.2026 slot test; before: 12:00 + 18:00).
  - Metricool best-time (Berlin): peaks at 10, 12 and 18 h on all days; weekdays ~1,050–1,470, weekend ~700–850; after 20 h it drops (21 h ~470–640).
  - Our own 47 posts (median views): 18 h 932 (19 posts, most reliable), 12 h 877 (both 5K breakouts), 10 h only 618, 19 h+ 606.
- Weekends: put the strongest piece at 12:00 (weekend activity 12 h > 18 h).
- **Min. gap between posts: 5–6 h → max 2 posts/day.** Extra content (e.g. an extra carousel) goes to the next free slot on another day, never into a weak hour.
- Re-run getBestTimeToPostByNetwork + our per-slot medians weekly. Report it if 10:00 with strong topics beats 12:00.

## Accounts & IDs
- TikTok: <OUR_TIKTOK_HANDLE> – **PERSONAL account** (confirmed by user screenshot 28.10.; the old "Business account" note was wrong). Started ~03.10.2026. Custom covers via Metricool videoThumbnailUrl DO show on the profile (checked 28.10.). Creator Rewards Program needs 10K followers, 100K views/30 days, 18+, personal account, original videos >1 min.
- Metricool: brandId/blogId `<METRICOOL_BLOG_ID>`, timezone `Europe/Berlin`. **Starter plan since 19.10.2026 (unlimited posts).** User has the Metricool app since ~23.10. but wants no push publishing ("mach gar nix") → always `autoPublish:true`. YouTube not connected in Metricool. User 30.10.: no YouTube Shorts / Instagram cross-posting ("Nein") – TikTok only.
- OpusClip: TikTok post account `<ACCOUNT_ID>`, YouTube `<ACCOUNT_ID>` (PlayHQ; posting only, no search). PRO plan – save credits (no needless submits; user uploads sources himself).
- Cloudinary: cloud `<CLOUDINARY_CLOUD>`, free plan (max upload 100 MB). Only for covers; delete files after use.
- Old scheduled task "TikTok-Autopilot" `<TRIGGER_ID>` (08:58 Berlin) still runs with OLD rules (may add CS posts); update_trigger is rejected. Workaround: daily send_later morning check 09:30 Berlin (07:30Z summer / 08:30Z winter from 25.10.) that replaces its posts (updateScheduledPost) and creates the next send_later. Don't delete triggers without asking (user rejected that once).
- Never connect Google; vidIQ excluded. Whop only free content. Never send the user's email anywhere.
- **FREE TOOLS ONLY (user 29.10.: "Die Sachen sollten immer kostenlos bleiben ohne seltsame Testabos"):** only permanently free tools (open source / free tiers that allow commercial use). No trials, subscriptions or credit-card sign-ups; if a provider pushes a trial or payment data, skip it and tell the user. Watch licenses: non-commercial models (XTTS-v2, F5-TTS, MusicGen, Suno free tier) are NOT allowed for this monetization-aiming account. Full list: FREE TOOLBOX section + `TOOLS.md` in the repo. No CapCut connector exists (checked 30.10.); unofficial CapCut-desktop controllers need the user's PC and Pro features are paid → rebuild CapCut looks with ffmpeg/Cloudinary instead.

## Mix since 26.10. (user): views dropped with Waffles-only → back to CS:GO Cursed Weapons (@lichcs2, project <OPUSCLIP_PROJECT_ID> "1 HOUR OF CURSED WEAPONS IN CS"; used: Door Stuck <CLIP_ID>, Silenced Knife <CLIP_ID> + older copies). Max 1 MW4 post per day, other slot "sinnvoll" (CS cursed etc.). Skip sexual-content clips (Yondu arrow, Pumpoff, She-Grenade, HErection) and cut slurs/sexual remarks. Reserve MW4: keys-yet <CLIP_ID>.

- Asmongold (user wish 27.10.): project <OPUSCLIP_PROJECT_ID> "The Most Controversial Game of 2026" (Hood Warfare). <CLIP_ID> (bot excuse) was REJECTED by user ("der ist scheisse") and replaced on 28.10. 18:00 by MW4 bounty <CLIP_ID> (@MrMarvelTV, cover layout D "WANTED"). Be careful with Asmongold/Hood Warfare clips – user dislikes them. Remaining: <CLIP_ID>/<CLIP_ID> bag secured (long), <CLIP_ID>, <CLIP_ID>, <CLIP_ID> Lay's chips. Heavy profanity in game voice lines → cut sexual words. remove_pauses destroys gameplay clips with little speech (80 s → 8 s) – don't use it on gameplay-heavy clips. CS M4M clip <CLIP_ID> (exported, 33 s, cover idea layout B orange) now reserve.

## Scope change 26.10.2026 (user): "Unser ganzer Account wird sich mit Spielen aller Art befassen"
- Account = games of ALL kinds (not only MW4). MW4 DMZ stays the current running series until new sources come; new games need sources the user uploads (or well-known creators found by me, with clear credit).
- Hashtag scheme generalizes: 1 broad (#gaming or the game's franchise) + 1 adjacent community + 2 niche (game + mode) + 1 topic.
- Creator Search Insights findings 26.10. (content gaps / trends): "mw4 dmz gameplay" 297K (GAP) → use phrase + #dmzgameplay; "best 1v4 clutch" 179K +1000% (gap), "clutch gameplay" 114K (gap); "game mechanics that boost your progress" 10.7M +450%; "mw4 settings"/"setting mw4" +1000%, "fov mw4"; other-game gaps: warhammer 40k dawn of war 4 (168K), battlefield 1 dlss 5 (218K, +1000%), helperbot gameplay, showdown gameplay (376K), Minecraft fights, rust videos, active games, late night gaming. Map name is "Hajin" (not Hyazan).

## Content strategy history (CURRENT rules = FOCUS DECISION + ACCOUNT FORMAT above)
- 23.10.: only MW4 DMZ, Waffles both slots → views plateaued → 26.10. mix with CS/Asmongold → 28.10. focus ~80 % MW4 DMZ (rotating Waffles / SiNister / MrMarvel) + ~20 % other games.
- Never crop 16:9/1:1 videos or cover frames (original format).
- New sources: user uploads to OpusClip and sends a YouTube screenshot for the creator (new sources only from November). Own search: prefer **virality**, **well-known channels**, **high quality** (≥1080p, real gameplay). Creator must be clear for credit, otherwise don't post.

## What the data taught us (up to 22.10.)
- Best: "Stop fighting everything in MW4 DMZ" (stealth vs. fighting) **4,721 views, 98 likes, 18 comments, 14 shares, 16 saves**, two push waves; "#1 MW4 DMZ mistake" 1,498; "STOP! This body…" 880. Plain how-to without debate ("Do this before you loot") only ~370.
- Winning patterns: **polarizing topics** people want to argue about, **"mistake"/"STOP"** hooks that make viewers feel caught, useful tips that get saved.
- Weakness: viewers drop fast – 4K video avg watch 13.9 s of 29.5 s, only 21.8 % full views.
- 2 posts/day do not cannibalize; 4/day did. Midday slot slightly better than 18:00.
- Follow up a viral post quickly with a "Part 2" on the same topic, and ask the user to reply to comments in the first hours.
- Record day 20.10.: 5,601 views; followers 138 (22.10.).

## Hard rules for every post (checklist before scheduling)
1. **Credit** the original creator ALWAYS (`Credit: @handle`). Unclear → don't post.
2. **Retention-first edit** (user rule 23.10.):
   - **Cold open:** the strongest spoken line/payoff goes first (reorder_sections / delete intro phrases like "Now another thing…", "So…").
   - **Short hook in 2 stages:** 0–1.5 s max 4–6 words ("STOP DOING THIS"), 1.5–3.5 s the specific point ("in MW4 DMZ"). Readable in under a second. (16:9 clips: hook goes into the PLAYHQ VIDEO FRAME instead – see below.)
   - **Open loop** mid overlay ("the last part is the trick") only if the clip delivers it.
   - `remove_filler_words` + `remove_pauses` (**0.7 s**, keep the natural speech flow; only cut intro/outro and real filler, no choppy over-cutting).
   - Captions ON, NOT uppercase, keyword highlight (e.g. yellow `#ffd400`) via set_style + set_keyword_highlight.
   - Length **20–30 s** (user rule 24.10.: our data showed 29–30 s clips got ~13–14 s avg watch and the most views, while 18–19 s edits only got 7–9 s avg watch with no better completion; heavy cuts also risk "unoriginal/choppy" signals).
3. **Extreme hooks** (warning / loss / mistake / curiosity), never invented facts or stats; the video must deliver what the hook promises.
4. **SEO**: ONE main search phrase per video (e.g. "MW4 DMZ tips") in hook overlay, TikTok title, first sentence of description, captions; write "MW4" and "Modern Warfare 4 DMZ" and "Call of Duty". Natural sentences, no keyword spam.
5. **Hashtags exactly 5** – see HASHTAGS v3 below. No #fyp/#viral, no unrelated tags.
6. Small verdict "PLAYHQ X/10" overlay near the end (see #11). No emojis in the video (`set_emoji false`). Remove OpusClip auto-hook overlays if present (check overlay list).
7. Description: hook + SEO + "Save this…" + CTA (send to your squad) + credit + hashtags. **First comment = polarizing either/or question** ("Team stealth or team full send?").
8. New-style cover (below). Max 2 posts/day: **12:00 + 18:00 every day** (see POSTING TIMES; replaced 10:00 + 18:00 on 30.10.).
9. **Weekday/weekend split (user rule 24.10.):** audience activity on Sat/Sun is ~40 % lower than Wed/Thu, and all our hits landed Mon/Tue. Put the STRONGEST clips (polarizing, "STOP/mistake/don't buy" hooks) on Mon–Wed; weekends get calmer save-worthy/search tips (traits, keys, how-to). Keep 2 posts on weekends.
10. Comment question also as end overlay ("Money or XP? Comment") and "Comment below 👇" in the description. Overlays max 3–5 words, never two at once, all at the top. Captions NOT uppercase.
11. **Verdict small + short (user rule 26.10.):** overlay box width = text length (no font-size control), so verdict is just "PLAYHQ 9/10" for 1.5 s; end question 2–3 words ("Buy or upgrade?") for ~2 s at the very end. Engagement farming runs mainly via description + first comment.
12. **Scheduling autonomy (user 27.10.: "Plane selbstständig ein"):** prepare AND schedule posts on my own (no waiting for OK), then report clip, hook, cover, text and reasoning in the daily report. (Earlier rule 26.10. "show plan before uploading" is superseded; ask only for unusual decisions, e.g. new creator/game, or anything risky.)
13. **Search gaps:** use TikTok Creator Search Insights (Gaming, content-gap filter; search "DMZ", "MW4", "Modern Warfare 4") – via user screenshots or Claude in Chrome if available. Put gap terms into hook overlay, title, first sentence and as the 5th hashtag, only if the clip truly covers the topic.
14. **Caption SEO always (user rule 26.10.):** description = TikTok search text. Structure: (1) main search phrase exactly as people search it at the very start ("MW4 DMZ gameplay: …", "best … in MW4 DMZ"); (2) 1–2 natural sentences with 2–4 related keywords from Search Insights/web (Modern Warfare 4 DMZ, Call of Duty, Hajin, beginner guide/tips, the specific item/mechanic); (3) comment question; (4) save/share CTA; (5) credit; (6) 5 hashtags. Same phrase in title, hook overlay #2 and spoken/captions where possible. No keyword spam, no unrelated trending terms.
15. Hashtag scheme v2 (26.10., superseded by HASHTAGS v3): caption keywords (game name + what happens) matter more than many hashtags. A/B test #gaming (Mon 26.10.) vs #gamingontiktok (Tue 27.10.) was inconclusive.

## Always (user 28.10.): SEO on every post + video must stay mostly unobstructed (overlays short, small, top only, one at a time; captions not covering the action). First comment via Metricool firstCommentText IS published on TikTok (user confirmed 28.10.). First comment: no extra hashtags (on TikTok, hashtags in comments don't put the video on hashtag pages and look spammy); instead a natural question containing 1–2 search keywords (e.g. "Best MW4 DMZ key you found?").

## PLAYHQ VIDEO FRAME for 16:9 clips (user 29.10.: "unsere Einblendungen müssen weniger Platz einnehmen und nicht zu lange das Bild verdecken" + "nutze den leeren Platz oben und unten für unsere Overlays oder ein einheitliches Hintergrund-Design") – STANDARD for every landscape clip
- No OpusClip text overlays over the gameplay: remove them all (edit_clip remove_text_overlay, check with dryRun). Keep only the captions, with highlight in PlayHQ yellow (set_style highlightColor #FFD400 + set_keyword_highlight true, never the green default).
- The hook goes in the top band and the question in the bottom band, as a static branded frame. Template `templates/video-frame/frame.py` + `jobs/<date>-<name>.json`:
  - Fields: hook_white, hook_gold, kicker, badge, question, sub, video_top 656.
  - Output: 1080×1920 PNG with a transparent window (y 656–1264) and the same look as carousel v3 (black, gold topo, gold edges + yellow corner ticks, CALL OF DUTY · MW4 + DMZ badge, round logo).
  - Push to `brand-assets` → Cloudinary upload from the raw URL with the full SHA as `playhq/frames/<name>`.
- Composite in Cloudinary:
  - Export OpusClip HD (1920×1080) → upload as `playhq/work/<slot>_hd`.
  - Transform (video): `c_scale,w_1080/c_pad,w_1080,h_1920,b_rgb:<ID>/l_playhq:frames:<name>/fl_layer_apply,g_north/q_90/f_mp4` (~10 MB for 22 s).
  - Cover: the same chain plus `so_1` and a `.jpg` extension.
  - Use the derived secure_urls as Metricool media / videoThumbnailUrl.
- QA before the preview:
  - Fetch 3 frames via fetch-media and draw the 9:16 TikTok UI zones: top 0–170; right buttons x≥940, y 980–1660; caption x≤900, y≥1560.
  - Frame text only in y 190–600 and 1320–1500.
  - Send the QA sheet as the preview, then delete the frames from the public repo.
  - Metricool copy must match the derived file (bytes, 1080×1920).
- First use: 29.10. bounty <CLIP_ID> ("4 KILLS = / YOU'RE HUNTED", "HUNTER OR HUNTED?"), moved to 19:15 for the rework (uuid <LONG_ID>).
- OpusClip API limitation (30.10.): `set_style highlightColor` did NOT change the rendered colour on the 30.10. clips <CLIP_ID> / <CLIP_ID>. The keyword colour stayed green, even after toggling highlight off and on and re-exporting. Some clips are yellow already (Waffles project, bounty). If yellow is needed, the user changes it in the OpusClip editor. User said "alles ok" with green for those two. Cloudinary `e_replace_color` does not work on video.
- Overlays in general (also 9:16 clips): few, short (≤1.2 s), small (short text = small box), never over the action. This replaces the 2-stage hook overlay rule for 16:9 clips.

## PLAYHQ FX VIDEO (user 30.10.: "Das sieht schonmal sehr gut aus"; "Alles andere immer vor den relevanten Postings durchführen sofern passend und überprüfen auf Fehler"; sound: "Punkt 1 lassen" = keep the impact + whoosh)
- **When:** before every relevant post with a strong 16:9 clip (STOP/DON'T/mistake hooks, action; mostly Mon–Wed). Calm menu or tip clips keep the static VIDEO FRAME. OpusClip stays first for clipping and captions; FX are the part OpusClip can't do.
- **Template** `templates/video-fx/`:
  - `fx_overlay.html` – animated PlayHQ overlay:
    - hook slams in with blur + gold flash; logo spins in; edges draw from the centre;
    - corner ticks pulse on punches; gold light sweep over the hook every 3 s; embers; progress bar;
    - bottom band runs through states: question → kill counter → red WANTED stamp → question pulsing at the end.
  - `render_fx.py <src> <out> [fx.json]` does the video part:
    - zoom punch 1.14 + shake 0.35 s on each punch;
    - grade: contrast 1.10, saturation 1.16, mild warm balance (v1 made skies purple – avoid), unsharp, 12 % glow, vignette;
    - 30 fps, crf 16; audio loudnorm −14 LUFS plus a self-made low impact + whoosh on the hook.
- **Per clip:**
  - Set `fx.json` = punches (s), kills (s), wanted [start, end] from scene cuts (`ffmpeg select='gt(scene,0.25)'`) + a 1 fps contact sheet of the captions/keywords.
  - Adapt or remove the clip-specific panels (kill counter, WANTED) in the HTML texts for other topics.
- **Production path** (nothing third-party or account-related in the public repo):
  1. `python3 tools/secure.py "<HD export URL>"` → encrypted `src_url`. Sign the upload with Cloudinary sign-upload (public_id `playhq/work/<slot>_fx`).
  2. `python3 templates/video-fx/make_job.py <name> <enc src_url> <signed.json kept OUTSIDE the repo> [fx.json]` → `fx/jobs/<name>.json` (the upload params are encrypted: they contain account metadata incl. the e-mail).
  3. Push → workflow `fx-render` renders on the runner (~15 min incl. setup) and uploads straight to Cloudinary. Tested 30.10.: 1080×1920, 17 MB.
  4. QA: frames via Cloudinary transformations + fetch-media (12-frame sheet with UI zones, grade, panel timing vs. spoken words, ~−14 LUFS). Delete the frames and the job file afterwards, then schedule the derived URL in Metricool.
  - Local test renders (sandbox) need the source via workflow `grab-private` (draft release asset, download with `gh api -H "Accept: application/octet-stream" repos/<owner>/<repo>/releases/assets/<id>`). Deleting release assets is not permitted from here → tell the user to clean up the draft release "grab-private" occasionally.

## REPO SECURITY (user 30.10.: "Es dürfen keine Rückschlüsse auf unsere IDs oder Accounts etc zu sehen sein. Sonst könnte jemand sensibles stehlen"; repo must stay PUBLIC)
- Never commit account data: e-mail, Metricool blog/brand ID, Cloudinary cloud name/API key/signatures, OpusClip account/project IDs, trigger IDs, post UUIDs, signed CDN URLs (OpusClip/Metricool/Cloudinary).
- URLs for the runner workflows (fetch-media, grab-private, fx-render) are encrypted with `tools/secure.py` (RSA-OAEP + AES with `fx/pubkey.pem`). The private key `fx_key_v2.pem` lives only in the draft release "grab-private"; the runners decrypt with `dec`. Clear `fetch/urls.txt`, `grab/request.txt` and `fx/jobs/*` after use. Workflow logs must not print delivery URLs.
- **ALL data on GitHub, including old history, must be anonymized (user 30.10.: "Alle Daten auf GitHub etc müssen anonymisiert sein, auch alte. Das ist ultra wichtig und essentiell").**
  - Done 30.10. on all branches (brand-assets, main, ccr-…): IDs, cloud name, API key, trigger IDs and Metricool/OpusClip media URLs replaced; fetched third-party files (fetch/files incl. a creator clip) removed from history; the user's e-mail in a commit author rewritten to a noreply address.
  - Remaining outside my reach: GitHub may still serve old commits by direct SHA (only GitHub Support or deleting/recreating the repo removes them), old Actions run logs (user can delete them in the Actions tab), and the private draft release "grab-private".
  - Commit only as Claude noreply. Fetched QA frames/stills go into the repo only briefly and are deleted right after.
- All workflows skip force-pushes (`if: github.event_name != 'push' || !github.event.forced`), so a history rewrite no longer triggers music-ai/tts/fx-keys etc. If a rewrite is ever needed: filter-branch, then `--force-with-lease`. Check `fx/pubkey.pem` (sha1 prefix 79344cd59461) still matches the private key in the draft release.
- **Skill backup:** after every skill change run `python3 docs/skill-backup/anonymize.py <SKILL.md> docs/skill-backup/playhq-tiktok-clips.SKILL.md`. It uses generic patterns only, no real values in the script. Check with grep that no ID/e-mail remains, then commit. User: "Speichere regelmäßig deine Skills ab um Verluste zu verhindern" → propose the skill card after every new rule + update the backup.

## Carousel history
- 28.10.: first carousel [PLAYHQ TIP] "5 MW4 DMZ mistakes every beginner makes" (old blurred-screenshot style via Cloudinary transforms) – **2,249 views by 30.10. (97 % FYP), our best recent post** → a "Part 2" carousel ("5 more MW4 DMZ mistakes", verified Waffles tips) was proposed to the user on 30.10.
- 29.10.: [PLAYHQ META] DMZ build carousel (template v3). 10:00 version (9:16, hashtags too narrow) deleted by the user; 11:38 repost (still 9:16 → cut off top/bottom in TikTok) set private by the user; **final 11:52 version: 3:4, uuid <LONG_ID>** (544 views in <1 day), title "[PLAYHQ META] MW4 DMZ loadouts + build codes", cover "UPDATED OCT 2026 / DMZ META / LOADOUTS", tags `#mw4 #mw4dmz #dmz #dmztips #dmzloadout`. User: "Das passt so".
- **Every carousel: `autoAddMusic: true` (user 30.10.: "Bei Karussell immer Metricool anweisen eine gute Musik darunter zu legen").** Music on photo carousels: Metricool only offers autoAddMusic on/off – TikTok picks the sound; no genre/energy control via API (user wish 29.10. "energetische Musik" → not possible).

## META BUILD CAROUSEL – complete procedure (template v3 "digital HUD", approved 29.10.2026)
Use this for every build/loadout/"top X" carousel. Own content → no credit.

### 0. Setup (once per session)
- add_repo owner `PlayHQtv` repo `Claude-Play` access push → clone, `git checkout brand-assets` (work ONLY on this branch, never main). If git complains about tracking: `git config --add remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*' && git fetch && git branch -u origin/brand-assets`. The repo is PUBLIC (see REPO SECURITY). Rendered test videos are gitignored (`templates/meta-carousel/out/video/`).
- Template: `templates/meta-carousel/` (README, render.py, apex_render.py, icons.py, cutout.py, tiktok_overlay.py, assets/, weapons/, data/, out/). Needs python playwright + chromium (preinstalled), PIL, onnxruntime.
- Sandbox network: GitHub and GitHub release downloads work; res.cloudinary.com, api.cloudinary.com, <metricool-cdn>, <opus-cdn>, Actions artifact storage, fandom/wikia, PyPI and raw.githubusercontent via curl are BLOCKED. GitHub search/GraphQL/secrets/release-editing APIs are blocked too (repo-scoped REST works). GitHub Actions run logs can't be fetched (403) → workflows write logs into the repo; `gh run list -R PlayHQtv/Claude-Play` shows run status.

### 1. Weapon images (sharpness matters – TikTok likes high-res)
- The user sends screenshots (attachments) or links. For links: add a line `fetch/files/<name>.png <url or enc:…>` to `fetch/urls.txt`, commit + push to brand-assets → the GitHub Action "fetch-media" downloads it and commits it (~20 s) → `git pull`. Same route for any blocked URL (e.g. Cloudinary AI images, Cloudinary cover checks) – account URLs only encrypted (`tools/secure.py`). Single failed URLs are skipped ("FAILED" in the run), the rest still commit. Clear `fetch/urls.txt` and delete fetched files after use.
- Prefer clean gunsmith/inspect renders ≥1200 px wide on a dark background. Blurry/small sources look soft next to sharp ones → ask the user for a better image (29.10. Kastov: wiki "Kastov_762_Gunsmith_MWII.png" fixed it; tell the user when a render is from an older game or shows the base weapon without attachments). All 28 MW4 gunsmith renders are already cut out in `weapons/mw4/` (see LIST CAROUSEL).
- Cut out: `python3 cutout.py <raw.png> weapons/<name>.png` (ISNet model auto-downloads from GitHub into models/, gitignored). Check the cutout on a dark background.

### 2. Research the builds (ACCURACY RULE – user 29.10.: "Überprüfe die Richtigkeit immer bevor du mir eine Vorschau gibst. Eine fehlerhafte Folie hochzuladen wäre katastrophal")
- NEVER take attachment names from old slides, PDFs or memory (the user-made 29.10. carousel had invented names like "APEX UNDERBARREL", "ZLR REVERB90", "TZL-110 V1").
- Source of truth: codmunity.gg – DMZ: `/best-loadouts/mw4-dmz/long-range` and `/close-range` (pick rates, build codes, "Last Updated"); MP: `/weapon/mw4/<weapon>`. Cross-check names on warzoneloadout.games / wzstats.gg. Record source + date in the data JSON (`source`). If WebFetch is blocked for a site, use the Parallel Search connector (web_search / web_fetch).
- MW4 Apex attachments do NOT use one of the 5 slots (official) → `apex` field = extra gold tile.
- Only claims the data backs: "#1/#2 long range pick" only if the pick-rate order says so; otherwise `rank_label: "BUILD"`, no "Top X", no "BEST" on the cover. Cover kicker "UPDATED <MON YYYY>".

### 3. Data JSON (`data/<YYYY-MM-DD>-<topic>.json`, copy the last one)
- Top level: `game`, `badge` (DMZ), `rank_label`, `cover{kicker,big,small,swipe}`, `cta{white,gold,sub,follow_sub}`, `source`, `notes`.
- `weapons[]` in slide order: `rank, image, short, title_white, title_gold, class, class_note ("DMZ Loadout"), tagline, brightness (1.1–1.45), build_code, apex?, attachments[{type,label,name}]` (max 5).
- Names UPPERCASE, spelled exactly as the source. Icon types: barrel, muzzle, optic, underbarrel, reargrip, stock, magazine, drum (drum mags), ammo, apex, laser, comb – a new type → add it to icons.py (gold HUD line style) and run `python3 icons.py`.

### 4. Render
- `python3 render.py data/<file>.json` → `out/<file>/01_cover.jpg … NN_cta.jpg` at **1080×1440 (3:4)** – the format TikTok actually shows for photo posts (9:16 gets cropped). Rendered at 2× and downsampled, light unsharp, JPEG q95 without chroma subsampling (~550 KB each).
- TikTok-safe layout built into the template: header row (CALL OF DUTY · MW4 + DMZ badge, logo 96 px at right:170) at y≈120–170 below the search bar/tabs; titles max 850 px wide (clear of the "2/6" counter); grid/hdr/cards/rows end at x≈935 (right button column starts x≈940 from y≈1100); all content ends by y≈1260 (first-comment bubble y≈1320+); no footer on weapon slides.
- Design v3 (keep it, don't restyle): black background with gold topo lines, warm glow and diagonal gold streaks, thin gold corner brackets; weapon title in Anton with grunge texture (white word + gold word, one line ≤10 chars else two lines, auto-fit); spaced Rajdhani tagline; "BUILD #n"; weapon on a gold glow/floor line; "ATTACHMENTS" HUD bar with BUILD CODE; 2×3 HUD tiles (angled corners, scanlines, yellow tick, index 01–05, glowing gold line icon in a grid box); 6th tile gold "SAVE THIS BUILD" (or the gold APEX tile).
- Cover: kicker, big gold + white title, 2×2 weapon cards, swipe line. CTA: two-line question, numbered rows with weapon images, logo + clean "FOLLOW <OUR_TIKTOK_HANDLE>" (no grunge on small text – it becomes unreadable).
- User REJECTED: glass/glassmorphism look, cut-out real part photos as icons, simple filled icons ("billig"), the game-icons.net set, gold-statue duotone parts. Cloudinary AI images cost 9 of 50 monthly credits each (premium model) – only with the user's OK.

### 5. Verify BEFORE showing anything
1. `python3 tiktok_overlay.py out/<name>` → `_qa/*.jpg` + `_qa/sheet.jpg` with the TikTok UI zones in red (measured from the user's screenshot 29.10.). Read the sheet and full-size slides: no text/weapon/tile inside a red zone, no overlaps, no clipping, long names (≤16 chars one line, longer ones wrap).
2. Independent verifier agent (general-purpose, foreground): it re-fetches the sources itself (or gets the verified values), compares every name/slot/build code/rank/claim character by character with the slides, checks the `_qa` versions for UI collisions and gives a PASS/FAIL verdict. Fix everything and re-check.
3. Commit + push template/data/out to brand-assets.

### 6. Preview for the user
- Artifact page with the slides embedded as data URIs (the artifact CSP blocks external images), horizontal swipe track, 720×960 previews; optionally send one `_qa` slide so the user sees the safe zones. Say what was verified and with which source.

### 7. Publish (only after the user's OK; never overwrite a user-made post without an explicit OK)
- Cloudinary upload-asset per slide from `https://raw.githubusercontent.com/PlayHQtv/Claude-Play/<full commit SHA>/templates/meta-carousel/out/<name>/NN_x.jpg` (use the SHA, not the branch name, to avoid a stale cache), public_id `playhq/carousel/<date-topic>/NN_x`. Byte sizes must match the local files.
- Metricool create/updateScheduledPost at a POSTING TIMES slot (12:00 or 18:00): media = the secure_urls in slide order; tiktokData `{title:"[PLAYHQ META] …", autoAddMusic:true, photoCoverIndex:0, privacyOption:"PUBLIC_TO_EVERYONE"}`, autoPublish true.
- Caption: "[PLAYHQ META] MW4 DMZ loadouts …" (search phrase first), weapons in slide order, build code + save CTA, question. **Hashtags: `#mw4 #mw4dmz #dmz #dmztips #dmzloadout`** (NOT #mw4builds/#codmeta/#mw4meta – too narrow). First comment: question with keywords ("Which MW4 DMZ build is your main: 1, 2, 3 or 4?").
- Check: upload 2 of the returned <metricool-cdn> URLs back to Cloudinary `playhq/tmp/…` → the etag must equal the originals (Metricool stores byte-identical copies), then delete the tmp assets.

### LIST CAROUSEL variant: "EVERY APEX IN MW4" (30.10., uuid <LONG_ID>, Sat 31.10. 12:00)
- Template: `apex_render.py` + `data/2026-10-30-mw4-every-apex.json` (items: n, weapon, apex, cls, level, effect, image). Slides: cover, 7 list slides × 4 HUD cards (image, `NN/28 WEAPON · CLASS`, gold apex name, `MAX LVL`, 1-line effect), CTA ("WHICH APEX IS THE BEST?" + SAVE THIS + follow). Reusable for any "every X" list. Hashtags `#mw4 #mw4dmz #dmz #dmztips #mw4apex`.
- **Data source for MW4 weapons and Apex (official):** callofduty.com blog "Ready for Launch: All MW4 Operators, Weapons, Equipment…" (19.10.2026). It gives exactly 28 Apex at launch (one per weapon; launchers and the knife have none) and Levels = weapon levels to max = Apex unlock. Extracted copy: `data/2026-10-30-apex-official-source.json`. Check the patch notes for renames (29.10.: none; beta-only event Apex "will return soon").
  - Official spellings: Signal Inferno, SANG Breach, GS Magna, Mojave Lawless, Mosin Harpoon, WZ.55 Striga Rampage, KG-7 Drillcharge.
  - Axion: the official blog says "Axion Clearcut"; the Steam copy and 3rd parties say "Axion Reaver" → the slide says "Clearcut (aka Axion Reaver)" until the user checks in game.
- Spelling / existence check: `data/mw4-weapons-reference.md` (wiki navbox, user screenshots 30.10.).
- **High-res MW4 weapon renders (free):** Call of Duty Wiki "<Weapon> Gunsmith MW4.png"; some Apex renders exist as "<Apex> Apex Gunsmith MW4.png" (Han X20, Rezi Enforcer, Krait Commando).
  - Fandom pages and api.php are blocked for curl/GitHub, but the Parallel Search web_fetch can read api.php (e.g. `list=search&srnamespace=6&srsearch=Gunsmith MW4`).
  - Image URL = `https://static.wikia.nocookie.net/callofduty/images/{md5[0]}/{md5[0:2]}/{File_Name_with_underscores}/revision/latest` (md5 of the filename) → fetch-media.
  - Files are WebP despite .png.
  - All 28 base renders are cut out with ISNet in `weapons/mw4/` (w_*.png, a_*.png). The Krait Commando Apex cutout failed, so the base Krait is used. The Striga cutout was cleaned manually.
- Showcase VIDEO variant (`apex_video.py`, 2.5D turn + light sweep + gold wipe) was tested 30.10. User: "Vergiss es" → don't offer it again unless asked.

## NARRATED VIDEO route – PARKED (user 29.10.: "Merke dir für später mal diese Route mit Pixabay, Voice usw. Wir brauchen es jetzt noch nicht") – only use when the user asks
Turns carousel slides (or other stills) into a 9:16 video with a free AI voice, uppercase captions and quiet background music. Videos >60 s count for Creator Rewards. Never post without the user's OK. (Slides are now 3:4 → pad/extend to 9:16 for video and keep captions out of the right button column.)
1. **Voice (Kokoro, Apache-2.0, free):** GitHub Action `tts` (`.github/workflows/tts.yml`). Write `tts/jobs/<job>.json` = `{"voice":"am_michael","speed":1.08,"lang":"en-us","segments":[{"id":"<slide file name>","text":"..."}]}` → commit + push to brand-assets → ~1 min later `tts/out/<job>/<id>.wav` → `git pull`. (PyPI is blocked in the sandbox, so TTS runs on GitHub.) Script = only verified facts; write numbers/names the way they should be spoken ("sixty round drum", "Gauge 12 Mono"). Example job: `tts/jobs/2026-10-29-dmz4.json` (64 s for 6 slides).
2. **Video:** per slide duration = wav length + 0.45 s; ffmpeg zoompan slow zoom (1 → 1.035, 30 fps, from a 2× upscaled still), concat. Captions as ASS: Rajdhani Bold 78, yellow `&H0000D4FF`, black outline 5, 3-word chunks timed proportionally to characters, **UPPERCASE** (user 29.10.), `\pos(540,y)`; libass `fontsdir` = template assets/fonts; x264 crf 17, faststart.
3. **Music:** my procedural synth beat was rejected ("klingt Scheisse") – don't use it. Use **Pixabay Music** (free, commercial use OK, no attribution). Pixabay blocks automated downloads (also from GitHub Actions) → the user downloads the MP3 and attaches it. Approved test track: Paul Yudin "Action" (pixabay <ID>, 2:34, -11 LUFS), start at 6 s to skip the quiet intro. Mix: music volume 0.13, `sidechaincompress` ducking under the voice (threshold 0.03, ratio 5, attack 20, release 400), fade in 0.8 s / out 2.5 s, final `loudnorm I=-14:TP=-1.5:LRA=11`. Some Pixabay tracks are Content-ID registered → user checks the track page. I can't listen to audio myself – the user judges music.
4. **AI music (Suno-like, free):** ACE-Step 1.5 (MIT) via GitHub Action `music-ai` (`music/jobs/<job>.json` = `{"caption","duration","bpm","count"}` → `music/out/<job>/*.flac`, logs in `music/logs/`), CPU runner, installed with the official `uv sync`, `thinking=False`, turbo model. **Works (29.10.):** 2 × 70 s "dark energetic phonk trap" tracks in ~14 min, -14/-16 LUFS. User hasn't judged them yet. Stable Audio Open Small is an alternative (free under $1M revenue, needs a free Hugging Face account).
5. **Own voice later (free, commercial OK):** Chatterbox (Resemble AI, MIT) or OpenVoice v2 (MIT) – need PyTorch → run via GitHub Actions. Only the user's own voice or with explicit consent. Captions from real speech: faster-whisper.

## FREE TOOLBOX (user 29.10.: "Füge die anderen zu deiner Datenbank hinzu") – details in `TOOLS.md` in the repo (branch brand-assets)
All open source or free without account/trial. Set up a tool only when a task needs it or the user asks; heavy ones run as GitHub Actions (PyTorch is not available in the sandbox).
- **In use:** ISNet cutout, Playwright + ffmpeg, Kokoro TTS, ACE-Step music, fetch-media, PlayHQ video frame (Playwright + Cloudinary overlay), PlayHQ FX video (fx-render workflow).
- **Priority (user 30.10.: "Nutze die Tools nur wenn Opus es nicht schafft"):** OpusClip first; GitHub tools only when OpusClip can't (FX, captions colour, upscaling <1080p, sound check). Candidates in TOOLS.md: karaoke-subs, RIFE, Video2X, earshot (later).
- **Ready to set up when useful:**
  - **Demucs** (MIT): split voice / game sound / music → remove copyrighted music from source clips (fewer mutes), cleaner creator voice.
  - **faster-whisper / WhisperX** (MIT/BSD): word-accurate captions from real speech in PlayHQ style, independent of OpusClip.
  - **Real-ESRGAN** (BSD-3): AI upscaling of blurry weapon renders / stills to 1080p+ (quality rule 7).
  - **auto-editor** (Unlicense): gentle silence/idle cutting – alternative to OpusClip remove_pauses, which breaks gameplay clips.
- **Noted only:** PySceneDetect (BSD-3, finds scene changes/action moments) – user 29.10.: "nur im Gedächtnis behalten, da wir dafür schon OpusClip haben".
- **Later:** Chatterbox / OpenVoice v2 (own voice), Remotion (animated templates, free for individuals/teams ≤3), Piper (fast TTS incl. German).
- **MCP connector:** Parallel Search (free, no login; web_search / web_fetch) – connected 29.10., use for research when WebFetch is blocked. Registry check 30.10.: no other useful free connector (TikTok for Business/AdWhispr/Adspirer = paid ads, Supermetrics paid, vidIQ excluded, no CapCut).
- **Free in-app data the user can screenshot:** TikTok Studio (retention curve, search terms) and Creator Search Insights (content gaps).
- **Avoid:** non-commercial models (XTTS-v2, F5-TTS, MusicGen, Suno free tier); paid/trial tools (ElevenLabs, JsonCut beyond its free quota – checked 29.10., proprietary freemium with token limit, we do the same with ffmpeg; Semrush, TinyFish, Orshot, Riverside, Tella); vidIQ; anything needing a Google account; unofficial TikTok scrapers (account risk); downloaders for other people's videos without permission.

## PlayHQ logo (29.10.): Design "B – Play-Button" (middle draft from 13.10., artifact "PlayHQ Logo-Entwürfe"): black circle, dashed yellow ring, yellow play triangle, "PLAY" white + "HQ" yellow (Russo One). Stored permanently in Cloudinary as `playhq/brand/logo` = 1024×1024 transparent PNG (DON'T delete, not a tmp asset). Master copy in GitHub repo PlayHQtv/Claude-Play, branch `brand-assets`, file `brand/playhq-logo.png` (re-upload from raw URL if ever lost). Any size works, no `r_max` needed (corners transparent), e.g. `l_playhq:brand:logo/c_scale,w_140/fl_layer_apply,g_north_east,x_50,y_270` (keep inside safe zone y≥260) or big on carousel outro slides. Carousel slides (3:4): round logo 96 px at right:170, top 118 (left of the TikTok counter).

## OWN CONTENT rule (user 29.10.): content PlayHQ made itself (e.g. the "[PLAYHQ META]" build carousels) needs NO credit. The credit rule applies only to clips/material from other creators.

## User-made posts (29.10.)
- The user (or another session of his) also creates posts himself in Metricool (e.g. the first META carousel uuid <LONG_ID>). Never overwrite posts I didn't create; ask first. Before planning a day, check getScheduledPosts for user-made posts and plan around them. The user also deletes/privates posts on TikTok himself when something is wrong.
- Plan as of 30.10.:
  - Fri 30.10.: 10:00 "Pay to win?" (posted); 18:00 SiNister "Fight or skip?" (uuid <LONG_ID>).
  - Sat 31.10.: 12:00 Every Apex carousel (uuid <LONG_ID>); 18:00 Waffles bank upgrade (<CLIP_ID>, uuid <LONG_ID>).
  - Sun 01.11.: 12:00 Waffles survival kits (copy <CLIP_ID>, uuid <LONG_ID>); 18:00 open.

## Compilations – CANCELLED (user 28.10.: "das Video ist scheisse, streiche die Idee")
- Tested a Cloudinary fl_splice compilation "3 MW4 DMZ survival tips" from 3 creators → rejected. Don't build multi-clip compilations again unless the user asks. The 3 edited segment clips (<CLIP_ID>, <CLIP_ID>, <CLIP_ID>) are too short to post alone.

## 9:16 format (user 28.10.) – ON HOLD (OpusClip auto-reframe only; the PLAYHQ VIDEO FRAME above is the approved way to deliver 16:9 clips as 9:16): user said "Lasse das erstmal …, das werde ich dann selbst mal prüfen" → keep the current formats, no 9:16 re-submits until the user says otherwise.
- Tips with menus/UI text stay 16:9 (readable). Action/fun sources (from November) may be submitted in 9:16 with OpusClip auto-reframe (aspect is fixed at submit, costs credits).
- RULE: before using any 9:16/reframed clip ALWAYS check that the subject is centered and nothing important is cut off (kill feed, minimap, text, the action itself). I can't view frames myself → check OpusClip layout info in describe_clip and send the user the preview link to confirm; if in doubt, keep 16:9.

## HASHTAGS v3 (user 28.10.: "Pass auf die richtigen Hashtags auf! Zu breit ist nicht gut") – overrides scheme v2 and the series tags
- NO broad tags anymore: no #gaming, #gamingontiktok, #gamingtips, #funnygaming, #callofduty (too broad). Series is shown via "[PLAYHQ TIP]/[PLAYHQ FUN]/[PLAYHQ META]" in title/description instead.
- But not too narrow either (user 29.10.: "viel zu eng"): always include the mode tags. 5 tags = game + game-mode combo + mode + mode-tips + specific topic. MW4 DMZ default: `#mw4 #mw4dmz #dmz #dmztips #<topic>` (topic e.g. #dmzbounty, #dmzkeys, #dmzbeginner, #mw4blueprints, #dmzexfil, #dmzpvp, #dmzloadout, #dmzstash, #mw4apex). Other games the same way, e.g. CS: `#cs2 #counterstrike #csgo #cursedweapons #cs2funny`.

## GOAL (user 28.10.): ~50,000 views in ~2 weeks (28.10.–11.11.2026) ≈ 3,600/day (baseline ~900–1,500/day)
- Needs 1–3 breakouts (5–20K). Use only the strongest clips (highest hook scores first: MrMarvel <CLIP_ID> "10 things to do first", bounty "lobby hunts you", SiNister "when to fight a squad"), one polarizing STOP/mistake/DON'T hook per day, immediate "Part 2" within 1–2 days when a post passes ~1,500 views in 24 h, more carousels (they work). User: pin first comment + reply in the first hour. No re-uploads of old videos, max 2 posts/day (POSTING TIMES).
- Daily report must include goal tracker: views since 28.10. (sum TKEV02), remaining, on/off pace. 28.10. = 2,722, 29.10. = 926 (Metricool, updated 30.10.) → 3,648 total; clearly behind pace.

## FOCUS DECISION (user 28.10.: "dann machen wir es so vorerst"; no new sources until November)
- ~80 % MW4 DMZ, ~20 % other games (CS cursed, Asmongold …). Per week of 14 posts: ~11 MW4 (tips, carousels, PvP/action-type tips in the evening) + ~3 FUN from other games. After ~30 posts rank clip types by completion rate.
- MW4 inventory in OpusClip (unused, 30.10.):
  - MrMarvelTV <OPUSCLIP_PROJECT_ID>: <CLIP_ID> "10 things to do first" (score 99, hook 9; intro teaser only), <CLIP_ID> AI threat level/escalation, <CLIP_ID> extraction ambushes + Fulton, <CLIP_ID> 13 POIs ranked by threat (calls map "Hazan" – say Hajin in text), <CLIP_ID> 3D printer backpack, <CLIP_ID> progression lvl 2–70, <CLIP_ID> operator trait trees, <CLIP_ID> 3 ways to play, <CLIP_ID> operator prestige, <CLIP_ID> stealth + FOB, <CLIP_ID>/<CLIP_ID>/<CLIP_ID> (weaker). Used: bounty <CLIP_ID> (29.10.), gunsmith pay-to-win <CLIP_ID> (30.10.). MrMarvel clips are landscape 16:9 → use the PLAYHQ VIDEO FRAME (or FX).
  - SiNisterFPS <OPUSCLIP_PROJECT_ID>: <CLIP_ID> solo looting mistake (87), <CLIP_ID> when to fight a squad (position/ammo/armor/escape – good follow-up to the fight post), <CLIP_ID>/<CLIP_ID> spawn locations, <CLIP_ID> PvPvE awareness, <CLIP_ID> audio cues, <CLIP_ID>/CBPM191IKU secure-slot backpack, <CLIP_ID> free loadouts, <CLIP_ID> 3D printer, <CLIP_ID> loot early, <CLIP_ID>, <CLIP_ID>, <CLIP_ID>. Used: <CLIP_ID> → copy <CLIP_ID>. Reserve edited: <CLIP_ID> "stop fighting the AI". (Some are pre-launch info – check facts.) OpusClip previews of this project have burned-in captions → crop cover stills.
  - Waffles <OPUSCLIP_PROJECT_ID> (clips have uppercase yellow captions built in): left <CLIP_ID>, <CLIP_ID>, <CLIP_ID>/<CLIP_ID>, <CLIP_ID> (cancel dynamic ops + zoom map), <CLIP_ID>, <CLIP_ID>, <CLIP_ID>, <CLIP_ID>, <CLIP_ID>. Used 30.10.: bank <CLIP_ID>, survival kits <CLIP_ID> → <CLIP_ID>. Skip <CLIP_ID> Sky Heist (the promised tip is cut off).
  - No MW4 DMZ fun/clutch sources (reload-fails project already posted 08.10.; weapon inspect project weak; LegoUnlocked cancelled by user).
- Rotate creators daily (Waffles / SiNister / MrMarvel) so clips don't feel repetitive.

## ACCOUNT FORMAT (user 28.10.: "Tipps und Tricks zu Spielen + ein bisschen Spaßvideos") – two fixed series, every post belongs to one
- **PLAYHQ TIP** (main, 12:00 daily): tips & tricks/mechanics/mistakes for a game (MW4 DMZ now). Title/description start: "[PLAYHQ TIP] <Game>: <tip>". Cover label: "PLAYHQ TIP · <GAME>". End overlay "PLAYHQ 9/10" + question.
- **PLAYHQ FUN** (18:00 daily): funny/cursed/streamer moments (CS cursed weapons, Asmongold …). Title/description start: "[PLAYHQ FUN] <Game>: <story>". Cover label: "PLAYHQ FUN · <GAME>". End "PLAYHQ x/10" + "Rate it 1-10?".
- **PLAYHQ META**: build/loadout/list carousels (procedures above).
- Hashtags: see HASHTAGS v3.
- Same structure every time so TikTok recognizes the account by format, not by game. Ratio ~2/3 tips, 1/3 fun is also fine if tips perform better.

## TikTok's own creator guidance (user screenshots 28.10., keep in mind for every post)
**More views:** (1) Hook in the first 3 s – exciting moment, cliffhanger question or punchy title (TikTok example: not "My gameplay" but "[PENTAKILL] How I beat the enemy team 1 vs 5!"). (2) Pleasant to watch/listen: stable, well-lit picture, clean noise-free audio; face cam, simple subtitles or background music make it more dynamic. (3) Real added value – don't just post raw gameplay snippets: add useful insights, stories or a personal view; solve problems (explain mechanics, tutorials), share knowledge (meta, news), tell stories (comebacks, challenges).
**More followers:** (1) Stick to ONE niche and post regularly – same game OR one content type (e.g. tutorials), so TikTok can recommend to likely followers. Examples TikTok gives: funny Fortnite fail compilations, CS:GO highlight montages. (2) Interact: answer comments quickly, ask questions in videos, make content from viewer suggestions.
→ Implications: keep a recognizable PlayHQ format across games (hook + PlayHQ verdict/rating + question = "PlayHQ rates it"), prefer clips with face cam + clean audio, always add our own view (verdict, insight), make "reply to comment" videos when good comments come in, user should answer comments in the first hours.

## TikTok handbook learnings (marketingexamined.com/blog/tiktok-handbook, user 28.10.)
- Watch time/completion is king (a 2M video had 95 % completion) → one tip per video must stay short; long only if fast-paced with story.
- Hook = first 1.5 s (aesthetic, sound, drama, humor, shock); show the payoff visual in second 1 AND on the cover.
- Headlines like ad copy for a "micro view": data, reason, test, hint, experience, question, straight talk, problem→solution.
- Native on-screen text supports the story; study viral niche videos and copy their text style.
- Trending sounds should amplify value, not replace it; relevant trending hashtags can reach Discover.
- Engagement: reply to and PIN best comments, make "reply to comment" videos, comment-driven loops (answer hidden in comments) increase replays.
- Formats that work: numbered SERIES (Part 1/2/3 → profile visits), reactions, quick tips, reviews, news, duets/stitches on viral videos, single recurring voice/personality.
- Test 2–3 weeks, then scale the winning format. Avoid salesy CTAs and copying content without making it native (always add our own framing).
→ Ideas to apply: numbered "PLAYHQ TIP #n" series, "Part 2" follow-ups to winners, pin first comment (user), reply-to-comment videos.

## Eklipse gaming-algorithm notes (blog.eklipse.gg tiktok-algorithm-gaming-creators, user 28.10.; vendor source)
- Seed test: 200–500 accounts in the first 1–3 h; completion rate is the top signal (~30–40 % completion → wider push to 2–10K); then likes, shares/saves, comments.
- Game name in hashtags AND first caption line so TikTok puts the clip into the right game interest pool. 3–6 hashtags (game + moment type, e.g. #clutch); #fyp/#viral useless.
- Gameplay clips: cut straight to the moment, no lobby/menu/setup; clutches start ~3 s before the first fight; open with action in motion, one text hook or a reaction; 15–30 s (max 45). Keep the kill feed / outcome readable for non-players.
- Post consistently (5–7/week minimum, no bursts+gaps). Avoid repetitive low-effort clips. (Our own times: POSTING TIMES.)
- If completion stays <25 % → fix length/hook; reach stuck at seed → hook or mid-clip retention problem.
→ Our check: menu-heavy Waffles clips break the "no menus" rule → prefer in-game action frames in second 1.

## Eklipse "grow gaming TikTok to 100K" (user 28.10.; vendor source, partly unsourced claims)
- Stay in ONE game ~90 days; add a 2nd game only after 10K followers and max 20 % of posts (switching games makes TikTok relearn + followers disengage). → conflicts with "all games"; discussed with user.
- At ~30 posts rank clip types by COMPLETION rate (not views) and drop the weak types (example: clutches 35 % vs montages 12 % → clutch-only 800→8.2K in 6 weeks). Video <20 % completion = diagnostic.
- Reply to every comment within the first hour, ask follow-up questions.
- At 10K: duets/stitches with 20–100K creators of the same game. Trending sounds mainly later (50K+), only if energy fits.
- Cadence: 0–10K 1 post/day (we do 2 – fine, but quality > quantity); 10–50K 1–2/day.
- Benchmarks: 10K in 45–90 days with daily posts in one niche; 100K in 6–12 months.

## Cover SAFE ZONE (checked on profile grid 28.10.): custom covers DO show (personal account works). Profile grid crops ~3:4 and the view counter covers the bottom of the tile → ALL text must sit between y≈260 and y≈1350 of the 1920 canvas (labels at y_280, main text y_390–620, frame below at g_north y_720–760). Never put text at y>1350 (Door Stuck "AS A GUN?" and Knife "KNIFE?!" were hidden behind the counter). For 3:4 carousel covers the grid shows the whole image; keep text above ~1260 (view counter).

## Cover VARIETY rule (user 26.10.): every cover must look different – rotate layouts, never the same layout twice in a row; vary colors/positions/fonts per post. Layouts:
- **A "Classic"** (below): red label top, yellow line 1 + white line 2 above the frame, frame center.
- **B "Bottom punch"**: frame at top (`c_scale,w_1000/bo_8px_solid_white/fl_layer_apply,g_north,y_250`), black label with yellow text at y_150, big black-on-yellow box line 1 tilted `a_-4` at y_1280, white stroke line 2 at y_1460 (used 26.10. CS Door Stuck).
- **C "Center band"**: blue label `b_rgb:1e90ff` at y_290, line 1 white on a black band (`b_black`, text padded with spaces) at y_410, line 2 yellow stroke at y_560, frame center y_120.
- **D "Big word"**: one huge word (Arial 200+, e.g. "STOP", "WHAT?!") in yellow tilted a_5 overlapping the top of the frame, small white subline.
- **E "PlayHQ frame"** (29.10.): the video-frame composite still (`so_<sec>` at a payoff moment) – used automatically for 16:9 clips with the PLAYHQ VIDEO FRAME.
- Also vary label color (red/black/yellow/blue rgb:1e90ff), border color and brightness. Square (1:1) frames: scale w_900–1000 so the text doesn't overlap.
- OpusClip previews can contain burned-in captions (SiNister project): crop them away with `c_crop,g_north,h_300,w_720` on BOTH the background and the layer (else the blurred background still shows the caption).

## Cover – approved style (20.10.2026)
Full 16:9 frame uncropped in the middle, blurred version of the same frame as background, hook text in the safe zone (TikTok profile grid crops ~3:4 center; UI on right/bottom). On the FYP TikTok shows the video, not the cover.
1. Upload the ORIGINAL clip HD export (no captions) as video (720p preview only as a last resort, then upscale): public_id `playhq/tmp/<YYYYMMDD>-slotX`.
2. Upload a still as image: file `https://res.cloudinary.com/<CLOUDINARY_CLOUD>/video/upload/so_<SEK>/f_jpg/q_auto:best/v<version>/playhq/tmp/<YYYYMMDD>-slotX.jpg` → public_id `playhq/tmp/<YYYYMMDD>-slotX-still`. SEK = the scene the video is about.
3. `transform-asset` (image) on the still:
   `c_fill,h_1920,w_1080/e_blur:1500/e_brightness:-45/l_playhq:tmp:<YYYYMMDD>-slotX-still/c_scale,w_1040/e_sharpen:80/bo_6px_solid_rgb:ffd400/fl_layer_apply,g_center,y_130/b_rgb:e10600,co_white,l_text:Arial_70_bold:%20MW4%20DMZ%20/fl_layer_apply,g_north,y_320/bo_10px_solid_black,co_rgb:ffd400,l_text:Arial_118_bold_stroke:<LINE1>/fl_layer_apply,g_north,y_430/bo_10px_solid_black,co_white,l_text:Arial_118_bold_stroke:<LINE2>/fl_layer_apply,g_north,y_575/f_jpg/q_auto`
   - LINE1/LINE2 = video hook, ≤ ~13 chars each, caps. Result width must be 1080 (else font 105). Red label can say "MW4 DMZ PART 2" etc.
   - Encoding: space `%20`, `?` `%253F`, `#` `%2523`, `,` `%252C`, `/` `%252F`, `'` `%27`, `·` `%C2%B7`; avoid `+`. Custom Google font names fail in Cloudinary text layers ("Unknown text style") – use Arial.
4. **Check the cover visually** (fetch the eager URL via the GitHub fetch-media workflow – URL encrypted – then Read it, then delete the fetched file). Metricool `videoThumbnailUrl` = eager secure_url; after Metricool stored it, delete both Cloudinary assets (`delete-asset` needs its params wrapped in a `request` object).
- Always take stills from the OpusClip HD export (quality rule). 20–35 s HD exports are 17–48 MB, fine for Cloudinary (100 MB limit). If an export is >100 MB, upload with `async: true` or trim it. Cloudinary sometimes reports "partial download" for a fresh OpusClip export → retry with `async: true` (works). Only fall back to the 720p preview if nothing else works, and then upscale the still to 1080 wide (rule 7).
- Fallback if Cloudinary fails for any reason: `videoCoverMilliseconds: 1000` and mention it in the report.

## Posting pipeline
0. **ALWAYS first: full data check (user rule 24.10.: "Beachte immer sämtliche Daten bevor du etwas postest. Du sollst von selbst immer besser werden").** Pull TKPO02/05/06/07/08/09/10/11/13/15/16/21 for all posts + TKEV02/07 + getBestTimeToPostByNetwork. Compare: which topic, hook type, length, weekday and slot got the best avg watch time, full-watch rate, shares and FYP/search share. Derive what to change for THIS post (topic choice, hook wording, length, slot) and note learnings in "What the data taught us". Report the key takeaway briefly to the user.
1. OpusClip: list_clips → describe_clip (transcript: clean? creator clear? strongest line? `aspect` landscape → PLAYHQ VIDEO FRAME or FX) → duplicate_clip ("(Copy)" = used).
2. edit_clip: delete_phrase for intros/outros (adjacent phrases in one delete), reorder if needed, remove_filler_words, remove_pauses, set_captions true, set_emoji false, style/highlight; then overlays (2-stage hook / mid open loop / verdict – for 16:9 clips none, the frame carries the text). If an edit says "dropped stale overlay sections", re-check overlays with dryRun and re-add.
3. export_clip hd → poll until ready (wait ~35–45 s with a bash timeout loop). Make sure the export is newer than the last edit.
4. Cover. 5. Run the checklist + PRE-PUBLISH GATE. 6. Metricool createScheduledPost at 12:00 or 18:00 (tiktok, Europe/Berlin, tiktokData.title required, PUBLIC_TO_EVERYONE, autoPublish true). To change: updateScheduledPost with full content (id changes, uuid stays). Media can be reused via its <metricool-cdn> URL. To publish "now", set publicationDate ~2–3 min in the future. Publishing takes a few minutes (PUBLISHING → AWAITING_CONFIRMATION → PUBLISHED) – normal.

## Analytics
- Posts: TKPO02 time (**UTC** → +1 h winter from 25.10. / +2 h summer for Berlin), TKPO05 text, TKPO06 duration, TKPO07 views, TKPO08 likes, TKPO09 comments, TKPO10 shares. Values come in requested order. Metricool refreshes ~daily and lags (a post showed 291 while TikTok had 4,087).
- **Insight metrics work since 23.10.** (also retroactively): TKPO11 reach, TKPO13 full-watch rate, TKPO15 avg watch (s), TKPO16 For-You share, TKPO21 search share. Metricool refreshes ~daily, so same-day posts appear the next day.
- Learnings 30.10.: "5 mistakes" carousel 2,249 views (best recent post); META carousel 544 in <1 day; first framed video (bounty) 382 views overnight with 11 s of 21 s avg watch (52 %, good). Followers 156.
- Learnings 29.10.: carousel "5 mistakes" 623 views/<1 day (95 % FYP) > Keys video 411; "What happens when you die" grew 568→724; "Don't buy this gun" 1,207; traits 1,107.
- Learnings 28.10.: MW4 beats CS clearly: Mon "Don't buy this gun" 1,171 (12 s/20 s = 60 %) & Tue "You died" 568 (13 s/31 s) vs CS "Door Stuck" 424 and "Silenced Knife" 245 → CS fun underperforms; supports 80/20 focus. OpusClip sometimes adds its own auto-hook overlay to copies (e.g. "DMZ Blueprints May Skip the Grind") → always check the overlay list and remove it. Skipped: <CLIP_ID> "10 things" is only an intro teaser (no payoff, mentions early access) and <CLIP_ID> duplicates the posted "STOP this body" topic.
- Learnings 27.10.: "Don't buy this gun" (Mon 10:00, small verdict, DON'T hook, 20 s) = 1,067 views in <1 day, avg watch 12 s (60 % – best ratio so far), 99 % FYP. CS "Door Stuck" (Mon 18:00, 30 s) 412 views after ~14 h, avg 14 s, 6 comments ("Rate it 1-10" drives comments). New posts start ~100 % FYP; search share builds over days. Sunday posts kept growing (traits 436→720).
- OpusClip gotcha: never run two edit_clip calls on the same clip in parallel / right after each other with other calls in between – one edit got silently lost (timeline_before reset). Always check timeline_before/after and overlay list; export only after the last edit returned.
- Learnings 26.10.: Waffles tip clips land at ~440–570 views in the first days (weekend ≈ weekday), but keep growing via search (25–42 % search share; "Free legendary" 780→1,124, knife 420→568 within 3 days) → evergreen SEO value. Breakouts (5.1K, 1.6K, 1.1K, 0.9K) all had "STOP / mistake / lose your loot" hooks + polarizing topic → keep 1 such hook per day in the 12:00 slot Mon–Wed.
- Learnings 24.10.: weekends ~40 % less audience activity; hits came Mon/Tue; 29–30 s clips beat 18–19 s edits on avg watch and views; info topics get 30–45 % of views via search.
- Learnings 13.10. (early CS phase): "Cursed Weapon of the Day" series and crazy-weapon CS clips worked best then; GTA 6 news and streamer humor were weak; 4 posts/day cannibalized.
- Account: TKEV02 views, TKEV07 followers, TKEV08 new followers, TKEV09 profile views.

## Known limits
- No connector for TikTok organic stats/Studio or YouTube search (except vidIQ, excluded); Claude in Chrome (user's Chrome open with extension) is the way. TikTok/YouTube pages can't be fetched directly.
- OpusClip: no music, no custom cover, no background/frame design, no visual effects, aspect ratio fixed after submit; TikTok links not supported. Text overlays are always a white box with black text (only text/position/timing editable). Highlight colour via API unreliable (see VIDEO FRAME). OpusClip schedule_publish / create_post_task need manual approval in the OpusClip app → use Metricool.
- The sandbox can't download from Cloudinary/Metricool/OpusClip CDN/PyPI/most websites → use the GitHub workflows (fetch-media, grab-private, fx-render, tts, music-ai) or upload the URL straight into Cloudinary. AI upscaling (EDSR via OpenCV 5) doesn't work here; no torch locally.
- No sound choice via API (personal account, but Metricool/OpusClip can't set sounds). Metricool "autoAddMusic" only for photo posts (TikTok picks the sound). User declined manual in-app sound posting (28.10.).
- Can't edit published TikToks, reply to comments, pin, delete or make posts private – the user does that in the app. No TikTok Stories, no auto-following, no Promote data.
- Can't put this chat into a claude.ai Project or save skills myself (only propose the card; the user saves it).
- Metricool TikTok error 401 "did not authorize the scope" = reconnect TikTok in Metricool with publish permission.
- Metricool checkout requires a tax ID field (private persons: Steuer-ID).
- No external links in descriptions. Copyright: reposting is risky; safe sources are CC-BY, creators who allow clipping, own content. TikTok in-app game challenges must be joined in the app.

## SEO CAPTIONS v2 = STANDARD (user 24.11.2026: "Gut, kannst du so machen") – REPLACES the SHORT CAPTIONS rule below for every post
Reason (data 24.11.): reach comes from TikTok SEARCH (Oris 10.8k/96 % search, PPSh 12.1k/86 %, Osprey 6.3k/97 %, all with long keyword captions). Since the short captions (11.11.) search share and views fell (Axion 420/48 %, Sniper 361/36 %, Cronen Squall 235/20 %). Season-1 hype ending + GTA 6 launch also play a role.
Caption = ~350–500 characters, natural English, no keyword spam. TikTok shows only line 1 in the feed, so it still looks short:
1. Main search term exactly as people search it + 1 emoji ("Best Oden build MW4 🔥").
2. 1–2 sentences with related keywords: weapon/topic name again, "Modern Warfare 4", mode (multiplayer / Warzone / DMZ), the #1 build code, 2–3 attachment or Apex names, patch context ("after the Nov 19 buff"). Rankings: 1️⃣ 2️⃣ 3️⃣ with one short reason each. Only facts that are on the verified slides.
3. "Which <X> class do you run? Comment 1, 2 or 3 👇 Save this for your next match & send it to your squad!"
4. Line break + exactly 5 hashtags.
firstCommentText stays ONE short question. TikTok title = search term. Spell check + lint with `python3 templates/meta-carousel/qa.py --caption "<text>"`.

### WARZONE TARGETING on build posts (weekly reach change 29.11.2026 – TEST ENDED 13.12.2026: FAILED -> roll back proposed, see docs/reach-log.md)
- Verdict 13.12.: Warzone-targeted builds day-3 median ~460 (CSG-35 ~620, Axion 458, Warlord 241) vs MP-only builds 22.–29.11. 533 (-14 %, target was +20 %); search share ~51 % vs 46 % (only this part passed). Proposed to the user: new build posts go back to "Best <gun> build MW4" (title + caption line 1) + MP tags; Warzone wording only when the post IS a Warzone post (e.g. "Warzone meta right now", 909 views / 47 % search). Applies after the user's OK in the main chat; scheduled posts unchanged.
- A build post whose VERIFIED slides contain a Warzone build targets Warzone search too: TikTok title "Best <gun> build MW4 + Warzone: 3 loadouts + codes", caption line 1 "Best <gun> build MW4 + Warzone 🔥", hashtags `#mw4 #<gun> #mw4loadout #warzoneloadout #warzone`.
- No Warzone build on the slides -> keep "Best <gun> build MW4" + MP tags (never promise Warzone content the post doesn't have).
- Reason: Warzone-targeted builds (VEL 46, ISO Nightshade, Mosin) ~1,085 views at day 3 vs MP-only builds ~545; CSI "meta warzone mw4" 1.03M. Measured 06.12./13.12.: keep if day-3 median ≥ +20 % and search share ≥ MP-only median, else roll back.
- `qa.py --caption` now also fails on: not exactly 5 hashtags, broad tags (#callofduty, #fyp, #gaming …), duplicate tags, caption body outside 250–650 characters.

### SEARCH-PHRASE-FIRST TITLES for non-build posts (weekly reach change 06.12.2026 – TEST until 20.12., see docs/reach-log.md)
- Every explainer / reference / settings / ranking post: caption line 1 AND TikTok title START with the exact phrase people type in TikTok search (docs/trends/), e.g. "Best MW4 settings", "MW4 snipers", "MW4 maps", "MW4 unlock guide". Never start with "<topic> explained", "Every … in one post" or a hook; extra words come after the phrase ("Best MW4 settings: controller, KBM + PC").
- Reason (data 06.12.): "Best perks MW4" 37 % and "How to level up weapons fast in MW4" 67 % search share vs "MW4 prestige explained" 3 % and "MW4 tips and tricks" 3 %; explainers win via For You, but their search tail is missing.
- Build posts keep the WARZONE TARGETING test wording (two tests, two post types, no overlap).
- Measured 13.12./20.12.: search share + views at day 3 and day 7 of the changed posts (unlock guide 07.12., settings 08.12., snipers 09.12., maps 10.12.) vs earlier explainers at the same age (tips 3 %, prestige 3 %, best AR 24 %, perks 37 %, weapon XP 67 %). Keep if median search share at day 7 ≥ 25 % with day-3 views not below the explainer median; else roll back.

## Automatic checks added 13.12.2026 (weekly run, both tested)
- qa.py ORPHAN WORD: warns when a text block (font ≤ 48 px, ≥ 4 words, no inline children) ends with ONE word on its last line (verifier findings 11.12. Type 73 slide 4 + 12.12. weapon unlocks). Fix = reword or rebalance; QA must stay 0/0. Tested: synthetic orphan -> flagged, balanced / heading / one-line -> not flagged; published Oden build post -> 0 hits.
- bin/prep.sh BLOCKED SOURCE: stops when the data JSON mentions a Never-list source from templates/meta-carousel/source_blocklist.txt (boosting/currency shops, leak sites; u7buy was cited in the Reece post 10.12., unplayed.gg flagged 06.12.). Tested: Reece data -> blocked, M4 data -> pass.

- Verifier prompt rule (repeated 11.12. Specialist + 12.12. X01): every absolute word on slides/caption (every, all, full, complete, always, never, only) must be quoted from the source; otherwise reword ("rewards include").

### PROPOSED reach change 13.12.2026 (needs the user's OK in the main chat – NOT active yet)
- SLOT BY TRAFFIC TYPE: the For-You explainer / reference post of a day (big evergreen term) goes to the 10:00 slot, the search build/loadout post to 18:00. Data: 10:00 median 1,219 / 802 vs 18:00 663 / 508 (last two weeks); explainers at 10:00 median ~1,230 (8 posts: tips, prestige, DMZ PvE, settings, camos, Deathstalker, War on Christmas, Reece) vs at 18:00 ~514 (unlock guide, Apex, snipers, maps, Juggernaut, reWASD, ranked); builds are less slot-sensitive (10:00 1,219 vs 18:00 ~850). Measure 14.–27.12. (see docs/reach-log.md 13.12.).

## Automatic check added 06.12.2026 – uniform weapon images
- bin/prep.sh runs `uniform_check.py <data.json>` and stops with "NOT UNIFORM" when: a tile grid with weapon images mixes opaque (grey gunsmith) images with cut-outs; a contain-fit weapon cut-out fills < 75 % of its tile (canvas made for another tile aspect → tiny gun); weapon cut-outs in one grid differ in fill by > 0.15; or the cover gun is not a transparent cut-out while the tiles use cut-outs. Emblem/camo grids are not flagged. Tested 06.12.: the pre-fix sniper data (05.12.) fails with 4 errors, all current data files pass.

## REACH OPTIMIZATION – CONTINUOUS (user 24.11.2026: "Verbessere dich auch kontinuierlich selbstständig was die Reichweiten Optimierung angeht")
- Weekly scheduled task "Reichweiten-Optimierung" (Sunday evening) + a quick check in every autopilot run.
- Data: getAnalyticsDataByMetrics TKPO02/05/07/08/10/16/20/21 for the last 28 days. Compare views at the same post age where possible (search posts keep growing for weeks).
- Log every finding + every rule change with date and numbers in docs/reach-log.md (anonymized, no IDs).
- Allowed WITHOUT asking: topic choice (which weapons/terms), caption wording/length, hashtags, first-comment wording, TikTok title, posting time within 10:00–19:00, mix of formats. Change ONE variable per week (clean test), keep a change only if the numbers support it, otherwise roll back.
- NOT without the user: design/layout, glass style, new games (GTA/Minecraft paused), more than 2 posts/day, security/GitHub rules, quality rules, deleting/privating posts.
- Every change goes into this file + the autopilot prompt, and the user gets a short German report.

## GLITCHES / CHEATS / TOOLS ALLOWED (user 24.11.2026: "Zuschauer sind mündig und können selbst entscheiden ob sie Cheats, glitches etc verwenden wollen") – overrides older "legit only / no glitches" rules
- Glitches, exploits, official cheat codes and third-party input tools (e.g. reWASD) are allowed topics when searched.
- Facts verified like everything else (does it still work in the current patch?) + one neutral line on the official risk (Activision Security and Enforcement Policy / Ricochet, patched or not) so viewers decide themselves.
- No links, no selling/advertising of paid hack software (aimbots, wallhacks) – TikTok removes those posts.
- LIMIT (user 24.11.2026: "Außer es gefährdet unseren eigenen Account"): skip any glitch/cheat/tool topic that could put OUR TikTok account at risk (removal, strike, reach ban). Before such a post check the current TikTok Community Guidelines; in doubt = no post. Never show hack menus/aimbot/wallhack footage, never instructions to get or install hack software, never anything that looks like an ad for it. Safe framing: "Is X banned in MW4?", "Does X still work after the patch?", factual explainers with the official risk line.

## LANGUAGE: English only (user 24.11.2026: "Keine spanischen posts") – no Spanish or other language posts, even for high-volume non-English search terms.

## EARLY WARNING – REACT AT ONCE (user 24.11.2026: "Die Optimierung sollte immer zeitnah sein wenn du merkst irgendwas stimmt nicht basierend auf unseren früheren Ergebnissen")
- Every autopilot run appends one line per post of the last 14 days to docs/reach-snapshots.csv: date,post_date,slot,topic,age_days,views,search_share,foryou_share (topic words only, no IDs/URLs). This gives views at the SAME AGE for fair comparisons.
- Alarm if: a post is below 50 % of the median of earlier posts at the same age, OR search share of the last 3 posts is below 50 % while earlier build posts had 80 %+, OR 2 posts in a row are the worst at their age, OR a post has ~0 views after 6 h (possible block/private/upload problem).
- On alarm, the SAME run: find the likely cause (topic demand, caption, title, hashtags, slot, duplicate competing with our own older post, TikTok status of the post), fix it in the posts that are still scheduled and in the rules (only the changes allowed under REACH OPTIMIZATION), log it in docs/reach-log.md, and tell the user in the report at the top. Design or other limited things: propose to the user right away instead of waiting for Sunday.

## OFFICIAL WALLPAPER BACKGROUND = STANDARD for every new MW4 carousel (user 25.11.2026: "Sieht ganz gut aus" on the example)
- Copy the "wallpaper" block from data/example-mw4-wallpaper.json into every new MW4 data file (img wp_bp_s1_city.jpg, bright .6, sat .9, top 30, bottom 55, edge .03); QA must still be 0/0 and the verifier must check the background (no person, no stray slivers, no clash with the weapon).
- Source: the official "MW4 wallpapers" link of the Call of Duty account leads to the Activision Press downloads (MW4 Primary_KA_S1, Battle-Pass_KA_S1, MW4 Brand Guidelines). Use the UNBRANDED files only, never mirrored or recoloured.
- render.wallpaper_html via "wallpaper": {img, bright, sat, top, bottom, edge} in the data JSON (example data/example-mw4-wallpaper.json, crop wp_bp_s1_city.jpg = Battle Pass key art left part WITHOUT the operator). Thin frame streak lines are removed automatically on wallpaper posts.
- Rules: no person/face from the key art on the slides (crop it away), fade top + bottom so all text keeps contrast (QA 0/0), nothing that collides with the weapon render, no stray slivers at the edges.
- MW4 brand palette (guidelines): Gold #FFD000, Gunmetal #2A2A2A, White; never mix gold and green in one composition.

## SLOT TEST 10:00 (user 25.11.2026: "Ja") – 26.11.–02.12.2026
- Daily slots during the test: 10:00 + 18:00 (Berlin). EVALUATED 04.12.2026 (docs/reach-log.md): 10:00 won (day 1 median 475 vs 374 = +27 %, day 3 median 884 vs 506 = +75 %, For You share day 1 75 % vs 62 %; confounded with SEO v2) -> FROM 04.12.2026 THE DAILY SLOTS ARE 10:00 + 18:00 BERLIN (12:00 no longer used). Re-check in the weekly run.
- Allowed posting window for autonomous time changes is now 10:00–19:00.

## LAUNCH DAYS = NEVER MISS (user 26.11.2026: "Unser erster season 1 Post war ja extrem gut. So etwas dürfen wir dann keinesfalls verpassen")
- Benchmark: "[PLAYHQ NEWS] MW4 Season 1: everything new" (06.11.2026, data/2026-11-06-mw4-season-1.json): 19.6K views, 87 % For You, 236 likes, 106 shares – our best post. Big official launches go to the For You feed, unlike normal news.
- Every new Season, Season Reloaded and other big official launch (MW4 + Warzone) gets an "everything new" carousel in exactly that format on launch day: cover "EVERYTHING NEW" + framed official key art + 4 highlight chips + "SWIPE FOR ALL OF IT ›", one slide per area (maps, guns, modes, buffs/nerfs, DMZ, Warzone), CTA. Facts only from the official blog/patch notes, images only official media.
- Time: first slot after the official launch, at the latest 3 h after launch. It has priority over every other post (move the other post).
- About 7 days before an expected launch, create a dedicated watcher scheduled task (checks the official blog every 2 h, prepares the draft, builds + schedules the moment the blog is out, state file docs/launch-watch.md, disables itself after launch). Season 1 Reloaded: watcher "Season 1 Reloaded Wächter" active from 26.11.2026 (expected launch 03.12. 07:00 Berlin, slot 03.12. 10:00).
- The daily autopilot must NOT schedule a normal post in a reserved launch slot (Season 1 Reloaded: 03.12. 10:00).

## SELF-IMPROVEMENT IN ALL AREAS (user 24.11.2026: "Erweitere auch deine Quellen selbstständig. Du musst immer besser werden in allen Bereichen")
- RUN REPORT FILE (user 12.12.2026): every scheduled run (News-Radar and the weekly optimization) also saves its German report to docs/reports/YYYY-MM-DD-radar.md or -weekly.md. Rules are in docs/reports/README.md: no IDs, URLs or account names, at most about 40 lines, committed with the last commit, keep the newest 30 files.
- SOURCES: docs/sources/mw4.md (+ gta6.md) is a living list. Every run adds useful new sources as candidates; the weekly task promotes (3 correct uses) or drops (1 clear error) them. Official first, leaks never.
- TRENDS: when the user sends Creator Search Insights screenshots, save them as docs/trends/<date>.md with status per term (posted / new / never).
- QUALITY: the weekly task also reviews the week's verifier findings, QA errors, user complaints and incidents and turns every repeated mistake into a rule or an automatic check (qa.py / prep.sh) so it cannot happen again.
- PROCESS: note faster or safer ways of working in this file. Same limits as REACH OPTIMIZATION (no design, new games, security or quality-rule loosening without the user).

## (SUPERSEDED 24.11. by SEO CAPTIONS v2) SHORT CAPTIONS (user 11.11.2026: "Das ist immer viel zu viel Text unter unserem Content" + "SEO ist ja trotzdem wichtig" + "Generell sollte es so sein") – applies to EVERY post (carousel, video, GTA, MW4) and OVERRIDES every older caption rule in this file
Caption = max 3 lines, about 150 characters before the hashtags:
1. SEO line: search term + short hook + 1 emoji (e.g. "Best MW4 settings – controller, graphics & audio 🎮")
2. ONE short teaser/CTA line that naturally carries a SECOND search keyword (e.g. "Modern Warfare 4 controller + audio setup 👉 Save it!")
3. exactly 5 hashtags
SEO stays strong without long text: search term in TikTok title, caption line 1, line 2 (second keyword), hashtags, cover + slide header (TikTok reads on-image text). No fact lists, build codes, sources or "comment below" in the caption (facts + source line are on the slides). firstCommentText = ONE short question (max ~70 characters). Spell check with `python3 templates/meta-carousel/qa.py --caption "<text>"`.

## GTA DESIGN v4 = STANDARD (user 11.11.2026: "Neuer Standard")
- gta3_render.py renders v4 by default (data/example-gta6-launch-checklist-v4.json): the approved v3 layout (full-width uncropped shot, big gradient number, title, text, GTA colours) plus glass text card with gradient light edge, header as dark glass pill, location label on the shot ("● PORT GELLHORN"), number overlapping shot + card. Cover + CTA unchanged.
- Location labels come from LOC in gta3_render.py (verified against the official Rockstar screenshot names). New images: add their official location to LOC, never guess.
- "style": "v3" only renders the old look. The demo layouts hero / pop / char ("title behind subject", pop-out, character slide) were REJECTED (user 09.11.: "Das alte Layout sieht besser aus").

## Vision tools (CPU) – only when they clearly help (user 09.11.: "Nutze sämtliche Tools nur wenn es Vorteile bringt")
- `templates/meta-carousel/vision.py` + `bin/models.sh` (models from public GitHub releases into /tmp/models, never committed): SAM (`V.sam` + `V.largest`) for vehicles/objects, Depth Anything V2 (`V.depth`).
- BiRefNet full (hair-level cut-outs) needs ~10 GB RAM: put asset names (already in the private draft release) into `grab/vision.txt` → workflow vision-hq uploads `m_<name>.png` masks. Clear vision.txt afterwards.
- Use them only for cleaner official cut-outs inside the normal layout, never to change the layout.

## Extra QA (since 09.11.2026, all automatic in bin/prep.sh)
- Legibility: WCAG contrast of every text element against what is really behind it; fix "low contrast" warnings.
- Spell check of all slide text (game terms in templates/meta-carousel/qa_words.txt – add new names there, never ignore real typos).
- Visual duplicate check `dupcheck.py <data.json>`: finds re-used screenshots (even re-graded/cropped); never re-use the same cover hero image.
- Face check (YuNet): text must never cover a face of the artwork.
- Not adopted (no real benefit): AI upscaling, extra OCR engines, automatic palettes / LUT looks, 3D/animation libraries for static carousels.

## Automatic checks added 29.11.2026 (weekly quality review – repeated mistakes)
- qa.py: ERROR when _build/<slide>.html is newer than the slide jpg (another render overwrote it -> re-run the full bin/prep.sh).
- bin/prep.sh: stops when the data JSON references an image listed in templates/meta-carousel/img_blocklist.txt (baked-in logos: mv_*, gfx_x01). Add new bad images there instead of only writing a note.
- qa.py --caption: hashtag/length lint (see WARZONE TARGETING).

## Scheduled tasks (as of 11.11.2026)
- "MW4 + GTA 6 News-Radar" daily 07:45 Berlin (autopilot, fills 12:00 + 18:00 for 3 days).
- "GTA 6 Launch-Check 17.11." and "GTA 6 Launch-Check 18.11. abends" (launch posts 18.11. 18:00, 19.11. 00:00 + 18:00).
- "Caption-Test: kurz vs. lang" DISABLED 24.11. (superseded by the data check of 24.11. and the weekly task below).
- "Reichweiten-Optimierung" every Sunday 20:37 Berlin: weekly analysis, one rule change per week, log in docs/reach-log.md, updates the autopilot prompt.
- Full current rule copy: docs/skill-backup/playhq-tiktok-clips.SKILL.md in the repo (anonymized).
## GTA DESIGN v4.1 = STANDARD (user 15.11.2026: "Neues Design für die GTA Posts allgemein übernehmen. Achte trotzdem auf SEO")
- gta3_render.py default. Example: data/2026-11-18-gta6-release-time.json + data/2026-11-19-gta6-out-now.json.
- Cover: ORIGINAL GTA VI logo (+ Rockstar logo if "rstar") stays ("Behalte das Original Logo bei") + small glass tile "UNOFFICIAL FAN GUIDE" next to it (automatic).
- Inner slides: facts as glass tiles with gradient edge, body 40px, card line; CTA ends with "Unofficial fan guide · not affiliated with Rockstar Games".
- TikTok safe zones (tiktok_overlay.py ZONES) are respected by the template: no text right of x=940 below y=1100, no text below y=1320 on the left. QA must show 0 "under TikTok UI" warnings – check the overlay sheet (python3 tiktok_overlay.py /tmp/out_<tag>) before upload. "OCR reads ..." on gradient/neon text are known false positives (check visually).
- Every cover needs a cut-out that was NOT a cover hero before (dupcheck). Clean character cut-outs: full BiRefNet via grab/vision.txt (workflow vision-hq), never the ISNet result for busy art.
- SEO unchanged: search term on cover title + header pill + caption line 1 + TikTok title + first comment.
- Risk rules: official media only, no leaks/rumours, no story spoilers, money guides only legit (no glitches/duplication), source line on every slide.

## MW4: cut-outs ONLY on the LAST slide (CTA) for now (user 15.11.2026: "Die Freistellung nur auf der letzten Folie verwenden bisweilen")
- Approved example 15.11.: data/example-mw4-cutouts.json, CTA = `cta.cutout {img:"cut_redeye.png", right:70, top:1000, w:520, fade:62, bright:1.25, rim:1}` (gold rim light, bottom area, left of the TikTok buttons).
- Cover and inner slides: NO cut-outs until the user says otherwise (cover keeps its normal bleed/hero layout).
- Never cover text, keep it out of the right-hand TikTok buttons, not the same operator as in the last 3 posts. Layouts stay as approved.

## CHANGE BARS for improvements (user 16.11.2026: "Übernehme das für die Zukunft bei Verbesserungen damit es schnell klar ersichtlich ist" + "fügst du die Waffen in klein jeweils mit ein")
- Every patch / buff / nerf / update carousel with % values (s1_render.py "settings" rows): set `"bars": true` on the slide (higher = better, e.g. damage range) or `"bars": "lower"` (lower = better, e.g. flinch, recoil). Example: data/2026-11-16-mw4-update-nov13-buffs.json.
- Flat bar under each row (no 3D): grey = old value, gold = change that helps the player, red = change that hurts, dashed = removed part. Same scale on one slide. Rows without a % (e.g. "MIN 22 → 24") get no bar; with two values ("+22% / +34%") the bar shows the first one.
- With bars on, every row with a weapon gets its small official weapon render (gold edge glow) next to the name, auto-matched from weapons/mw4/w_*.png. Missing weapon render -> add it via the encrypted grab first (official image only); class/mode rows stay without an icon.

## QA without false readings (user 17.11.2026: "Die Fehllesungen müssen behoben werden")
- qa.py OCR now reads a CLEAN glyph render (same page, same fonts/line breaks/grunge masks, but all text pure black on white, no photos/gradients/glows/shadows) instead of the coloured slide. Several clean variants per line (thinned, un-condensed for Anton) – passes if any reading matches. Neon script lettering is not OCR'd.
- New check "text hidden or covered": glyph pixels that do not change the real slide when the text is hidden (= something lies on top of the text or it has no contrast).
- Contrast check ignores the gradient box of background-clip:text (gold @PLAYHQTV / gold titles were false "low contrast").
- Grunge-cut check runs on the clean render (the gold gradient's dark band made false "mask cuts letter" warnings).
- Goal: 0 warnings. Any remaining warning is now a REAL problem -> fix it, never ignore it.

## SEARCH FIRST (user 17.11.2026 after the view drop: "Warum brechen unsere Clickzahlen so stark ein" -> "Ja")
- Data 02.–16.11.: build/search posts 1.2k–10.8k views with 84–97% from TikTok search; news/info carousels (patch notes, camos, rewards, SBMM, DMZ map, GTA 60 FPS) only 370–660 views (search 18–48%). Exception: one huge news (Season 1 launch 19.5k).
- BOTH daily slots = search topics (CSI terms in docs/trends/, newest file first; weapon builds, settings, "best X", rankings). News carousels only for BIG official news (new season, launch, delay) – medium news goes into a search post as one slide or is skipped.
- GTA from launch: only searched topics (fastest cars, legit money, map locations, settings PS5/Xbox, best weapons, editions/prices). No pure news carousels.
- Every report names the search term + its CSI volume for each slot.

## CUT-OUTS: NEVER CROPPED, NEVER PHOTO CROPS (user 18.11.2026: "Was ist dass denn für ein Scheiss freigestelltes Bild?" + "Dieser Fehler darf nie passieren")
- Released 18.11. 18:00 with cut_jl.png (screenshot crop of Jason & Lucia: purple colour cast, head/hair and body cut flat) – must never happen again.
- Cover/CTA cut-outs ONLY from official ARTWORK (illustrated key art: e.g. cut_boss, cut_suit, cut_duo, cut_jeep, cut_boat, cut_map) as COMPLETE figures. Never from game screenshots/trailer frames.
- qa.py makes it a hard ERROR (exit 1 = post must not go out): cut-out with opaque top edge (cropped) or strong blue/purple colour cast. cut_jl.png and cut_lucia.png are banned.
- Before scheduling ALWAYS look at the cover at full size yourself (not only the sheet) and judge the cut-out like the user would.

## NO UPDATED COPIES OF STRONG POSTS (user 18.11.2026: "Ja setze um")
- 17.11. "Oris UPDATED" got 298 views / 29% search while our old Oris post (04.11., 8.2k views, 94% search) still ranks for "oris build mw4" – we compete with ourselves. Same with "Warzone loadout part 2" vs part 1 (3.2k).
- Before any UPDATED / part-2 post: check the old post's views (getAnalyticsDataByMetrics TKPO07 + TKPO21). If the old post has >= 2,000 views or >= 70% search share -> NO update/part 2; pick a NEW search term instead.
- UPDATED only for old posts that flopped (< 2,000 views) or when the old info is now wrong (then the new post must say what changed).
- Max 2 posts per day (12:00 + 18:00); extra posts only for big events (launch, new season).

## RESCUE PLAN (user 19.11.2026: "Wir müssen den Account retten und die Aufrufe steigern")
Analysis 19.11. (50 posts, Metricool): "Best <gun> build MW4" posts = 4k–11k views, 85–97 % search (PPSh 11.3k, Oris 9.4k, Kastov 5.8k, Cronen 5.5k, Han 4.5k, best SMG 4.1k). News/patch/movement/SBMM/camos/DMZ-map/GTA-news = 300–650 views. Avg watch time builds 14–19 s vs. new posts 4–9 s.
- EVERY DAY at least 1 build/loadout post (user: "Das mit dem 1 build oder loadout Post passt mir so"): a gun/setup without its own post yet (MW4 MP, Warzone, new season guns), CSI build terms first. Cover = big gun + "BEST … BUILD", little text.
- GTA PAUSED (user 19.11. 18:18: "Stelle derweil auf CoD um und den Cheat Post eben später"): CoD only (MW4 MP, Warzone, DMZ builds/loadouts/settings) until the user says otherwise. GTA cheats + money posts are Metricool drafts (dated 30.12., draft=true) - re-schedule only when the user asks. When GTA returns: search topics only, max 1/day, CSI list docs/trends/2026-11-19-gta6.md.
- No niche topics (SBMM, camos, graphics, movement explainers).
- Minecraft PAUSED (user 19.11.: "Minecraft kannst du derweil aus der Planung streichen"); armor post kept as Metricool draft.
- Still: max 2 posts/day, no UPDATED copies of strong posts, QA 0/0, verifier, official/primary sources.

## NO ROCKSTAR LOGO (user 19.11.2026: "Mach beim nächsten GTA Post das Rockstar Logo raus!")
- Never show the Rockstar Games R* logo on any slide. gta3_render.py ignores "rstar" (hard-disabled). Only the GTA VI logo + UNOFFICIAL FAN GUIDE tile stay. Text mentions ("via Rockstar North", "NOT AFFILIATED WITH ROCKSTAR GAMES") are fine.

## OFFICIAL SOURCES ONLY (user 18.11.2026: "Suche immer nach offiziellen Quellen, Wikis etc")
- Facts for every post come from official sources: publisher/developer sites and patch notes (minecraft.net, rockstargames.com, callofduty.com), the official game wikis (minecraft.wiki etc.). Use WebSearch with allowed_domains for them; fan sites/SEO blogs only as hints, never as the source. The verifier checks against official sources too.

## MINECRAFT TEMPLATE (user 18.11.2026: "Ich werde dann auch Minecraft anfangen. Erstelle schonmal eine Vorlage nach den Regeln aber in dem Stil von Minecraft")
- Renderer templates/meta-carousel/mc_render.py, example data/example-minecraft-template.json (cover with list GUI + splash text, tip slides with big pixel numbers + dark panel + item-slot facts, CTA with green SAVE THIS button + disclaimer). Fonts: Pixelify Sans + Press Start 2P (OFL, digits always in Press Start 2P for legibility).
- Minecraft Usage Guidelines: NO Minecraft logo (the word MINECRAFT only as plain text), NO official marketing/packaging artwork, NO Mojang characters drawn by us. Backgrounds = own gameplay screenshots (user) or own pixel art (mc_art.py -> _build/mc/scene_*.png). Disclaimer on every CTA: "NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT."
- All other rules apply (search first, short caption, QA 0/0, verifier, safe zones, 2 posts/day). Minecraft PAUSED since 19.11. (see RESCUE PLAN) - do not schedule Minecraft until the user restarts it.
- PREMIUM LOOK (user 18.11.: "Die Optik muss schon besser sein und hochwertiger"): the flat pixel-art backgrounds are retired. Use own 3D voxel scenes: `mc_scene.py data/<scenes>.json` renders three.js scenes (mc_scene.html, SwiftShader, ~25 s each) to _build/mc/<name>.png. Themes meadow/desert/copper/fortress/cave/nether/frost; heroes = own extruded 16x16 pixel armor items (helmet/chest/legs/boots, tiers leather/gold/copper/chain/iron/diamond/netherite) with glow; params cam/look/shift/lights/seed/exposure. Ranked layout in mc_render.py when data has "ranks": tier badge S–F + RANK #n OF 7 + name, segmented stat bars (value in Press Start 2P), dark glass panel at top 868, verdict line. Example: data/2026-11-20-minecraft-armor-tier-list.json + data/mc-armor-scenes.json. Check each scene at full size (holes in terrain show as light boxes → change seed).

## TIME RULE = STANDARD (user 04.12.2026: "Zeit sparen sollte eine feste Regel sein")
- EFFICIENCY = FIXED RULE (user 05.12.2026: "Generell muss alles super effizient laufen und Nutzung einsparen ohne Qualität einzubüßen"): minimise tool calls/searches/agent runs/renders, keep every quality gate; one verifier run per post (or per batch of posts), re-checks only of fixed points via the same agent; reuse cached canvases; batch uploads/scheduling/byte checks/cleanup.
- Small fixes: re-render ONLY the affected slides (`ONLY=03,15 python3 s1_render.py data/X.json /tmp/out_<tag>`), then QA only those slides (copy them to a temp dir, `python3 qa.py <dir>`). Full prep.sh run only for new posts or layout changes that touch every slide.
- Batch all known fixes (own review + verifier) into ONE re-render instead of one run per finding.
- Long runs go to the background; work on other steps (sources, captions, verifier) in parallel. Quality rules stay unchanged.

## HASHTAGS = STANDARD (user 04.12.2026: themed hashtags for max reach; TikTok allows MAX 5 per post)
- Exactly 5 hashtags, never more: 1 game tag (#mw4 / #warzone / #gta6) + 4 exact topic tags people search (e.g. #mw4prestige #mw4camos #isonightshade #mw4loadout). Use the user's search-insight terms when they fit.
- No broad filler (#callofduty #fyp #gaming). Lint: qa.py --caption "<caption>" must print caption OK.
- Full rule set of 03.-04.12. (build slides, user clips complete, Cloudinary pitfalls, wiki asset API, 3D check, codex slides) proposed to the saved skill 04.12.

## UNIFORMITY = STANDARD (user 05.12.2026: "Bei so etwas bitte immer an Einheitlichkeit denken")
- Every grid/list of items (weapons, Apex, perks, maps, operators) must look uniform: same background treatment, same scale, same position, same frame fill. Never mix screenshots with different background colours in one grid.
- Weapons/items from menu screenshots: cut them out (rembg, session "isnet-general-use", pip install "rembg[cpu]"), trim, and place each on an identical transparent canvas matching the tile aspect (e.g. 1028x400 for 437x170 tiles), scaled to the same fill (88 % width / 80 % height), then render with fit "ct gl" (contain + gold edge glow).
- Where no item-specific image exists, use the official transparent render (weapons/mw4/w_*.png) on the same canvas – never a scene/promo photo next to studio images.
- Check uniformity on the overview sheet before QA; the verifier checks it too.
- The same applies ACROSS the whole post (user 05.12.: "Kein einheitliches Bilderformat wie zuvor ??"): every weapon image on cover, banners, grids and build slides is a transparent cut-out (no grey studio/gunsmith backgrounds next to cut-outs). Build the canvas for EACH tile shape (wide 1-col tile e.g. 1780x380, 2-col tile e.g. 1028x560) so the gun fills the frame the same way; never reuse a canvas made for another tile aspect (guns end up tiny). Same-height rule: guns in one grid share the same height fill.
- WEAPON-ONLY BANNERS FLOAT (user 06.12.: "Nicht freigestellt beim Typ 73 ... damit es wie bei den anderen einheitlich ist"): a tile that shows only a weapon (no name/sub) gets "bare": true in the codex block = no dark glass card behind it, so the cut-out floats on the wallpaper exactly like on cover and build slides. Glass cards only for tiles with text.
- Verifier prompt must explicitly ask: "Are all weapon images the same treatment (cut-out, size, fill) across ALL slides?"

## DESIGN RE-CHECK BEFORE EVERY SLOT (user 09.12.2026: "Der letzte Post war richtig schlecht optisch umgesetzt" + "Prüfe alles und arbeite nach. Mache keine Fehler. Sowas darf einfach nicht passieren")
- Incident: the War on Christmas post (built 06.12., published 09.12.) went out with an operator as a hard photo crop (twice), tiny weapons in 140 px banners, an almost empty emblem strip and a tiny operator in a wide banner. It was built before the bare/uniform-canvas rules and was never re-checked against them.
- Before every slot the PUBLISHED-TO-BE media is checked, not the local data: fetch the Metricool media of every scheduled post (fetch workflow, enc lines), view every slide at full size, and judge it against ALL current design rules (uniformity, bare weapon banners, no photo crops of people, no tiny images, no near-empty banners, no weak low-content photo strips, no half-empty slides). Any rule added after a post was built = re-check that post.
- uniform_check.py (runs in bin/prep.sh) now also fails on: (5) a person as an opaque photo crop in a tile (YuNet face >= 12 % of the image width) -> use a full cut-out; (6) a cut-out rendered smaller than 360x160 px in a full-width banner; (7) the same image twice on the inner slides of one post.
- Published posts stay untouched (rule); the user decides about privating/deleting them.
- CTA COMMENT BUTTON = STANDARD (user 09.12.2026: "Das neu ist besser. Ab jetzt für alle Posts übernehmen"): under the gold SAVE THIS a same-size, centred glass button with a speech-bubble icon "DROP YOUR ANSWER / IN THE COMMENTS"; FOLLOW block below it; no chips (the loose lower-left card + chips looked odd). s1_render.cta; opt out with cta.no_comment_card. The CTA operator cut-out matches the post topic where one exists (Reece post -> Reece skin).

## OFFICIAL IMAGES EVERYWHERE + MORE ATTRACTIVE (user 09.12.2026: "Suche auch immer offizielle Bilder, Waffe Bilder, Gegenstände aus mw4 und mache alles visuell attraktiver")
- For every slide actively search official MW4 images first: weapon renders, items/equipment, rewards, operators, killstreaks, maps (callofduty.com, Activision press, CoD wiki file API via the fetch workflow). Text-only slides only when no official image exists - then say so in the log, never invent or AI-generate items.
- Checked 09.12.: the Deathstalker rewards (Fulton Drop Marker, Med Kit, Gel Vest, Secure Backpack, Advanced SERE Kit) have no official MW4 icons on the wiki yet -> slide 6 stays text-only; official Deathstalker art exists (BountyBoard, Killstreak background) for future DMZ posts.
- GLASS STAYS AS IS (user 09.12.2026: "Sieht nicht gut aus" on a premium-glass restyle, then "Bleib beim alten" after 3 alternative directions): the current glass style remains the standard; no glass restyles unless the user asks.
## ANATOMY POSTS (user 09.12.2026: "Das wäre ein Top Beispiel", "Es soll schon schön in die Folien passen und übersichtlich sein", "Das mit den Linien ist schon gut so", "Vergiss nicht dass explained Posts am beliebtesten sind. Folien sollen auch erklären bei Bedarf")
- anatomy_render.py: per weapon one slide - big cut-out, numbered points (reading order), glass labels above/below their part with straight gold lines, a one-line WHY under the title, APEX + code bar. Add an explainer slide where useful (e.g. what each attachment slot does). Explained content first: every post should explain, not only list.
- Needs gunsmith images that show the exact build before going live (base renders make the lines point at default parts).
- INFORMATIVE FIRST (user 09.12.2026: "Informativ sein ist generell wichtig"): every slide must teach something concrete (numbers, why, how) - no filler slides, no pure decoration.
- BUILD SLIDES = ANATOMY DESIGN (user 09.12.2026: "Typ 73 Post ist nicht im Anatomy Design"): every build slide uses anatomy_render.anatomy (numbered callouts, why line, APEX + code bar). A removed part (NO STOCK etc.) gets a red X marker on the part shown in the image.
- CTA OPERATOR STANDS (user 09.12.2026: "Stehen soll er"): the CTA cut-out is always a full-body STANDING official operator render, same size/position on every post (right 20, top 1000, w 360); topic-matching operator where possible (DMZ post -> DMZ operator). No crouching/aiming poses.

## FIXED SLOT PLAN 12.–15.12.2026 (user 09.12.2026: "Plane sinnvoll fest ein")
The newest docs/trends/2026-12-09.md has a FIXED SLOT PLAN table. The autopilot follows it slot by slot (news first is the only override; listed fallbacks for fact problems). Sat 12.12. ~10:00 is RESERVED for the Meta Anatomy task – never fill it from the autopilot.

## RULES GATE (user 09.12.2026: "Für alle Posts müssen nun die neuen Regeln gelten und keine Fehler passieren")
- RUN REPORT FILE (user 12.12.2026): every scheduled run (News-Radar and the weekly optimization) also saves its German report to docs/reports/YYYY-MM-DD-radar.md or -weekly.md. Rules are in docs/reports/README.md: no IDs, URLs or account names, at most about 40 lines, committed with the last commit, keep the newest 30 files.
- ORIGINALS ONLY (user 11.12.2026): every image is fetched as the largest original file – Wiki `.../revision/latest` without scale-to-width, press kit / callofduty.com without resize parameters (imwidth, w, width, ...), never WordPress `-1024x576` copies or `_thumb` files. tools/secure.py refuses such URLs ("SOURCE ERROR") and prints the original URL. `--allow-small` only when no larger version exists anywhere; say so in the report.
- OCR GATE (11.12.2026): prep.sh runs ocr_check.py (Tesseract) after QA: every build code and every text line of the data must be readable on the rendered slides, else "OCR ERROR - stop".
- LEAK GATE (11.12.2026): before EVERY commit/push run `bash bin/leakscan.sh` (gitleaks 8.30.1 + .gitleaks.toml + private rule from $PHQ_LEAK in /tmp/phq.env + commit-identity check). Must print LEAKSCAN OK. `--history` scans all branches.
- bin/prep.sh now runs templates/meta-carousel/rules_check.py <renderer> <data> before rendering and stops on any error: wallpaper + topic_keys present; build posts only via anatomy_render with a WHY line per weapon (build_render/"weapons" = error); CTA v2 (no no_comment_card, no chips); CTA cut-out = official operator render at right 20 / top 1000 / w 360; caption lint OK; tiktok_title + first_comment present.
- Not automatable, still mandatory per post: standing pose of the CTA operator, official images on every slide, informative slides, full-size visual check, verifier PASS, pre-slot re-check of the real Metricool media.
- Checked 10.12.: all 4 scheduled posts (Reece, Maps & modes, Deathstalker, Type 73) pass the gate.
