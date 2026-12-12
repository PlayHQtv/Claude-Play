# Run reports

Every scheduled run saves its German report here, so the main chat can read what happened.

- **File names:** `YYYY-MM-DD-radar.md` for the daily News-Radar run and `YYYY-MM-DD-weekly.md` for the Sunday optimization run. A second run on the same day appends to that day's file.
- **Content:** The same text as the SendUserMessage report, at most about 40 lines. It covers what was scheduled (slot, topic, why), the checks and their results, any alarm and its fix, what the numbers showed, and anything that is open or blocked.
- **No private data:** Never include account names, IDs, e-mails or URLs. Topic words and plain numbers only. The leak gate (`bin/leakscan.sh`) applies.
- **Commits:** Commit the report together with the run's last commit; it needs no commit of its own.
- **Retention:** Keep only the newest 30 files and delete older ones in the same commit.
