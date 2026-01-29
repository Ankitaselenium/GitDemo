#Mocking request to check edge case i.e. suppose you are trying to view order details from other person account

import time

from playwright.sync_api import Page, Playwright, expect

from utils.apiBase import APIUtils


# make API call from browser --> api call contact server return back response to browser--> browser use response to generate html data
def interceptRequest(route):
    route.continue_(url ="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=69665ae2c941646b7a95e341")


def test_Network_2(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", interceptRequest)
    page.get_by_placeholder("email@example.com").fill("ankitashrestha1995@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Ankita@123#")
    page.get_by_role("button", name="Login").click()
    # make API call from browser
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    time.sleep(5)
    message = page.locator(".blink_me").text_content()
    print(message)

def test_session_storage(playwright: Playwright):
    api_utils = APIUtils()
    getToken = api_utils.getToken(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    #Script to inject token in session local storage
    page.add_init_script(f"""localStorage.setItem('token','{getToken}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text('Your Orders')).to_be_visible()



