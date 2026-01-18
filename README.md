# Manim Animations
## How to run

```fish
uv run manim -pqh -r 1080,1920 ./example.py FirstScene
```

- `p` stands for `preview`
- `q` for quality, followed its setting, which can be: `l` (low), `m` (medium), h` (high), `k` (4k)
- `r` for resolution, followed by width and height in pixels (1080x1920 is good for IG)

- `FirstScene` is the name of the class containing the scene to be rendered. You need to add it because a file can contain multiple scenes.

- More info: [manim documentation](https://docs.manim.community/en/stable/reference/manim.html#command-line-options)