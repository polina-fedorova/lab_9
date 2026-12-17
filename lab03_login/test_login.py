from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_valid_login(browser, web_url):
    browser.get(web_url)
    browser.find_element(By.ID, "username").send_keys("student")
    browser.find_element(By.NAME, "password").send_keys("Practice123!")
    browser.find_element(By.ID, "submit-login").click()

    wait = WebDriverWait(browser, 5)
    logout = wait.until(EC.visibility_of_element_located((By.ID, "logout")))
    assert logout.text == "Выйти"
    assert browser.find_element(By.ID, "welcome").text == "Здравствуйте, student!"
