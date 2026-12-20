from playwright.sync_api import Playwright,expect

def test_browser_context(playwright:Playwright):
    # chromium = playwright.chromium
    # browser = chromium.launch()

    # context = browser.new_context()

    # page = context.new_page()

    # page.goto('https://testautomationpractice.blogspot.com/')

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page1 = context.new_page()
    page2 = context.new_page()

    # pagen = context.new_page()

    page1.goto('https://testautomationpractice.blogspot.com/')
    print(page1.title())
    page1.wait_for_timeout(4000)
    page2.goto('https://www.pavantestingtools.com/')
    print(page2.title())

