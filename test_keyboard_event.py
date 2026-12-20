from playwright.sync_api import Page, expect


def test_keyboard_event(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(4000)

    input1 = page.locator("#name")

    # input1.focus()

    # page.keyboard.insert_text("Satyam Samanta")

    # page.keyboard.press("Control+A")  # Select all text
    # page.wait_for_timeout(3000)
    # page.keyboard.press("Control+C")  # Copy selected text
    # page.wait_for_timeout(3000)
    # page.keyboard.press("Tab")  # Navigate to the next input field
    # page.wait_for_timeout(3000)
    # page.keyboard.press("Control+V")  # Paste copied text
    # page.wait_for_timeout(4000)
    input1.press_sequentially("Satyam Samanta", delay=1000)  # Type text with a delay of 1000 milliseconds between each character
    page.wait_for_timeout(4000)
    text = input1.input_value()
    print(f"Text in input field: {text}")

