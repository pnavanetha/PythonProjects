from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class BaseMasterPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    # Common click

    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    # Common Text Entry

    def enter_text(self,locator, value):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)

    # Common Record click

    def click_record(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    # Commom Modal wait

    def wait_for_modal(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    # Common record verification

    def verify_record_present(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        assert element.is_displayed()
        return True

    # common delete

    def click_delete(self, row_locator, delete_locator):
        row = self.wait.until(EC.presence_of_element_located(row_locator))
        delete_button = row.find_element(*delete_locator)
        self.wait.until(EC.element_to_be_clickable(delete_button))
        delete_button.click()

    # common delete verification

    def verify_record_deleted(self,locator):
        self.wait.until(EC.invisibility_of_element_located(locator))
        return True