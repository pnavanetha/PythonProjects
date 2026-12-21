
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class AccountProducerPage(BasePage):

    # --------------------------------
    # LOCATORS
    # --------------------------------

    ADD_BUTTON = (By.ID, "btnAdd")

    NAME_FIELD = (By.ID, "Name")
    PHONE_FIELD = (By.ID, "Phone")
    ADDRESS_FIELD = (By.ID, "MailingAddress")
    ADDRESS_CITY_FIELD = (By.ID, "MailingAddressCity")
    ADDRESS_STATE_FIELD = (By.ID, "MailingAddressState")
    ADDRESS_ZIP_FIELD = (By.ID, "MailingAddressZip")
    EMAIL_FIELD = (By.ID, "Email")
    FAX_FIELD = (By.ID, "Fax")

    SAVE_BUTTON = (By.ID, "SubmitAccountProducerform")
    NOTE_FIELD = (By.ID, "Note")
    UPDATE_BUTTON = (By.ID, "UpdateAccountProducerform")
    DELETE_BUTTON = (By.ID, "confirmOk")

    # --------------------------------
    # STATE MAPPING
    # --------------------------------

    STATE_MAPPING = {
        "Alabama": "AL",
        "Alaska": "AK",
        "Arizona": "AZ",
        "Arkansas": "AR",
        "California": "CA",
        "Colorado": "CO",
        "Connecticut": "CT",
        "Delaware": "DE",
        "Florida": "FL",
        "Georgia": "GA",
        "Hawaii": "HI",
        "Idaho": "ID",
        "Illinois": "IL",
        "Indiana": "IN",
        "Iowa": "IA",
        "Kansas": "KS",
        "Kentucky": "KY",
        "Louisiana": "LA",
        "Maine": "ME",
        "Maryland": "MD",
        "Massachusetts": "MA",
        "Michigan": "MI",
        "Minnesota": "MN",
        "Mississippi": "MS",
        "Missouri": "MO",
        "Montana": "MT",
        "Nebraska": "NE",
        "Nevada": "NV",
        "New Hampshire": "NH",
        "New Jersey": "NJ",
        "New Mexico": "NM",
        "New York": "NY",
        "North Carolina": "NC",
        "North Dakota": "ND",
        "Ohio": "OH",
        "Oklahoma": "OK",
        "Oregon": "OR",
        "Pennsylvania": "PA",
        "Rhode Island": "RI",
        "South Carolina": "SC",
        "South Dakota": "SD",
        "Tennessee": "TN",
        "Texas": "TX",
        "Utah": "UT",
        "Vermont": "VT",
        "Virginia": "VA",
        "Washington": "WA",
        "West Virginia": "WV",
        "Wisconsin": "WI",
        "Wyoming": "WY",
    }

    # --------------------------------
    # RECORD LOCATORS
    # --------------------------------

    def get_record_locator(self, name):
        return (
            By.XPATH,
            f"//tr[.//*[normalize-space()='{name}']]"
        )

    def get_record_name_locator(self, name):
        return (
            By.XPATH,
            f"//tr[.//*[normalize-space()='{name}']]"
            f"//*[normalize-space()='{name}']"
        )

    # --------------------------------
    # ADD FORM
    # --------------------------------

    def click_add(self):

        print("\nClicking Add button")

        self.click_element(self.ADD_BUTTON)

        self.wait.until(
            EC.visibility_of_element_located(self.NAME_FIELD)
        )

        print("Account Producer form opened")

    # --------------------------------
    # STATE DROPDOWN
    # --------------------------------

    def select_state(self, state_value):

        print(f"\nSelecting State: {state_value}")

        dropdown = self.wait.until(
            EC.presence_of_element_located(
                self.ADDRESS_STATE_FIELD
            )
        )

        selected_value = self.STATE_MAPPING.get(
            state_value, state_value
        )

        self.driver.execute_script(
            """
            const dropdown = arguments[0];
            dropdown.value = arguments[1];

            dropdown.dispatchEvent(
                new Event('change', { bubbles: true })
            );
            """,
            dropdown,
            selected_value
        )

        actual_value = dropdown.get_attribute("value")

        assert actual_value == selected_value, (
            f"State selection failed. "
            f"Expected: {selected_value}, "
            f"Actual: {actual_value}"
        )

        print(f"State selected successfully: {selected_value}")

    # --------------------------------
    # ENTER ACCOUNT PRODUCER DETAILS
    # --------------------------------

    def enter_account_details(self, data):

        print("\nEntering Account Producer details")

        self.enter_text(self.NAME_FIELD, data["name"])
        self.enter_text(self.EMAIL_FIELD, data["email"])
        self.enter_text(self.PHONE_FIELD, data["phone"])
        self.enter_text(self.FAX_FIELD, data["fax"])

        self.enter_text(
            self.ADDRESS_FIELD,
            data["address"]
        )

        self.enter_text(
            self.ADDRESS_CITY_FIELD,
            data["city"]
        )

        self.select_state(data["state"])

        self.enter_text(
            self.ADDRESS_ZIP_FIELD,
            data["zip"]
        )

        print("Account Producer details entered successfully")

    # --------------------------------
    # NOTES
    # --------------------------------

    def enter_notes(self, notes):

        print("\nEntering Notes")

        self.enter_text(self.NOTE_FIELD, notes)

        print("Notes entered successfully")

    # --------------------------------
    # SAVE
    # --------------------------------

    def click_save(self):

        print("\nClicking Save button")

        self.click_element(self.SAVE_BUTTON)

        print("Save button clicked")

    # --------------------------------
    # ADD OPERATION
    # --------------------------------

    def add_account_producer(self, data):

        print("\n========== ADD ACCOUNT PRODUCER ==========")

        self.click_add()

        self.enter_account_details(data)

        # Enter notes when supplied and available on the form.
        if data.get("notes"):
            note_elements = self.driver.find_elements(
                *self.NOTE_FIELD
            )

            if note_elements and note_elements[0].is_displayed():
                self.enter_notes(data["notes"])

        self.click_save()

        print("Account Producer added successfully")

    # --------------------------------
    # VERIFY RECORD
    # --------------------------------

    def verify_account_producer(self, name):

        print(f"\nVerifying Account Producer: {name}")

        record = self.wait.until(
            EC.visibility_of_element_located(
                self.get_record_name_locator(name)
            )
        )

        assert record.is_displayed(), (
            f"Account Producer not found: {name}"
        )

        print("Account Producer record verified successfully")

        return True

    # --------------------------------
    # OPEN EXISTING RECORD
    # --------------------------------

    def open_account_producer(self, name):

        print(f"\nOpening Account Producer: {name}")

        self.click_element(
            self.get_record_name_locator(name)
        )

        self.wait.until(
            EC.visibility_of_element_located(self.NAME_FIELD)
        )

        print("Account Producer edit form opened")

    # --------------------------------
    # UPDATE
    # --------------------------------

    def click_update(self):

        print("\nClicking Update button")

        self.click_element(self.UPDATE_BUTTON)

        print("Update button clicked")

    def update_account_producer(self, old_name, updated_data):

        print("\n========== UPDATE ACCOUNT PRODUCER ==========")

        self.open_account_producer(old_name)

        # Update Notes
        if updated_data.get("notes"):
            self.enter_notes(updated_data["notes"])

        # Update remaining fields
        self.enter_account_details(updated_data)

        # Save changes
        self.click_update()

        print("Account Producer updated successfully")

    # --------------------------------
    # DELETE
    # --------------------------------

    def delete_account_producer(self, name):

        print("\n========== DELETE ACCOUNT PRODUCER ==========")

        print(f"Deleting Account Producer: {name}")

        row = self.wait.until(
            EC.visibility_of_element_located(
                self.get_record_locator(name)
            )
        )

        # Locate the first cell containing the delete action.
        delete_cell = row.find_element(
            By.XPATH,
            "./td[1]"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            delete_cell
        )

        delete_cell.click()

        print("Delete action clicked")

        # Confirm deletion
        self.click_element(self.DELETE_BUTTON)

        print("Delete confirmation clicked")

    # --------------------------------
    # VERIFY DELETED RECORD
    # --------------------------------

    def verify_account_producer_deleted(self, name):

        print(f"\nVerifying deleted Account Producer: {name}")

        self.wait.until(
            EC.invisibility_of_element_located(
                self.get_record_locator(name)
            )
        )

        print("Account Producer deleted successfully")

        return True
