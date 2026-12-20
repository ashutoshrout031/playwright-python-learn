from playwright.sync_api import Page, expect


def test_xpath_locator(page: Page):
    # page.goto("https://testautomationpractice.blogspot.com/")

    # xpath locator by id

    # starts withh // ,ex - //tagname[@attribute='value'] tagname is mandatory
    # name = page.locator("//input[@id='name']")
    # email = page.locator("//input[@id='email']")
    # phone_no = page.locator("//input[@id='phone']")

    # name.fill("Shubham")
    # page.wait_for_timeout(3000)
    # email.fill("subham@example.com")
    # page.wait_for_timeout(3000)
    # phone_no.fill("8943322149")
    # page.wait_for_timeout(3000)

    # Xpath operator - or, and, contains(), starts-with(), text(), last(), first(), nth()

    #//tagname[@attribute1 = 'value' and @attribute2='value'] 
    #//tagname[@attribute1 = 'value' or @attribute2='value'] 
    # button = page.locator("//button[@name='start' or @name='stop']")

    # button.click()
    # page.wait_for_timeout(3000)
    # print(button.text_content())
    # button.click()
    # page.wait_for_timeout(3000)
    # print(button.text_content())

    #//tagname[contains(@attribute,'value')]

    # page.goto("https://demowebshop.tricentis.com/")
    # expect(page.locator(" img[alt='Tricentis Demo Web Shop']")).to_be_visible()

    # contains() just like to select partial characters from the attribute value, it is case sensitive

    # computer = page.locator("//h2/a[contains(@href,'computer')]")
    # print(computer.count())

    # starts-with() - //tagname[starts-with(@attribute,'value')] first few characters of the attribute value should match

    # register = page.locator("//a[starts-with(@href,'/reg')]")
    # register.click()
    # page.wait_for_timeout(4000)

    # title = page.locator("//div[contains(@class,'page-title')]/h1")
    # print(title.text_content())
    # page.wait_for_timeout(4000)


    # text() - //tagname[text()='value'] - exact match of the text value
    page.goto("https://testautomationpractice.blogspot.com/")
    button = page.locator("//button[text()='START'or text()='STOP']")
    button.click()
    print(button.text_content())
    page.wait_for_timeout(3000)

    gender = page.locator("//label[contains(text(),'Fe')]")
    gender.click()
    page.wait_for_timeout(3000)
    expect(gender).to_be_checked()









