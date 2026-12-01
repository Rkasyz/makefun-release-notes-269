[![competition](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/Rkasyz/makefun-release-notes-269/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/Rkasyz/makefun-release-notes-269/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

# Release Notes From Real Life

Entry for make.fun competition
`u-mgwals-release-notes-from-real-life-d5b2f040` (entry #269).

## What it does

`main.py` (Python 3.13, standard library only) writes one brutally
honest changelog line — at most 160 characters — for an everyday habit
to `<output_dir>/entry.txt`, then re-reads the file and verifies the
competition gate: UTF-8 text, 1–160 characters, not only whitespace,
a single line. The output file is written directly with `open()` and
set to mode `0644`; no temporary files are used.

The output directory defaults to `/output` and can be overridden with
the `MAKEFUN_OUTPUT_DIR` environment variable.

## The entry

> v4.0.2: Alarm snoozed 5 times before 07:00. Root cause: user sets it
> for 06:00 nightly, fully aware. Status: won't fix. (BUG-0600)

## Run

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
