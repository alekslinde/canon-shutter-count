# canon-shutter-count

[![CI](https://github.com/alekslinde/canon-shutter-count/actions/workflows/ci.yml/badge.svg)](https://github.com/alekslinde/canon-shutter-count/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**[Website](https://alekslinde.github.io/canon-shutter-count/)** · A tiny local web app that reads the shutter count of a USB-connected Canon EOS camera (developed for the Canon 50D) using [`gphoto2`](http://gphoto.org/).

Single file, Python standard library only. Runs on `127.0.0.1`; nothing leaves your machine.

## Usage

1. Install `gphoto2`:
   - macOS: `brew install gphoto2`
   - Debian/Ubuntu: `sudo apt install gphoto2`
2. Connect the camera by USB and switch it on.
3. Run:
   ```bash
   python3 app.py
   ```
4. Your browser opens at http://localhost:8050. Click **Check shutter count**.

## Troubleshooting

**"Another program is holding the camera's USB connection"** (`Could not claim the USB device`)

- macOS: quit Image Capture / Photos / EOS Utility, then run `killall PTPCamera ptpcamerad` and click the button again right away. macOS restarts `ptpcamerad` quickly; replug the camera if needed.
- Linux: unmount the camera in your file manager (or `gio mount -u`).

**"Camera connected, but it didn't report a shutter count"**

Some bodies don't expose the counter over USB. Alternative: install [Magic Lantern](https://magiclantern.fm/) (supports the 50D) and read it from the Debug menu.

## How it works

The app runs `gphoto2 --auto-detect` and `gphoto2 --get-config shuttercounter` and displays the result. Supported cameras are whatever libgphoto2 exposes the counter for.

## Options

`python3 app.py --port 9000 --no-browser`

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Camera compatibility reports are especially welcome.

## Ideas

- In-browser reader using WebUSB (Chrome/Edge) so it could run on GitHub Pages. Unverified; macOS `ptpcamerad` would still contend for the device.

## License

MIT
