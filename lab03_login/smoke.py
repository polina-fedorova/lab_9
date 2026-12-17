from pathlib import Path

from _shared.webdriver_support import open_chrome, serve


def main():
    with serve(Path(__file__).parent) as url:
        browser = open_chrome()
        try:
            browser.get(url)
            assert browser.title == "Учебный вход"
            print(f"Открыта страница: {browser.title}")
        finally:
            browser.quit()


if __name__ == "__main__":
    main()
