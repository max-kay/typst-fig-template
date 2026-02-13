# Typst and Python figure generation.

This is my setup to generate figures for typst reports.

In python it uses `drawsvg` to generate figures.
Which are exported into the dir `generated`.
Using `python scripts/main.py compile` the figures are generated once.
Using `python scripts/main.py watch` the file `figs.py` is watched for changes.
`./compile` combines both compilation commands.
`./watch` is used for kitty and opens a new tab to watch the figures.

LICENSE: WTFPL
