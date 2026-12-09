# ExitDoor: what Jon must do (in order)

Times are NZDT. Nothing has been submitted, posted or created for you.

1. **Today, if possible: create a free CoinGecko Demo key** (needs a CoinGecko account): https://www.coingecko.com/en/api/pricing, then Developer Dashboard. This is enough to run everything.
2. **By Sat 13 Dec, 12:59pm NZDT** (12 Dec 23:59 UTC): optionally claim the free hackathon **Analyst** key with the access form https://tally.so/r/4arjxO. It asks for your Earn profile, so join the hackathon on Superteam Earn first. Use it with `COINGECKO_PLAN=pro` in `.env`. Don't share it; it ends 31 Dec.
3. **Join the hackathon on Superteam Earn** (account in your name) at https://superteam.fun/earn/hackathon/long-tail.
4. **Run it locally:**
   ```bash
   cd exitdoor   # this folder
   python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
   cp .env.example .env   # paste your key
   pytest -q && scripts/demo.sh <your-public-wallet>
   uvicorn exitdoor.web:app --port 8000
   ```
   Sanity-check that the numbers look right for tokens you know.
5. **Create the public GitHub repo and push** (my tools could not: the connected GitHub integration has no create-repo/push tool and the box has no GitHub login). Either:
   - on the box: `gh auth login` (as jonnyoe32), then `cd 06-longtail && git add -A && git commit -m "ExitDoor" && gh repo create jonnyoe32/exitdoor --public --source=. --push`; or
   - on your own computer: create an empty PUBLIC repo `exitdoor` at https://github.com/new (no README/licence), then push this folder (`.gitignore` already excludes `.env`, `.venv`, `reports/` and `video/*.mp4`).
   Before pushing, run `git status` and confirm `.env` is NOT listed.
6. **Publish the demo video** (already recorded: `video/exitdoor-demo.mp4`, 2:39, with `exitdoor-demo.srt` captions):
   - Create a GitHub Release `v0.1.0` on the repo and attach `exitdoor-demo.mp4` (the README links to `https://github.com/jonnyoe32/exitdoor/releases/download/v0.1.0/exitdoor-demo.mp4`).
   - Also upload it to YouTube as **Unlisted** (or Loom) and use THAT link in the form: the form says "YouTube, Loom or X".
7. **X handle:** the Earn form field "Team members' X handles" is REQUIRED. You have none. Suggested answer in `SUBMISSION.md` item 6; if the form rejects it, you will need a free X account.
8. (Optional, skip if you have no X account) `docs/BUILD_IN_PUBLIC.md` has post drafts.
9. **Submit before Tue 16 Dec, 12:59pm NZDT** on the Trading track page, pasting from `SUBMISSION.md`. Fill every [JON TO ADD].
10. If you win: winners are announced 22 Dec (23 Dec ~1am NZDT). USDC is paid through Earn to your Solana wallet. Plan prizes need your CoinGecko account email within 14 days.
