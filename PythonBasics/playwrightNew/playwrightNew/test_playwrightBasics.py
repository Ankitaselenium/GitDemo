import time

from playwright.sync_api import Page, expect, Playwright

#To launch Chrome browser and navigate to URL
def test_playwrightBasics(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.google.com")

#Shortcut to launch browser nad navigate to URL only for chromium as by default it will run there
def test_playwrightShortCut(page: Page):
    page.goto("https://rahulshettyacademy.com")

def test_coreLocators(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK21")
    page.get_by_role("combobox").select_option("teach")
    #CSS Selector syntax using id
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()
    #We use expect to wait for the element to be visible. this can be considered as assertion also
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(5)

#To launch firefox browser and navigate to URL
def test_firefoxBrowser(playwright: Playwright):
    firefoxBrowser = playwright.firefox.launch(headless=False)
    context = firefoxBrowser.new_context()
    page = context.new_page()
    page.goto("https://gmail.com")
