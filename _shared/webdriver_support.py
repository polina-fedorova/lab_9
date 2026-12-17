import os
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@contextmanager
def serve(directory):
    handler = partial(SimpleHTTPRequestHandler, directory=str(directory))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            worker.join()


def open_chrome():
    options = webdriver.ChromeOptions()
    if os.getenv("SHOW_BROWSER") != "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1200,850")
    if os.getenv("CHROME_NO_SANDBOX") == "1":
        options.add_argument("--no-sandbox")
    if binary := os.getenv("CHROME_BINARY"):
        options.binary_location = binary

    driver_path = os.getenv("CHROMEDRIVER") or ChromeDriverManager().install()
    return webdriver.Chrome(service=Service(driver_path), options=options)
