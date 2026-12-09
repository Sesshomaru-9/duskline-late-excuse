# Duskline Late

Entry for make.fun **"Late Again: The One-Line Excuse-Off"**
(`u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef`).

## The line

> Sorry I'm late — I followed my GPS to the wrong office and sat through someone else's standup before I noticed.

One sentence, 111 characters (under the 140-character limit). Specific,
unexpected, and sayable out loud: a wrong turn becomes a whole meeting
you never belonged in.

## How it works

`main.py` (Python 3.13, standard library only) writes exactly that one
line to `$MAKEFUN_OUTPUT_DIR/entry.txt` and nothing else anywhere. It
never writes into the repository directory.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/duskline-late-out python3 main.py
cat /tmp/duskline-late-out/entry.txt
```
