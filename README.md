# Cold Tile Bargain

[![make.fun competition](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/nonicon/ColdTileBargain/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/nonicon/ColdTileBargain/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)

Cold Tile Bargain is a small Python program that writes one single
sentence to `entry.txt` in the output directory: the small lie told
every morning, forehead against the cold shower tile, about being in
bed by ten tonight.

## Running it

```sh
OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library, needs no network,
and writes byte-identical output on every run. The sentence is 169
characters, within the competition limit of 240.

## License

MIT. See [LICENSE](LICENSE).
