from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time
import logging

logger = logging.getLogger(__name__)

class ArcherService:
    """
    A class to interact with the Archer IRM application.
    """
    def __init__(self, url, username, password):
        """
        Initializes the ArcherService.
        """
        self.url = url
        self.username = username
        self.password = password
        self.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        self.wait = WebDriverWait(self.driver, 10)

    def login(self):
        """
        Logs in to the Archer IRM application.
        """
        logger.info(f"Navigating to {self.url}")
        self.driver.get(self.url)

        logger.info("Entering credentials...")
        # Find the username and password fields and enter the credentials.
        # NOTE: You will need to replace these placeholder IDs with the actual IDs from your Archer instance.
        username_field = self.wait.until(EC.presence_of_element_located((By.ID, "username_field_id")))
        password_field = self.driver.find_element(By.ID, "password_field_id")
        login_button = self.driver.find_element(By.ID, "login_button_id")

        username_field.send_keys(self.username)
        password_field.send_keys(self.password)

        logger.info("Clicking login button...")
        login_button.click()

        # It's a good practice to wait for a specific element to appear after login to confirm success.
        # NOTE: You should replace 'some_element_after_login_id' with an actual element ID.
        logger.info("Waiting for login to complete...")
        self.wait.until(EC.presence_of_element_located((By.ID, "some_element_after_login_id")))

    def create_field(self, field_name, description, field_type):
        """
        Creates a new field in the Archer IRM application.
        """
        logger.info("Navigating to the field creation page (placeholder)...")
        # NOTE: You will need to add the navigation logic to get to the field creation page.
        # This will likely involve a series of clicks after logging in.
        # For example:
        # self.wait.until(EC.presence_of_element_located((By.ID, "administration_menu"))).click()
        # self.wait.until(EC.presence_of_element_located((By.ID, "fields_submenu"))).click()
        # self.wait.until(EC.presence_of_element_located((By.ID, "add_new_field_button"))).click()

        logger.info(f"Filling out form for field: {field_name}")
        # Find the form fields and fill them out.
        # NOTE: You will need to replace these placeholder IDs with the actual IDs from your Archer instance.
        field_name_input = self.wait.until(EC.presence_of_element_located((By.ID, "field_name_input_id")))
        description_input = self.driver.find_element(By.ID, "description_input_id")
        field_type_dropdown = Select(self.driver.find_element(By.ID, "field_type_dropdown_id"))
        save_button = self.driver.find_element(By.ID, "save_button_id")

        field_name_input.send_keys(field_name)
        description_input.send_keys(description)
        field_type_dropdown.select_by_visible_text(field_type)

        logger.info("Clicking save button...")
        save_button.click()

        # It's a good practice to wait for a confirmation message or element to appear.
        # NOTE: You should replace 'confirmation_message_id' with an actual element ID.
        logger.info("Waiting for field creation to complete...")
        self.wait.until(EC.presence_of_element_located((By.ID, "confirmation_message_id")))

    def close(self):
        """
        Closes the browser.
        """
        self.driver.quit()
