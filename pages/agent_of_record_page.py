from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_master_page import BaseMasterPage


class AgentOfRecordPage(BaseMasterPage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    ADD_BUTTON = (By.ID, "btnAdd")
    NAME_FIELD = (By.ID, "Name")
    EMAIL_FIELD = (By.ID, "Email")
    PHONE_FIELD = (By.ID, "Phone")
    EXT_FIELD = (By.ID, "Extension")
    MOBILE_FIELD = (By.ID, "Mobile")
    SAVE_BUTTON = (By.ID, "SubmitServicingagentform")
    NOTE_FIELD = (By.ID, "Note")
    UPDATE_BUTTON = (By.ID, "UpdateServicingagentform")
    DELETE_BUTTON = (By.ID, "confirmOk")


    def click_add(self):
        print("\nClicking Add button")

        button = self.wait.until(
            EC.element_to_be_clickable(self.ADD_BUTTON)
        )

        button.click()

        self.wait.until(
            EC.visibility_of_element_located(self.NAME_FIELD)
        )

        print("Add form opened")

    def enter_text(self, locator, value, field_name):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

        element.clear()
        element.send_keys(str(value))

        print(f"{field_name} entered: {value}")


    def enter_account_details(self, data):
        print("\nEntering Agent of Record details")

        self.enter_text(
            self.NAME_FIELD, data["name"], "Name"
        )

        self.enter_text(
            self.EMAIL_FIELD, data["email"], "Email"
        )

        self.enter_text(
            self.PHONE_FIELD, data["phone"], "Phone"
        )

        self.enter_text(
            self.EXT_FIELD, data["ext"], "Extension"
        )
        self.enter_text(
            self.MOBILE_FIELD, data["phone"], "Mobile"
        )

        print("\nAll Agent of record details entered")

    def click_save(self):
        print("\nClicking Save button")

        button = self.wait.until(
            EC.element_to_be_clickable(self.SAVE_BUTTON)
        )

        button.click()

        print("Save button clicked")
    def click_update(self):
        print("\nClicking Update button")
        button = self.wait.until(
            EC.element_to_be_clickable(self.UPDATE_BUTTON)
        )

    def add_agent_of_record(self, data):
        self.click_add()
        self.enter_account_details(data)
        self.click_save()

    def verify_agent_of_record(self, agent_name):
        print(f"\nVerifying Agent of Record: {agent_name}")

        # Wait until the record is visible in the table
        record = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{agent_name}')]")
            )
        )

        assert record.is_displayed(), (
            f"Agent of Record '{agent_name}' was not displayed"
        )

        print(f"Agent of Record verified successfully: {agent_name}")
        return True

    def update_agent_of_record(self, existing_name, updated_data):
        print(f"\nUpdating Agent of Record: {existing_name}")

        # 1. Locate existing record by name
        agent_record = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//span[contains(@class,'servicingagent') "
                    f"and normalize-space()='{existing_name}']"
                )
            )
        )

        # 2. Click existing record name
        agent_record.click()

        print("\nAgent Record clicked")

        # 3. Wait for Add/Edit popup
        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "ServicingAgentAddEditModal")
            )
        )

        print("\nUpdate popup opened")

        # 4. Wait for Name field
        self.wait.until(
            EC.visibility_of_element_located(self.NAME_FIELD)
        )

        # 5. Update Name
        name_field = self.wait.until(
            EC.element_to_be_clickable(self.NAME_FIELD)
        )
        name_field.clear()
        name_field.send_keys(updated_data["name"])

        # 6. Update Email
        email_field = self.driver.find_element(*self.EMAIL_FIELD)
        email_field.clear()
        email_field.send_keys(updated_data["email"])

        # 7. Update Phone
        phone_field = self.driver.find_element(*self.PHONE_FIELD)
        phone_field.clear()
        phone_field.send_keys(updated_data["phone"])

        # 8. Update Extension
        ext_field = self.driver.find_element(*self.EXT_FIELD)
        ext_field.clear()
        ext_field.send_keys(updated_data["ext"])

        # 9. Update Mobile
        mobile_field = self.driver.find_element(*self.MOBILE_FIELD)
        mobile_field.clear()
        mobile_field.send_keys(updated_data["mobile"])

        # Notes
        note_field = self.driver.find_element(*self.NOTE_FIELD)
        note_field.clear()
        note_field.send_keys(updated_data["notes"])

        # 10. Click Save
        self.driver.find_element(*self.UPDATE_BUTTON).click()

        print("\nAgent of Record Updated Successfully")

    def delete_agent_of_record(self, agent_name):
        print(f"\nDeleting Agent of Record: {agent_name}")

        # 1. Locate the matching record row
        record_row = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//tr[.//span[contains(@class,'servicingagent') "
                    f"and normalize-space()='{agent_name}']]"
                )
            )
        )

        # 2. Locate the first column containing the Delete icon
        delete_cell = record_row.find_element(
            By.XPATH,
            "./td[1]"
        )


        # 3. Click Delete icon
        self.wait.until(
            EC.element_to_be_clickable(delete_cell)
        )

        delete_cell.click()
        conformatio_delete = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID, "confirmOk"


                )
            )
        )

        # 2. Click existing record name
        conformatio_delete.click()


        print("\nDelete action clicked")

        # Confirmation handling will be added after identifying
        # the confirmation popup in your application.


    def verify_agent_record_deleted(self, agent_name):
        print(f"\nVerifying deleted record: {agent_name}")

        locator = (
            By.XPATH,
            f"//span[contains(@class,'servicingagent') "
            f"and normalize-space()='{agent_name}']"
        )

        self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

        print("\nAgent of Record deleted successfully")

        return True




