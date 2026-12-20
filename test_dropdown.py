from playwright.sync_api import Page,expect


def test_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")


    # Single Select Dropdown
    # page.get_by_label("Country:").select_option("India")
    # page.wait_for_timeout(3000)

    # page.locator("#country").select_option(value="China")
    # page.locator("#country").select_option(index=2)
    # page.wait_for_timeout(3000)

    # selected_option = page.locator("#country").input_value()
    # print("Selected option:", selected_option)
    # print("Selected option:", page.locator("#country").text_content())
    # expect(page.locator("#country")).to_have_value("uk")

    # Multiple Select Dropdown

    # page.locator("#colors").select_option(["red", "green", "blue"])  # select by value
    # page.locator("#colors").select_option(value=["red", "green", "blue"])  
    
    # page.locator("#colors").select_option(["Red","Yellow","Blue"])  # select by label
    # page.locator("#colors").select_option(label=["Red","Yellow","Blue"])

    page.locator("#colors").select_option(index=[0,6])  # select by index

    page.wait_for_timeout(3000)

    print(page.locator("#colors").count())
    print(page.locator("#colors>option").count())

