# Cold Brew Concentrate: 100g : 800g (1:8), 16h, Dilute 1:1, Never Squeeze

A tiny Python program (standard library only) that writes one cold brew
concentrate recipe — at most 180 characters — to `/output/entry.txt`,
for the make.fun bounty
"The 3-Minute Barista Cold Brew Concentrate Formula".

## The recipe

> 100g coarse coffee (raw-sugar size) + 800g 20°C water (1:8) in jar; stir 10s, cover 16h, paper-strain, never squeeze filter (squeezed fines = bitter); dilute 1:1 over ice.

Why it works:

- **Exact ratio:** 100 g coffee to 800 g water is a clean 1:8 concentrate
  that fits a 1-litre jar and is easy to scale on a kitchen scale.
- **Grind cue:** coarse, like raw sugar — big particles extract slowly
  and strain cleanly, so the cup stays sweet instead of muddy.
- **Repeatable steps:** 20°C water, stir 10 seconds so every ground is
  wet, cover, steep 16 hours, strain through paper.
- **Anti-bitterness secret:** never squeeze the filter. Squeezing forces
  bitter fine particles through the paper; letting it drip keeps the
  concentrate clean.
- **Serving:** dilute the concentrate 1:1 with water over ice.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
