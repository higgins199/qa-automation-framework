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

def login_as_admin(page: Page):
    login(page, "Admin", "admin123")
    expect(page).to_have_url(website + "/web/index.php/dashboard/index")


def test_open_pim_page(page: Page):
    login_as_admin(page)
    page.get_by_role("link", name="PIM").click()
    expect(page).to_have_url(website + "/web/index.php/pim/viewEmployeeList")


def test_open_admin_page(page: Page):
    login_as_admin(page)
    page.get_by_role("link", name="Admin").click()
    expect(page).to_have_url(website + "/web/index.php/admin/viewSystemUsers")

def test_empty_login(page: Page):
    login(page, "", "")
    expect(page.locator(".oxd-input-field-error-message").first).to_have_text("Required")


def test_add_employee(page: Page):
    login_as_admin(page)
    page.goto(website + "/web/index.php/pim/addEmployee")
    page.fill("input[name='firstName']", "Ibrahim")
    page.fill("input[name='lastName']", "Tester")
    page.click("button[type='submit']")
    expect(page.get_by_text("Successfully Saved").first).to_be_visible()

def test_add_employee_without_first_name(page: Page):
    login_as_admin(page)
    page.goto(website + "/web/index.php/pim/addEmployee")
    page.fill("input[name='lastName']", "Tester")
    page.click("button[type='submit']")
    expect(page.locator(".oxd-input-field-error-message").first).to_have_text("Required")