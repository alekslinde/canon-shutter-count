# Contributing

Thanks for helping! This is a small project; keep changes small and focused.

## Setup

Python 3.10+ and (for real hardware testing) [`gphoto2`](http://gphoto.org/). No other dependencies.

```bash
python3 app.py --no-browser      # run the app
python3 -m unittest discover -s tests   # run the tests
```

Tests fake `gphoto2`, so no camera is needed.

## Adding camera reports

The most useful contribution is a **camera compatibility report**: use the "Camera report" issue template to say which body works, which doesn't, and your OS.

## Pull requests

- Keep `app.py` dependency-free (standard library only).
- Add or update a test in `tests/` for behaviour changes.
- Update `CHANGELOG.md` under "Unreleased".
- By contributing you agree your work is released under the MIT license.
