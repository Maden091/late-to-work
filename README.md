[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/Maden091/late-to-work/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/Maden091/late-to-work/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

# Late to Work — One-Line Excuse

A single-line comedy entry for the competition **"One Line: The Funniest Excuse for Being Late to Work"**.

## The Line

> My neighbor's Roomba escaped onto the porch and I had to negotiate custody.

- **Word count:** 13 words
- **Character count:** 75 characters

## Why This Joke Works

The premise avoids overused late-to-work tropes like broken alarms, heavy traffic, or pets sitting on keyboards. Instead, it pairs a mundane suburban image—a stray robot vacuum wandering onto a porch—with a deadpan legalistic twist in the final three words ("to negotiate custody"). Treating a minor appliance mishap like a formal family-law dispute creates immediate contrast without needing a long setup.

## Design Choices

- **Single-purpose entrypoint:** `main.py` defines the excuse as a constant, validates it, prints it to `stdout`, and optionally writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` when that directory exists.
- **Strict validation:** `validate()` enforces a single-line string of at most 140 characters, with no surrounding whitespace and no URLs.
- **Zero dependencies:** Uses only Python's standard library (`os` and `pathlib`).

## How to Run

Run directly from the project folder:

```bash
python3 main.py
```

Run in grader-style isolated mode from another directory:

```bash
python3 -P -s /path/to/late-to-work-01/main.py
```

Optionally, set `MAKEFUN_OUTPUT_DIR` to an existing directory to also write `entry.txt`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp python3 main.py
```

## License

MIT — see `LICENSE`.
