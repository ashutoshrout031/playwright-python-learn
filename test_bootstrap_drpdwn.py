from playwright.sync_api import Page, expect



def test_btsrp_drpdwn(page:Page):
    # Login to the page

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.wait_for_timeout(4000)
    page.locator("input[placeholder='Username']").fill("Admin")
    page.locator("input[placeholder='Password']").fill("admin123")
    page.locator('button[type="submit"]').click()

    page.wait_for_timeout(5000) # bad practice
    expect(page.get_by_alt_text('client brand banner')).to_be_visible()

    # Navigate to PIM
    page.get_by_text('PIM').click()

    page.wait_for_timeout(5000)

    # Activate dropdown lists
    page.locator("form i").nth(2).click()
    page.wait_for_timeout(3000)

    options = page.locator("div[role='listbox'] span")  # bootstrap dropdown

    print("Number of options:", options.count())

    page.wait_for_timeout(3000)
    options.filter(has_text="Financial Analyst").click()
    # locator.filter(has_text="string")
    

    # print("Options:")
    # for i in range(options.count()):
    #     print(options.nth(i).text_content().strip())
    #     if options.nth(i).text_content().strip() == "Content Specialist":
    #         options.nth(i).click()
    #         break

    page.wait_for_timeout(3000)
    expect(page.locator(".oxd-select-text").nth(2)).to_have_text("Financial Analyst")
