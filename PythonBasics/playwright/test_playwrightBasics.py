import time

from playwright.sync_api import Page, expect, Playwright


def test_playwrightBasics(playwright):
    #Launching chromium engine
    browser = playwright.chromium.launch(headless=False)
    #It will open a browser
    context = browser.new_context()
    #In that browser it will open a new page
    page = context.new_page()
    #It will redirect to the needed URL
    page.goto("https://rahulshettyacademy.com")

#page fixtures has 2,3,4 steps above by default to run in chromium headless mode, 1 single context
#but any custom requirement with multibrowsers this shortcut will not work
def test_playwrightShortCut(page: Page):
    page.goto("https://rahulshettyacademy.com")

def test_coreLocators(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learningdws")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name ="terms and conditions").click()
    # name is used when there are multiple buttons in a page and while running code it will get confused which exact button to click
    page.get_by_role("button", name="Sign In").click()
    #In case assertions as below is there then no need for time.sleep() . Here to_be_visible() is the assertion used
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

# To run code in firefox browser
#def test_firefoxBrowser(playwright: Playwright):
 #   firefoxBrowser = playwright.firefox.launch(headless=False)
   # page = firefoxBrowser.new_page()
    #page.goto("https://rahulshettyacademy.com/loginpagePractise/")
  #  page.get_by_label("Username:").fill("rahulshettyacademy")
   # page.get_by_label("Password:").fill("learningdws")
   # page.get_by_role("combobox").select_option("teach")
#    page.locator("#terms").check()
 #   page.get_by_role("link", name="terms and conditions").click()
    # name is used when there are multiple buttons in a page and while running code it will get confused which exact button to click
#    page.get_by_role("button", name="Sign In").click()
    # In case assertions as below is there then no need for time.sleep() . Here to_be_visible() is the assertion used
 #   expect(page.get_by_text("Incorrect username/password.")).to_be_visible()








