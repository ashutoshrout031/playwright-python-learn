from playwright.sync_api import Page,expect


def test_css_selector(page:Page):
    # page.goto("https://testautomationpractice.blogspot.com/")
    

    # css locator by id(#)

    # name = page.locator("#name")
    # email = page.locator("#email")
    # phone_no = page.locator("#phone")

    # name.fill("Shubham")
    # page.wait_for_timeout(3000)
    # email.fill("shubham@example.com")
    # page.wait_for_timeout(3000)
    # phone_no.fill("8943322149")
    # page.wait_for_timeout(3000)

    page.goto("https://demowebshop.tricentis.com/")
    expect(page.locator(" img[alt='Tricentis Demo Web Shop']")).to_be_visible()

    # el1 = page.locator('.product-item[data-productid="2"]')
    # print(page.locator(".product-title a[href*='computer']").nth(2).text_content())
    # computer = page.locator("h2>a[href*='computer']").last
    # computer.click()
    page.wait_for_timeout(4000)


    # page.locator(".product-title a[href*='computer']").nth(2).click()  # n starts from 0, so 2 means 3rd element
    # page.wait_for_timeout(3000)
    
    # text = page.locator(".product-name h1[itemprop*='name']")
    # print("Raw text:", text.text_content())
    # print(text.text_content().strip())
    # expect(text).to_contain_text("Build your own expensive computer")

    # expect(page.locator(".product-name h1[itemprop*='name']")).to_have_text("Build your own expensive computer") #Notworking

    computer = page.locator(".product-item").filter(has_text ="Simple Computer")
    page.wait_for_timeout(4000)
    computer.get_by_role("button").click()
    page.wait_for_timeout(4000)
    
    """first
    last
    nth()
"""



