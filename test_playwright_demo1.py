from playwright.sync_api import Page,expect

# Bydefault playwright executes on headless mode

def test_url(page:Page):
    # fixture - Reusable python objects/methods
    page.goto("https://testautomationpractice.blogspot.com/")
    # page.click()
    my_url = page.url

    # page.wait_for_timeout(7000) # 1000 millisecond = 1 second
    expect(page).to_have_url(my_url)
    
    print(my_url)
def test_title(page:Page):
    # fixture - Reusable python objects/methods
    page.goto("https://demowebshop.tricentis.com/")
    print(page.title())
    expect(page).to_have_title("Demo Web Shop")
    page.wait_for_timeout(5000)
    
    # print(page.title())
    

# --headed browser page will visible  by default chromium 
# --headed --browser firefox

# pytest filename.py -s --headed --browser firefox/webkit