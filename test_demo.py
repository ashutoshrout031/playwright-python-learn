import pytest

# def test_example():
#     print ("Hello World")

# def test_example2():
#     print("This is a second test case")

# def test_example3():
#     print("This is a third test case")

# class TestDemo:
#     def test_example(self):
#         print ("Hello World")

#     def test_example2(self):
#         print("This is a second test case")

#     def test_example3(self):
#         print("This is a third test case")

# except 




# def test_case1():
#     # assert 1 + 1 ==2

# def test_case2():
#     # assert 2 * 2 == 5

from playwright.sync_api import Page,expect

def test_url(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/")
    my_url = page.url
    print(my_url)