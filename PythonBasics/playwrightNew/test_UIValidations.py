import json

import pytest
from playwright.sync_api import Playwright
from pytest_playwright.pytest_playwright import browser, page

from playwrightNew.utils.conftest import user_credentials

#Read the config file
with open("C:\\Users\\ankit\\PycharmProjects\\PythonProject2\\PythonBasics\\playwrightNew\\data\\credentials.json" , "r") as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data["user_credentials"]

#parametrize with parameters to read credentials and run in program
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_UIValidations(playwright: Playwright, user_credentials):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill(user_credentials["userEmail"])
    page.get_by_placeholder("enter your passsword").fill(user_credentials["password"])
    page.get_by_role("button", name="Login").click()


