from playwright.sync_api import Page, expect


# To verify iphoneX & Nokia Edge phones are added to the cart and then verify whether 2 items are showing in cart
def test_UIValidationDynamicScript(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username").fill("rahulshettyacademy")
    page.get_by_label("Password").fill("learning")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()
    iphoneProduct = page.locator("app-card").filter(has_text="iphone X")
    iphoneProduct.get_by_role("button").click()
    nokiaProduct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaProduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)

#To handle child windows and tabs in playwright
def test_childWindowHandle(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    #To navigate to child window or new tab when we click any link which navigates to another window/tab
    with page.expect_popup() as newPage_info:
        page.locator(".blinkingText").click()
        childPage = newPage_info.value
        #Printing the content in the output with below steps from child page
        text = childPage.locator(".red").text_content()
        print(text)
        #Printing only the email id from the whole retrived text i.e. Please email us at mentor@rahulshettyacademy.com with below template to receive response
        words = text.split("at") #words[0] = Please email us & words[1] =" mentor@rahulshettyacademy.com with below template to receive response"
        email = words[1].strip().split(" ")[0] #strip() helps to remove the space before mentor@rahulshettyacademy.com and then split it from rest of the text
        #To compare expected value with actual value
        assert email == "mentor@rahulshettyacademy.com"









