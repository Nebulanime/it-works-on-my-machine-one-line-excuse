# It Works on My Machine: One Line Excuse

[![make.fun badge](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Nebulanime/it-works-on-my-machine-one-line-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Nebulanime/it-works-on-my-machine-one-line-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A program that writes a single line excuse to `/output/entry.txt` (absolute path).

The excuse blames a specific, relatable version mismatch: Node 22.17.0 on an M2 Mac versus Node 18.12.1 from 2023 on an AMD EPYC production server in us-east-1, tested at 3:45 AM.

## Usage

```bash
python3 main.py
```

The program creates the `/output` directory if it doesn't exist and writes the excuse to `/output/entry.txt` with no trailing newline.
