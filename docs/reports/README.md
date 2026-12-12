# Run reports

Every scheduled run saves a German report here, so the main chat can read what happened.

- **File names:** `YYYY-MM-DD-radar.md` for the daily News-Radar run and `YYYY-MM-DD-weekly.md` for the Sunday optimization run. A second run on the same day appends to that day's file.
- **Radar report (research only, 12.12.2026):** One line per finding, in this format:
  `[BIG|MEDIUM|SMALL] what is new | source name + date (no URL) | post-worthy? yes/no + why | best format (explained / info carousel / news) | already covered? (data file or topic)`
  After the findings come known upcoming dates (season, events, patches) and one line "Nothing new" if that is the case.
- **Weekly report:** The same text as the SendUserMessage report.
- **Length:** At most about 40 lines.
- **No private data:** Never include account names, IDs, e-mails or URLs. Topic words, source names and plain numbers only. The leak gate (`bin/leakscan.sh`) applies.
- **Retention:** Keep only the newest 30 files and delete older ones in the same commit.
- **Main chat:** Before building or planning posts with the user, read the newest radar reports. Remind the user of BIG news and of everything rated post-worthy that is not yet covered, then decide together with the user's Creator Search Insights.
