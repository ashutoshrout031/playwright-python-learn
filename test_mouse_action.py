from playwright.sync_api import Page,expect
import pytest

@pytest.mark.skip
def test_mouse_action(page:Page):

    page.goto("https://testautomationpractice.blogspot.com/")

    page.wait_for_timeout(4000)

    hover_btn = page.get_by_text('Point Me')

    hover_btn.hover()

    # laptop = page.locator(".dropdown-content a:nth-child(2)")   #nth-child() starts from 1 css property
    laptop = page.locator(".dropdown-content a").nth(1)  # nth() index starts from 0  playwright property

    laptop.hover()

    page.wait_for_timeout(5000)
@pytest.mark.skip
def test_mouse_doubble_click(page:Page):

    page.goto("https://testautomationpractice.blogspot.com/")

    page.wait_for_timeout(4000)

    btn_copy = page.get_by_text('Copy Text')
    btn_copy.dblclick()
    page.wait_for_timeout(4000)
    expect(page.locator('#field2')).to_have_value('Hello World!')

    page.wait_for_timeout(4000)
@pytest.mark.skip
def test_mouse_right_click(page:Page):
    page.goto('https://swisnl.github.io/jQuery-contextMenu/demo.html')
    page.wait_for_timeout(3000)

    button = page.locator('.context-menu-one')

    button.click(button='right') # left button='left' click()-> by default parameter is left
    page.wait_for_timeout(3000)

def test_mouse_drag_drop(page:Page):

    page.goto("https://testautomationpractice.blogspot.com/")

    source = page.locator('#draggable')
    target = page.locator('#droppable')

    # Approach1 : manual drag using hover()
    # source.hover()
    # page.mouse.down()

    # page.wait_for_timeout(3000)
    # target.hover()
    # page.mouse.up()

    # page.wait_for_timeout(4000)

    # Approch2 : 

    source.drag_to(target)

    page.wait_for_timeout(3000)

