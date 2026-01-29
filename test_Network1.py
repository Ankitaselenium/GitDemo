import pytest
from playwright.sync_api import Page, Playwright

from utils.apiBase import APIUtils

#Verify when there is no order than "You have No Orders to show at this time." message is coming

fakePayloadOrderResponse = {"data": [], "message": "No Orders"}

#route is storing all the infor i.e. URl etc
#make API call from browser --> api call contact server return back response to browser--> browser use response to generate html data
def intercept_response(route):
    route.fulfill(
        json = fakePayloadOrderResponse
    )

@pytest.mark.smoke
def test_Network_1(page:Page):
    page.goto("https://rahulshettyacademy.com/client")
    #Event listeners can be setup using route(), * is used as product id will be changing and hard coding we cannot do
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("ankitashrestha1995@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Ankita@123#")
    page.get_by_role("button", name="Login").click()
    # make API call from browser
    page.get_by_role("button", name="ORDERS").click()
    order_text = page.locator(".mt-4").text_content()
    print(order_text)


def test_session_storage(playwright:Playwright):
    api_utils = APIUtils()
    getToken = api_utils.getToken(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    #Script to inject token in session local storage, and we will bypass the login and directly land in Homescreen page
    page.add_init_script("""localStorage.setItem("order_id", document.cookies);""")
    page.goto("https://rahulshettyacademy.com/client")

