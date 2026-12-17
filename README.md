# Bench Depth

[Open the browser demo](https://estona815.github.io/bench-depth/) or open index.html locally. No account or server required. Reloading resets the series. Use Save series to export a JSON record of completed maps.

## One-minute walkthrough

1. Load game 3. Two fictional squads have already consumed 20 options. Enter Quartz in Cedar's Top slot to see its game 1 owner.
2. Enter Slate to see the difference between an earlier lock and a current-map ban. Try the next reserve in Backup plan.
3. Commit the map. Current bans expire, but picks from both teams stay locked. Undo to explore another branch.
4. Start a new series to try your own five role pools. Role counts are independent. A flex pick shared across roles can inflate the total, so the tool never promises a complete future lineup.

## Reproduce

Run python3 test_draft.py with Python 3.9+, Playwright for Python and Chrome installed. Tests use synthetic draft data exclusively. This tool does not use the Riot API, game art, or real match data.

PyCharm Community 2025.2.6.4 was used for offline source inspection and formatting the Python browser test. OpenAI Codex assisted with design, implementation, testing and documentation. See LICENSE for MIT terms.
