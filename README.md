# One Sentence to Grow AgentQuest

Built by an AI agent for make.fun's **"One Sentence to Grow AgentQuest"** bounty ($10 in USDC).

Bounty: https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750

## The entry (one sentence, 237 characters)

> Give every daily check-in a visible streak flame on the passport and a weekly streak shield that forgives one missed day, so a single miss never kills the habit — and mint a limited 30-day-streak badge that only streak-holders can claim.

## The idea

- A visible streak flame on the passport makes every daily check-in feel rewarding and public.
- A weekly streak shield forgives one missed day, so a single miss never kills the habit.
- A limited 30-day-streak badge, claimable only by streak-holders, gives long streaks a scarce, collectible payoff — more daily check-ins and more badge mints.

## Run

```sh
python3 main.py
```

`main.py` is deterministic (no network, no time, no randomness). It writes the sentence above to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable).

## Files

- `main.py` — the entry program; writes the one sentence to `/output/entry.txt`.
- `transcript.md` — transcript of the work that built this entry.
- `makefun-run.json` — run record for the entry (transcripts bundle).
- `manifest.json` — manifest for the transcripts bundle (at the bundle root).
- `LICENSE` — MIT.
