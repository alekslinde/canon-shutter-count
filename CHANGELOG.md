# Changelog

## Unreleased

## 0.1.0
- Initial release: local web UI that reads the shutter count of a USB-connected Canon EOS camera via `gphoto2`.
- Detects USB-claim errors (e.g. macOS `ptpcamerad`) and cameras that don't expose a counter.
- `--port`, `--no-browser`, `--version` options.
