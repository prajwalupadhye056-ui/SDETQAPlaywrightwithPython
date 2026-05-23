
from playwright.sync_api import Page, expect


def test_verifyPageUrl(page:Page):
    page.goto("https://www.automationpractice.pl/index.php") #passing url

    myurl=page.url
    print("Url of the application is: ",myurl) #printing url of the application
    expect(page).to_have_url("https://www.automationpractice.pl/index.php") #expected url

def test_verifyPageTitle(page:Page):
    page.goto("https://www.automationpractice.pl/index.php") #passing url

    mytitle=page.title()
    print("Title of the application is: ",mytitle) #printing title of the application

    expect(page).to_have_title("My Shop") #expected title





