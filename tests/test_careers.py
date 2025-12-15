import pytest
import config

from selenium.webdriver.common.by import By
from utils.driver_factory import *
from pages.careers_page import CareersPage
from pages.home_page import HomePage
from selenium.webdriver.support.ui import WebDriverWait
from time import sleep
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    d = get_driver()
    yield d
    d.quit()

def test_insider_one_base_page(driver):
    #Visit the website and check the main blocks
    page = HomePage(driver)
    page.open(config.BASE_URL)
    assert driver.title == "Insider One | #1 Platform for AI-Powered Customer Engagement"
    assert config.BASE_URL in driver.current_url, "Base URL did not match!"

def test_qa_career_options(driver):
    #Go to the careers website and click see all QA Jobs
    page = HomePage(driver)
    page.open(config.CARRERS_URL)
    career = CareersPage(driver)

    # Close cookies pop-up
    accept_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Accept All')]"))
    )
    accept_btn.click()

    # Go to open roles
    driver.find_element(*career.explore_open_roles_button).click()
    sleep(3)  # wait until the page scrolls down

    # Extend all the roles
    driver.find_element(*career.see_all_teams_button).click()
    sleep(10)  # wait until positions to be loaded

    # Go to open quality assurance positions
    driver.find_element(*career.open_positions_button).click()

    # Filter the location for İstanbul
    driver.find_element(*career.location_filter_button).click()
    driver.find_element(*career.istanbul_picker).click()

    # Check if the career role option is visible on the page
    career_role_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(career.role_check)
    )
    assert career_role_element.is_displayed(), "Career role option is not visible on the page"

    # Check if the team filter button is visible
    team_filter_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(career.team_filter_button)
    )
    assert team_filter_element.is_displayed(), "Team filter button is not visible on the page"

    # Go to the apply page
    driver.find_element(*career.apply_button).click()
    driver.find_element(*career.apply_for_this_job_button).click()

    # Check if the appliance page is visible
    resume_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(career.resume_check)
    )
    assert resume_element.is_displayed(), "Appliance is not visible on the page"
