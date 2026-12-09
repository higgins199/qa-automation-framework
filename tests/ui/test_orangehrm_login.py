from playwright.sync_api import Page, expect

website = "https://opensource-demo.orangehrmlive.com"


def login(page: Page, username, password):
    page.goto(website)
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
    page.click("button[type='submit']")


def test_valid_login(page: Page):
    login(page, "Admin", "admin123")
    expect(page).to_have_url(website + "/web/index.php/dashboard/index")


def test_invalid_login(page: Page):
    login(page, "Admin", "wrong_password")
    expect(page.locator(".oxd-alert-content-text")).to_have_text("Invalid credentials")