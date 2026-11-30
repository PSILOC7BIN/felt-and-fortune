# Final presentation

A 15-minute deck (21 slides, with timed speaker notes on every slide), due November 30. It covers how the app was built with Claude Code (the loop, the prompts, the model, lessons learned), how the app works, evaluation, and future plans.

- **Deck:** https://claude.ai/artifact/UuDLe89oPkckAEhh2xcrYJ (private until you share it from the page’s Share menu; it downloads as PowerPoint or PDF)
- **Source:** `project/deck.json` (slide order and sections), `project/deck.css` (shared styles), `project/slides/*.html` (one file per slide, with notes in `<aside>`)
- **Screenshots:** uploaded to the deck from `../../report/figures/`

## Timing (about 15 minutes including the demo)

Rehearse aloud; most slides are 40–60 seconds.

| # | Slides | Time |
|---|---|---|
| 1–3 | Cover, problem, journey | 2:25 |
| 4–7 | Building with Claude Code: loop, prompts, models, lessons learned | 3:50 |
| 8–14 | The app: pivot, survey, planner, path, lessons, tools, motivation | 5:20 |
| 15–17 | Design, architecture, evaluation | 2:20 |
| 18–19 | Future plans, significance | 1:30 |
| 20 | Live demo and Q&A | 2:00+ |

## Still to fill in

Nothing. Rehearse aloud to check timing.

## Class demo with a QR code

Right before presenting, in a terminal in the project folder:

```powershell
python scripts/class_demo.py
```

When it prints **Ready**, present from `Felt_and_Fortune_Final_Presentation_LIVE.pptx`. It's the same deck with a QR code on the last slide, so classmates can scan it and try the site on their phones. Keep the window open until Q&A is over, then press Ctrl+C.

- It runs a separate copy of the site on port 8100 with its own database (`data/class-demo.sqlite3`), so classmates' accounts never mix with yours.
- The link is temporary and changes every run, which is why the QR code is made fresh each time. Your laptop must stay on and online.
- Backup: `class-demo-qr.html` opens a full-screen QR code in the browser.
- Needs `cloudflared` (`winget install --id Cloudflare.cloudflared`) and `python -m pip install segno Pillow`, which are already installed on this laptop.
