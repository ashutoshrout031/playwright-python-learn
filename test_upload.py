from playwright.sync_api import Page,expect

def test_uploadfiles(page:Page):

    page.goto("https://testautomationpractice.blogspot.com/")

    # Single File upload
    # page.locator("#singleFileInput").set_input_files(r"Files\samp2.txt")
    # page.locator('button:has-text("Upload Single File")').click()

    # expect(page.locator('#singleFileStatus')).to_contain_text("samp2.txt")
    # text = page.locator('#singleFileStatus').inner_text()
    # print(text)

    page.wait_for_timeout(3000)

    # Multiple File upload

    files = [r"Files\samp2.txt",r"Files\sample1.txt"]
    page.locator("#multipleFilesInput").set_input_files(files)
    page.locator('button:has-text("Upload Multiple Files")').click()

    filestatus = page.locator('#multipleFilesStatus')
    expect(filestatus).to_contain_text('samp2.txt')
    expect(filestatus).to_contain_text('sample1.txt')

    print(filestatus.all_inner_texts())
    page.wait_for_timeout(3000)




    # Files\samp2.txt  # Relative path 
    # D:\LetsLearnTogether\Python-pytest-playwright\Files\samp2.txt fullpath 