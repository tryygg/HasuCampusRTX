import os, webbrowser, sys, json
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit
os.chdir(os.path.dirname(os.path.abspath(__file__)))
allowed=set(json.load(open("resources.json",encoding="utf8")))
class Site(SimpleHTTPRequestHandler):
    extensions_map={".ogg":"audio/ogg",".mp3":"audio/mpeg",".js":"text/javascript",".webmanifest":"application/manifest+json",".webp":"image/webp",".woff2":"font/woff2"}
    def end_headers(self):
        if self.path.split("?")[0] in ("/","/index.html","/music.js","/playlist.js"):
            self.send_header("Cache-Control","no-store")
        super().end_headers()
    def send_head(self):
        name=urlsplit(self.path).path[1:] or "index.html"
        if name=="assets.astc.json": name="assets.webp.json"
        if name not in allowed:
            self.send_error(404)
            return
        self.path="/"+name
        return super().send_head()
    def log_message(self,*args): pass
class Local(ThreadingHTTPServer):
    request_queue_size=128
    allow_reuse_address=False
try: site=Local(("127.0.0.1",44949),Site)
except OSError: site=Local(("127.0.0.1",0),Site)
with site as server:
    url=f"http://127.0.0.1:{server.server_port}/"
    print(url, "  Keep this window open. Press Ctrl+C to stop.",flush=True)
    if "--test" not in sys.argv:
        import subprocess
        browser=next((path for path in [
            os.path.join(os.environ["LOCALAPPDATA"],"Google","Chrome","Application","chrome.exe"),
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        ] if os.path.isfile(path)),None)
        if not browser: raise RuntimeError("Chrome or Edge required")
        profile=os.path.join(os.environ["LOCALAPPDATA"],"HasuCampusPortable","Profile")
        subprocess.Popen([browser,"--user-data-dir="+profile,"--no-first-run","--no-default-browser-check","--force-high-performance-gpu","--use-angle=d3d11","--disable-software-rasterizer","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required","--app="+url+"?lang=zh&music=2&maika=1&dorm=1&pov=1&people=1&play=1&wear=1"])

    try: server.serve_forever()
    except KeyboardInterrupt: pass



