from playwright.sync_api import expect,Page

def test_dialog(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    page.wait_for_timeout(4000)
    # expect(page.locator('#alertBtn')).to_be_visible()
    # def handle_dialog(dialog):
    #     print(dialog.message)
    #     dialog.accept()

    # page.on("dialog",handle_dialog)

    page.on('dialog',lambda dialog:(print(dialog.message),dialog.accept("John")))
    

    page.locator('#promptBtn').click()
    # page.wait_for_event('dialog')
    page.wait_for_timeout(4000)
    text = page.locator('#demo')
    # expect(text).to_have_text("You pressed Cancel!")
    print(text.inner_text())






