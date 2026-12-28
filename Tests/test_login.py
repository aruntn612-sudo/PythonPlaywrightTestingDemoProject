import re

import allure
import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from Utils.test.TestdataReader import load_test_data

TEST_DATA = load_test_data()

VALID_CREDENTIALS = TEST_DATA["login"]["valid_creadentials"]

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.TC_01
@pytest.mark.Login_01
@allure.severity(allure.severity_level.CRITICAL)
@allure.story("Valid Login")
def test_valid_login(login_page: LoginPage):
    """Test Case: TC_01 - Valid Login Test"""
    login_page.navigate("/practice-test-login/")
    login_page.login(
        VALID_CREDENTIALS["username"],
        VALID_CREDENTIALS["password"],
    )
    
    expect(login_page.page).to_have_url(
        re.compile(r"practicetestautomation\.com/logged-in-successfully/")
    )
    expect(
        login_page.page.get_by_text(
            re.compile(r"Congratulations|successfully logged in", re.IGNORECASE)
        )
    ).to_be_visible()
    expect(
        login_page.page.get_by_role("link", name="Log out")
    ).to_be_visible()
    expect(login_page.success_heading).to_be_visible()

INVALID_CREDENTIALS = TEST_DATA["login"]["Invalid_creadentials"]

@pytest.mark.regression
@pytest.mark.TC_02
@pytest.mark.Login_02
@allure.severity(allure.severity_level.CRITICAL)
@allure.story("Invalid Login")
@pytest.mark.parametrize("credentials", INVALID_CREDENTIALS)
def test_invalid_login(login_page: LoginPage, credentials: dict):
    """Test Case: TC_02 - Invalid Login Test"""
    login_page.navigate("/practice-test-login/")
    login_page.login(
        credentials["username"],
        credentials["password"],
    )

    expect(login_page.page.locator("#error")).to_have_text(
        credentials["expected_error"]
    )
