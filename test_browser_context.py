from playwright.sync_api import Playwright,expect
import pytest

@pytest.mark.skip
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

@pytest.mark.skip
def test_browser_context(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()   


    page.goto('https://testautomationpractice.blogspot.com/')
    page.on('popup', lambda popup:popup.wait_for_load_state())

    page.locator('#PopUp').click()

    page.wait_for_timeout(4000)

    all_popups = context.pages
    print("Number of popups",len(all_popups))

    for p in all_popups:
        p_url = p.url
        print(p.url.strip())
        if 'playwright' in p_url:
            p.locator('.getStarted_Sjon').click()
            page.wait_for_timeout(3000)
            expect(p).to_have_title('Installation | Playwright')
            print(p.title())
            p.close()

    context.close()
    browser.close()


# tab approach 1

def test_browser_context(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page() 

    page.goto('https://testautomationpractice.blogspot.com/')
    page.on('popup', lambda popup:popup.wait_for_load_state())
    
    page.locator('button:has-text("New Tab")').click()

    page.wait_for_timeout(4000)

    all_pages = context.pages
    print(all_pages)

    print("Number of pages",len(all_pages))

    print("Title of Parent page",all_pages[0].title())
    print("Title of Child1 page",all_pages[1].title())
    #print("Title of Child2 page",all_pages[2].title())

    child_page = all_pages[1]
    #child_page(n) = all_pages[n]

    print("Url of Child Page",child_page.url)
    description = child_page.locator('.description').text_content()
    print(description)
    expect(child_page.locator('.description')).to_contain_text('Automation Tutorials')
    context.close()
    browser.close()



