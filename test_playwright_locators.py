from playwright.sync_api import Page, expect
import pytest

# 1. Get by Role 
@pytest.mark.skip
def test_headings1(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    head1 = page.get_by_role("heading", name = "TABS")
    print(head1.text_content())
    expect(head1).to_be_visible()
    page.wait_for_timeout(4000)
@pytest.mark.skip
def test_get_by_role_locator(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    start = page.get_by_role("button", name = "start")
    start.click()
    page.wait_for_timeout(4000)
    stop = page.get_by_role("button", name = "STOP")
    expect(stop).to_have_text("STOP")
    page.wait_for_timeout(4000)
    stop.click()
    page.wait_for_timeout(4000)
    expect(start).to_have_text("START")
@pytest.mark.skip
def test_get_by_role_radio(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    radio = page.get_by_role("radio", name = "Female")
    radio.check()
    page.wait_for_timeout(4000)
    expect(radio).to_be_checked()

# get_by_text()

@pytest.mark.skip
def test_get_by_text_locator(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    page_name = page.get_by_text(" Automation Testing Practice ")
    expect(page_name).to_be_visible()
    print(page_name.text_content())

    start_button = page.get_by_text("Start")
    start_button.click()
    print("Start button clicked")
    page.wait_for_timeout(4000)
    expect(start_button).not_to_be_visible()
    expect(page.get_by_text("STOP")).to_be_visible()

# get_by_label
@pytest.mark.skip
def test_get_by_label(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # name = page.get_by_label("Name")

    # try :
    #     name.fill("Ashutosh")
    # except:
    #     print("Label or selector not found")

    # address = page.get_by_label("address")

    # address.fill("Bhubaneswar")

    # page.wait_for_timeout(5000)
    # try:
    #     x = address.input_value()  # Ref API -> class -> ElementHandle
    #     print(x)
    # except:
    #     print("Element not selected")

    # page.wait_for_timeout(4000)

    male = page.get_by_label("Male",exact=True)
    female = page.get_by_label("female")

    male.check()
    page.wait_for_timeout(3000)
    expect(male).to_be_checked()
    # expect(female).not_to_be_checked()
    female.check()
    page.wait_for_timeout(3000)
    expect(female).to_be_checked()
    # expect(male).not_to_be_checked()


# get_by_alt_text()
@pytest.mark.skip
def test_get_by_alt_text(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/")

    logo = page.get_by_alt_text("company-branding")
    expect(logo).to_be_visible()
    print(logo.get_attribute("alt"))
    page.wait_for_timeout(3000)

# get_by_title
@pytest.mark.skip
def test_get_by_title(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    
    expect(page.get_by_title("Home page link")).to_have_text("Home")

def test_get_by_place_holder(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/")

    username = page.get_by_placeholder("Username")
    username.fill("Admin")
    page.wait_for_timeout(3000)
    password = page.get_by_placeholder("Password")
    password.fill("admin123")
    page.wait_for_timeout(3000)
    print(username.input_value())
    page.get_by_role("button",name="Login").click()
    page.wait_for_timeout(4000)

    












