<p align="center">
  <img src="https://offclockorigin.com/manus-storage/offclock-coin-web_8e1e4bf5.webp" width="112" alt="OFFCLOCK Origin raccoon emblem">
</p>

<h1 align="center">OFFCLOCK Origin</h1>
<p align="center"><strong>Clock out. Culture on.</strong><br>Free browser tools for file integrity and a raccoon arcade game.</p>
<p align="center">
  <a href="https://offclockorigin.com/">Website</a> ·
  <a href="https://x.com/OffclockOrigin">X</a> ·
  <a href="https://t.me/offclockoriginofficial">Telegram</a> ·
  <a href="https://www.youtube.com/@OffClockOrigin">YouTube</a>
</p>

## Try OFFCLOCK

| Project | What you can do |
| --- | --- |
| [Origin Studio](https://offclockorigin.com/technology#origin-studio) | Calculate a file’s SHA-256 fingerprint in your browser without uploading it. |
| [Origin Studio Examples](https://github.com/offclockorigin/origin-studio-examples) | See how changing one byte changes the fingerprint. Includes sample files and expected results. |
| [Origin Forge](https://offclockorigin.com/forge) | Explore the browser tool collection. |
| [CLOCK OUT](https://offclockorigin.com/play) | Play the free raccoon arcade game. Try a Full Shift or the Daily Challenge. |

No account, wallet, or token is required to use the tools or play the game.

## Project information

[Whitepaper](https://offclockorigin.com/whitepaper) · [Tokenomics](https://offclockorigin.com/tokenomics) · [OFFC/SOL on DEX Screener](https://dexscreener.com/solana/FRuyG5ukixzwhagn5nX1ywR2G2DjMXGcwJXMX6iXQtYE)

For project support: [support@offclockorigin.com](mailto:support@offclockorigin.com).

## Run a checksum locally

Download [verify_checksum.py](https://github.com/offclockorigin/offclockorigin/blob/main/verify_checksum.py) and [original.txt](https://github.com/offclockorigin/origin-studio-examples/blob/main/original.txt) into the same folder. With Python 3, run:

```sh
python verify_checksum.py original.txt f68a5a6a39d96d9aa654c8edf97590e16a01691b1e73e08297b534f1e185fe15
```

The original prints `MATCH`. Run it with [one-byte-changed.txt](https://github.com/offclockorigin/origin-studio-examples/blob/main/one-byte-changed.txt) and the same hash to see `MISMATCH`. A matching checksum confirms matching bytes, not that a file is safe.

## Technology docs and tests

The [OFFCLOCK technology guide](https://github.com/offclockorigin/origin-studio-examples/blob/main/TECHNOLOGY.md) covers Origin Studio, all seven community tools, and Origin Forge. The pinned demo includes [three repeatable checksum checks](https://github.com/offclockorigin/origin-studio-examples/blob/main/test_examples.py) that run with Python 3 and use only synthetic sample files.

## CLOCK OUT arcade

See the [official CLOCK OUT showcase](https://github.com/offclockorigin/clock-out) for modes, controls, and rankings, or [play the full game](https://offclockorigin.com/play) free on the OFFCLOCK website.
