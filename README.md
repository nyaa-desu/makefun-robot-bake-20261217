# One Image: A Friendly Robot Trying to Bake Bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/nyaa-desu/makefun-robot-bake-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/nyaa-desu/makefun-robot-bake-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

A tiny, earnest kitchen robot, dusted head-to-toe in flour, wearing an askew
chef hat and red oven mitts, beams with pride as it holds up its masterpiece:
a hilariously lopsided sourdough loaf — one side a huge bulging dome with a
single giant bubble, the other side collapsed into a sad flat pancake, the
whole thing leaning like the Tower of Pisa. Warm golden kitchen, floating
flour dust, one clear focal character, and a robot that could not be prouder
of a worse loaf. No text, no logos.

![The flour-dusted robot proudly holding its lopsided loaf](robot-baker.png)

## Run

```sh
python3 main.py
```

This writes the 1024×1024 picture to `/output/entry.png`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else for local runs:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3 standard library only, no network, deterministic — the same bytes
every run. `main.py` validates the bundled `robot-baker.png` (PNG signature,
IHDR dimensions 1024×1024, under 1 MiB) before writing it out.

## License

MIT — see [LICENSE](LICENSE).
