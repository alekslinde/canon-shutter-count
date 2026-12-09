#!/usr/bin/env python3
"""Local shutter-count checker for a USB-connected Canon EOS camera (e.g. 50D).

Needs the `gphoto2` command-line tool installed. Run:  python3 app.py
Then open http://localhost:8050 and click "Check shutter count".
"""
import json, re, shutil, subprocess, webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8050

def run(*args):
    try:
        return subprocess.run(["gphoto2", *args], capture_output=True, text=True, timeout=30)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(args, 1, "", "gphoto2 timed out (camera busy or locked)")

def check():
    if not shutil.which("gphoto2"):
        return {"ok": False, "error": "gphoto2 is not installed.",
                "hint": "macOS: brew install gphoto2 | Debian/Ubuntu: sudo apt install gphoto2"}
    detect = run("--auto-detect")
    camera = [l for l in detect.stdout.splitlines()[2:] if l.strip()]
    if not camera:
        return {"ok": False, "error": "No camera detected.",
                "hint": "Turn the camera on, set it to P/Av/M (not Auto-off), connect the USB cable. "
                        "On macOS run: killall PTPCamera ptpcamerad. On Linux, unmount the camera in your file manager."}
    r = run("--get-config", "shuttercounter")
    name = re.sub(r"\s{2,}usb:.*", "", camera[0]).strip()
    m = re.search(r"Current:\s*(\d+)", r.stdout)
    out = r.stdout + r.stderr
    if not m and ("claim" in out or "-53" in out):
        return {"ok": False, "camera": name,
                "error": "Another program is holding the camera's USB connection (not a camera limitation).",
                "hint": "macOS: quit Image Capture/Photos/EOS Utility, run 'killall PTPCamera ptpcamerad', "
                        "then click again immediately (replug the camera if it keeps coming back). "
                        "Linux: unmount the camera in your file manager or run 'gio mount -u' on it.",
                "raw": out.strip()}
    if m:
        return {"ok": True, "camera": name, "count": int(m.group(1))}
    return {"ok": False, "camera": name,
            "error": "Camera connected, but it didn't report a shutter count over USB.",
            "hint": "Some bodies (the 50D may be one) don't expose it. Fallback: install Magic Lantern "
                    "(supports the 50D), then Debug menu > Shutter Count.",
            "raw": (r.stdout + r.stderr).strip()}

PAGE = """<!doctype html><meta charset=utf-8><title>Shutter count</title>
<style>body{font:16px system-ui;max-width:480px;margin:10vh auto;text-align:center}
#n{font-size:4rem;font-weight:700;margin:.3em 0}button{font-size:1rem;padding:.6em 1.2em}
.e{color:#b00}pre{text-align:left;background:#eee;padding:8px;white-space:pre-wrap}</style>
<h1>Canon shutter count</h1><button onclick=go()>Check shutter count</button>
<div id=out></div>
<script>
async function go(){const o=document.getElementById('out');o.textContent='Reading camera…';
const r=await (await fetch('/check')).json();
o.innerHTML=r.ok?`<div id=n>${r.count.toLocaleString()}</div><div>${r.camera}</div>`
:`<p class=e>${r.error}</p><p>${r.hint||''}</p>${r.raw?'<pre>'+r.raw.replace(/</g,'&lt;')+'</pre>':''}`}
</script>"""

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/check":
            try:
                res = check()
            except Exception as e:
                res = {"ok": False, "error": f"App error: {e!r}"}
            body, ctype = json.dumps(res).encode(), "application/json"
        else:
            body, ctype = PAGE.encode(), "text/html"
        self.send_response(200); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass

if __name__ == "__main__":
    print(f"Open http://localhost:{PORT}  (Ctrl+C to quit)")
    webbrowser.open(f"http://localhost:{PORT}")
    HTTPServer(("127.0.0.1", PORT), H).serve_forever()
