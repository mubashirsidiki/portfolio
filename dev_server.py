import http.server
import os
import socketserver
import subprocess
import sys
import threading
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DOCS_DIR = ROOT / "docs"
SITE_DIR = ROOT / "site"
MKDOCS_CONFIG = ROOT / "mkdocs.yml"
HOST = "127.0.0.1"
PORT = 8000
POLL_SECONDS = 1.0
URL_PREFIX = "/portfolio"


def build_site() -> bool:
    result = subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--clean"],
        cwd=ROOT,
    )
    return result.returncode == 0


def snapshot_mtimes() -> dict[str, float]:
    mtimes: dict[str, float] = {}

    for path in [MKDOCS_CONFIG, *DOCS_DIR.rglob("*")]:
        if path.is_file():
            mtimes[str(path)] = path.stat().st_mtime

    return mtimes


def watch_for_changes(stop_event: threading.Event) -> None:
    previous = snapshot_mtimes()
    print("Watching docs/ and mkdocs.yml for changes...")

    while not stop_event.is_set():
        time.sleep(POLL_SECONDS)
        current = snapshot_mtimes()

        if current != previous:
            print("Change detected, rebuilding site...")
            if build_site():
                print("Rebuild complete.")
            else:
                print("Rebuild failed; keeping the last successful build.")
            previous = current


def main() -> int:
    print("Building site...")
    if not build_site():
        return 1

    os.chdir(SITE_DIR)

    stop_event = threading.Event()
    watcher = threading.Thread(target=watch_for_changes, args=(stop_event,), daemon=True)
    watcher.start()

    class PortfolioHandler(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path: str) -> str:
            if path.startswith(URL_PREFIX):
                path = path[len(URL_PREFIX) :]
            if not path.startswith("/"):
                path = "/" + path
            return super().translate_path(path)

    handler = PortfolioHandler
    with socketserver.ThreadingTCPServer((HOST, PORT), handler) as server:
        server.daemon_threads = True
        server.allow_reuse_address = True
        print(f"Serving on http://{HOST}:{PORT}/portfolio/")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopping server...")
        finally:
            stop_event.set()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
