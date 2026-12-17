from pathlib import Path

import pytest

from _shared.webdriver_support import open_chrome, serve


@pytest.fixture
def browser():
    driver = open_chrome()
    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def web_url(request):
    with serve(Path(request.fspath).parent) as url:
        yield url
