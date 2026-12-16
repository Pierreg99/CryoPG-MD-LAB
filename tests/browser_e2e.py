"""Run with python -m playwright install chromium first."""
import subprocess
import sys
import time
import urllib.request
from playwright.sync_api import sync_playwright, expect

def main():
    import socket
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    url = f"http://127.0.0.1:{port}"
    server = subprocess.Popen([sys.executable, "-m", "packages.server", "--port", str(port)])
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(url, timeout=1).close()
                break
            except OSError:
                time.sleep(.1)
        else:
            raise RuntimeError("server unavailable")
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(accept_downloads=True)
            page.goto(url)
            frame = page.frame_locator("#preview")
            expect(frame.locator("h1")).to_have_text("Welcome to MD OMEGA")
            page.locator("#source").fill("# Demo\n\n**bold**\n\n### Jump")
            expect(frame.locator("strong")).to_have_text("bold")
            expect(page.locator("#diagnostics")).to_contain_text("Line 5")
            page.locator("#source").fill("<script>alert(1)</script>")
            expect(frame.locator("body")).to_contain_text("<script>")
            expect(frame.locator("script")).to_have_count(0)
            page.on("dialog", lambda dialog: dialog.accept())
            page.locator("#template").click()
            expect(frame.locator("h1")).to_have_text("Project name")
            with page.expect_download() as info:
                page.locator("#export").click()
            assert info.value.suggested_filename == "README.md"
            browser.close()
    finally:
        server.terminate()
        server.wait(timeout=10)

if __name__ == "__main__":
    main()
