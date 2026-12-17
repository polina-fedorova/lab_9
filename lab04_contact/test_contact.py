from lab04_contact.pages import ContactPage


def test_valid_message(browser, web_url):
    page = ContactPage(browser, web_url)
    page.open()

    page.send("Анна", "anna@example.org", "Уточните, пожалуйста, расписание.")

    assert page.text(page.SUCCESS) == "Сообщение отправлено"


def test_required_name(browser, web_url):
    page = ContactPage(browser, web_url)
    page.open()

    page.send("", "anna@example.org", "Уточните, пожалуйста, расписание.")

    assert page.text(page.ERROR) == "Укажите имя"
    assert not browser.find_element(*page.SUCCESS).is_displayed()
