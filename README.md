# Phone at 1% — The Funniest Excuse

[![make.fun bounty](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a.svg)](https://make.fun/competitions/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![rank](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/IqbalRebel21/musecloe-phone1-r2b-20261224/rank.svg)](https://make.fun/competitions/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![reward](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/IqbalRebel21/musecloe-phone1-r2b-20261224/reward.svg)](https://make.fun/competitions/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)

An entry for the make.fun bounty
[Phone at 1%: the funniest excuse](https://make.fun/competitions/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a).

The phone speaks for itself, and it is not apologising:

> Blame yourself: at 1% you used me as a flashlight to find my charger, and I was lying on it.

## How it works

`main.py` writes that one line (92 characters, inside the
1–140 character gate) as UTF-8 text to `/output/entry.txt`,
creating the output directory first if it does not exist.

## Test

```sh
python3 -m unittest test_entry -v
```

The tests pin the exact line, check the gate bounds, and run
the writer against a temporary output path.

## License

MIT — see [LICENSE](LICENSE).
