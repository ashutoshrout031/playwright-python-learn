from playwright.sync_api import Page,expect


def test_checkbox(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    days = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']

    # checkboxes = []

    # for day in days:
    #     checkbox = page.get_by_label(day)
    #     checkboxes.append(checkbox)

    checkboxes = [page.get_by_label(day) for day in days]

    print("Total checkboxes:", len(checkboxes))

    for checkbox in checkboxes:
        checkbox.check()
        page.wait_for_timeout(1000)
        expect(checkbox).to_be_checked()


