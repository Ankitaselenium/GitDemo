from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils


def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

   # Create order and then grab order id
    #Calling APIUtils class from apiBase.py to hit the API
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright)

    #login
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("ankitashrestha1995@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Ankita@123#")
    page.get_by_role("button", name = "Login").click()
    page.get_by_role("button", name="ORDERS").click()

    # check whether same order id is added in the cart or not
    row = page.locator("tr").filter(has_text=orderId)
    #row.get_by_role....... scans row wise and then click on exact order details via clicking on View button
    row.get_by_role("button", name = "View").click()
    #"to_contain_text" checks partial text and "to_have_text" checks complete text
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    context.close()


