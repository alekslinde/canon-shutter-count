import os, subprocess, sys, unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import app

DETECT = ("Model                          Port\n"
          "----------------------------------------------------------\n"
          "Canon EOS 50D                  usb:001,004\n")


def fake(responses):
    def run(*args):
        out, err = responses[args[0]]
        return subprocess.CompletedProcess(args, 0, out, err)
    return run


class CheckTests(unittest.TestCase):
    def setUp(self):
        p = mock.patch("app.shutil.which", return_value="/usr/bin/gphoto2")
        p.start(); self.addCleanup(p.stop)

    def check(self, responses):
        with mock.patch("app.run", fake(responses)):
            return app.check()

    def test_not_installed(self):
        with mock.patch("app.shutil.which", return_value=None):
            self.assertFalse(app.check()["ok"])

    def test_no_camera(self):
        r = self.check({"--auto-detect": ("Model  Port\n------\n", "")})
        self.assertIn("No camera", r["error"])

    def test_count(self):
        r = self.check({"--auto-detect": (DETECT, ""),
                        "--get-config": ("Label: Shutter Counter\nType: TEXT\nCurrent: 12345\n", "")})
        self.assertEqual(r, {"ok": True, "camera": "Canon EOS 50D", "count": 12345})

    def test_usb_claimed(self):
        r = self.check({"--auto-detect": (DETECT, ""),
                        "--get-config": ("", "*** Error (-53: 'Could not claim the USB device') ***")})
        self.assertFalse(r["ok"])
        self.assertIn("USB connection", r["error"])

    def test_unsupported(self):
        r = self.check({"--auto-detect": (DETECT, ""), "--get-config": ("", "Property not found")})
        self.assertIn("didn't report", r["error"])


if __name__ == "__main__":
    unittest.main()
