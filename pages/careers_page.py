from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class CareersPage(BasePage):
    explore_open_roles_button = (By.CSS_SELECTOR, ".inso-btn.inso-btn-m.inso-btn-primary.inso-rounded")
    see_all_teams_button = (By.CSS_SELECTOR, ".inso-btn.see-more")
    open_positions_button = (By.XPATH, "//div[@data-department='Quality Assurance']/div/a")
    location_filter_button = (By.XPATH, "//div[@aria-label='Filter by Location: All']")
    istanbul_picker = (By.XPATH, "//a[text()='Istanbul, Turkiye']")
    apply_button = (By.CSS_SELECTOR, ".posting-btn-submit.template-btn-submit.hex-color")
    role_check = (By.XPATH, "//h5[text()='Software Quality Assurance Engineer (Remote)']")
    team_filter_button = (By.XPATH, "//div[@aria-label='Filter by Team: Quality Assurance']")
    apply_for_this_job_button = (By.XPATH, "(//a[@class='postings-btn template-btn-submit hex-color'])[1]")
    resume_check = (By.CSS_SELECTOR, ".application-question.resume")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self, base_url):
        self.driver.get(base_url)