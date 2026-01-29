from playwright.sync_api import Page, expect

def test_UIChecks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # Check "Hide/Show Example" box is visible or not
    # Check when we click on "Hide" button then , "Hide/Show Example" should be hidden from the above page
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #how to handle alerts and pop-ups
    #lambda is used because here when we use event the 2nd argument is function so we pass lambda dialog(event name): dialog.accept()
    #accept() is used to handle the dialog boxes when we click on any button and it opens a pop-up/dialog box
    page.on("dialog", lambda dialog: dialog.accept())
    page.get_by_role("button", name="Confirm").click()

    #Mousehover
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Top").click( )

    # How to handle frames in playwright
    pageframe = page.frame_locator("#courses-iframe")
    pageframe.get_by_role("link", name="All Access plan").click()
    expect(pageframe.locator("body")).to_contain_text("Happy Subscibers")

    # Check the price of rice is equal to 37
    # Identify the price column
    # Identify rice row
    # Extract the price of the rice.
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            priceColValue = index;
            print(f"Price column value is {priceColValue} ")
            break

    riceRow = page.locator("tr").filter(has_text="Rice")
    expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")


