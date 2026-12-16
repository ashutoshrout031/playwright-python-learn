from playwright.sync_api import Page, expect

# https://rahulshettyacademy.com/AutomationPractice/ 


# def test_sample(page:Page):
#     page.goto("https://testautomationpractice.blogspot.com/")
#     page.wait_for_timeout(4000)

#     def hander_dialog(dialog):
#         print(f"Dialog message:", dialog.message)
#         dialog.accept()

#     page.on("dialog", hander_dialog)
#     page.get_by_text("Simple Alert").click()
#     page.wait_for_timeout(5000)

# def test_sample(playwright):
#     browser = playwright.chromium.launch(headless=False)
#     context = browser.new_context() 
#     page = context.new_page()
#     page.goto("https://testautomationpractice.blogspot.com/")
#     page.wait_for_timeout(4000)

#     # def hander_dialog(dialog):
#     #     print(f"Dialog message:", dialog.message)
#     #     dialog.accept()

#     # page.on("dialog", hander_dialog)
#     # page.on("dialog", lambda dialog: print(f"Dialog message: {dialog.message}") or dialog.accept())
#     page.on("dialog", lambda dialog: (print(f"Dialog message: {dialog.message}") , dialog.accept()))
#     page.get_by_text("Confirmation Alert").click()
#     page.wait_for_timeout(5000)
#     # text = page.locator("#demo").text_content()
#     text = page.locator("#demo").inner_text()
#     print(f"Text after confirmation alert: {text}")


def test_sample(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as popup_info:
        page.get_by_text("Free Access to InterviewQues/ResumeAssistance/Material").click()
        
    popup = popup_info.value
    popup.wait_for_load_state()
    popup_title = popup.title()
    print(f"Popup title: {popup_title}")
    text = popup.locator('.red').text_content()
    # print(f"Text in popup: {text}")
    expect.soft(popup.locator('.red')).to_contain_text("mentor@rahulshetty.com")
    # expect(popup.locator('.red')).to_contain_text("mentor@rahulshetty.com")
    print(f"Text in popup: {text}")



# from playwright.sync_api import sync_playwright, TimeoutError

# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     page.goto("YOUR_URL")

#     input_box = page.locator("#autocomplete")
#     input_box.click()
#     input_box.press_sequentially("Ind", delay=100)

#     # Suggestion list ke container ka locator (apne page ke hisaab se badal lena)
#     suggestions = page.locator("ul.ui-autocomplete li")

#     try:
#         # Max 3 second wait karo ki koi suggestion aata hai ya nahi
#         suggestions.first.wait_for(state="visible", timeout=3000)

#         # Exact match select karo (taaki "India" ki jagah "Indonesia" click na ho)
#         suggestions.get_by_text("India", exact=True).click()
#         print("Suggestion select ho gaya!")

#     except TimeoutError:
#         print("Koi suggestion dropdown nahi aaya — aage badh rahe hain.")

#     browser.close()











 # Pytest soft assertion


    # def test_user_profile(check):
    # user = {"name": "Rohan", "age": 25, "role": "QA"}

    # with check:
    #     assert user["name"] == "Amit"  # Fails, but test continues

    # with check:
    #     assert user["age"] == 30       # Fails, also recorded

    # with check:
    #     assert user["role"] == "QA"    # Passes

    # or 

#     from pytest_check import check


# def test_api_response():
#     status_code = 404
#     body = {"message": "Not Found"}

#     check.equal(status_code, 200, "Expected 200 OK")
#     check.is_in("data", body, "Missing 'data' key")


