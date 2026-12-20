from playwright.sync_api import Page, expect

def test_auto_suggest(page:Page):
    page.goto('https://rahulshettyacademy.com/AutomationPractice/')

    page.wait_for_timeout(4000)

    input_box = page.locator('#autocomplete')

    input_box.click()
    input_box.press_sequentially("Ind",delay=800)

    suggestions = page.locator(".ui-autocomplete li") # box ku gote element baneili

    try:
        suggestions.first.wait_for(state='visible',timeout=4000) # wait karibi se box ra first elemnt visible houchi ki nahi
        suggestions.get_by_text('India',exact=True).click() # exact India click kariba
        page.wait_for_timeout(4000)
    except :
        print("No Element Found!")

    expect.soft(input_box).to_contain_text("India")   # soft assertion
    # expect(input_box).to_contain_text("Indonesia") # Hard assertion
    print(input_box.input_value())
