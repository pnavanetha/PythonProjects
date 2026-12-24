from operator import contains

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CarrierPage(BasePage):

    # --------------------------------
    # LOCATORS
    # --------------------------------

    ADD_BUTTON = (By.ID, "btnAddpcode")
    NAME_FIELD = (By.ID, "CompanyName")
    STATEOFDOMICILE = (By.ID, "StateOfDomicile")
    GROUPCODE = (By.ID, "GroupCode")
    FEINNUMBER = (By.ID, "FEINNumber")
    WEBSITEADDRESS = (By.ID, "divwebsiteAdd")
    PHONE = (By.ID, "Phone")
    ADDRESS_FIELD = (By.ID, "Address")
    ADDRESS_CITY_FIELD = (By.ID, "City")
    ADDRESS_STATE_FIELD = (By.ID, "ddlStateCarrier")
    ADDRESS_ZIP_FIELD = (By.ID, "ZIP")
    SAVE_BUTTON = (By.ID, "btnCarriersave")
    NOTE_FIELD = (By.ID, "Note")
    UPDATE_BUTTON = (By.ID, "btnUpdate")
    DELETE_BUTTON = (By.ID, "confirmOk")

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
            f"//tr[.//span[contains(@class,'payeeCode') "
            f"and translate(normalize-space(.), "
            f"'abcdefghijklmnopqrstuvwxyz', "
            f"'ABCDEFGHIJKLMNOPQRSTUVWXYZ')='{name.upper()}']]"
        )

    def get_record_name_locator(self, name):

        return (
            By.XPATH,
            f"//span[contains(@class,'payeeCode') "
            f"and translate(normalize-space(.), "
            f"'abcdefghijklmnopqrstuvwxyz', "
            f"'ABCDEFGHIJKLMNOPQRSTUVWXYZ')='{name.upper()}']"
        )


    def click_add(self):

        print("\nClicking Add button")

        self.click_element(self.ADD_BUTTON)

        self.wait.until(
            EC.visibility_of_element_located(self.NAME_FIELD)
        )

        print("Payee Code form opened")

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

    def enter_payeecode_details(self, data):

        print("\nEntering Payee Code details")

        self.enter_text(self.NAME_FIELD, data["name"])

        self.enter_text(self.ADDRESS_FIELD,data["address"])
        self.enter_text(self.ADDRESS_CITY_FIELD,data["city"])
        self.select_state(data["state"])
        self.enter_text(self.ADDRESS_ZIP_FIELD,data["zip"])

        print("Payee Code details entered successfully")

    def enter_notes(self, notes):

        print("\nEntering Notes")
        self.enter_text(self.NOTE_FIELD, notes)
        print("Notes entered successfully")

    def click_save(self):
        print("\nClicking Save button")
        self.click_element(self.SAVE_BUTTON)
        print("Save button clicked")

    def add_payee_code(self, data):

        print("\n========== ADD Payee Code ==========")

        self.click_add()
        self.enter_payeecode_details(data)
        # Enter notes when supplied and available on the form.
        if data.get("notes"):
            note_elements = self.driver.find_elements(
                *self.NOTE_FIELD
            )

            if note_elements and note_elements[0].is_displayed():
                self.enter_notes(data["notes"])

        self.click_save()

        print("Payee Code added successfully")

    def verify_payee_code(self, payee_name):

        print(f"\nVerifying Payee Code: {payee_name}")

        record_locator = self.get_record_name_locator(payee_name)

        record = self.wait.until(
            EC.visibility_of_element_located(record_locator)
        )

        actual_name = record.text.strip()

        assert actual_name.upper() == payee_name.upper(), (
            f"Payee Code verification failed. "
            f"Expected: {payee_name.upper()}, "
            f"Actual: {actual_name}"
        )

        print(f"Payee Code verified successfully: {actual_name}")

        return True

    def open_payee_code(self, name):

        print(f"\nOpening Payee Code: {name}")

        self.click_element(
            self.get_record_name_locator(name)
        )

        self.wait.until(
            EC.visibility_of_element_located(self.NAME_FIELD)
        )

        print("Payee Code edit popup opened")

    def click_update(self):

        print("\nClicking Update button")

        self.click_element(self.UPDATE_BUTTON)

        print("Update button clicked")

    def update_payee_code(self, old_name, updated_data):

        print("\n========== UPDATE Payee Code==========")

        self.open_payee_code(old_name)
        # Update Notes
        if updated_data.get("notes"):
            self.enter_notes(updated_data["notes"])

        # Update remaining fields
        self.enter_payeecode_details(updated_data)

        # Save changes
        self.click_update()

        print("Payee Code updated successfully")

    def delete_payee_code(self, name):

        print("\n========== DELETE Payee Code ==========")

        print(f"Deleting Payee Code: {name}")

        row = self.wait.until(EC.visibility_of_element_located(self.get_record_locator(name))
        )
        delete_cell = row.find_element(By.XPATH,"./td[1]")

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",delete_cell
        )
        delete_cell.click()
        print("Delete action clicked")

        self.click_element(self.DELETE_BUTTON)

        print("Delete confirmation clicked")

    # --------------------------------
    # VERIFY DELETED RECORD
    # --------------------------------

    def verify_payee_code_deleted(self, name):

        print(f"\nVerifying deleted Payee Code: {name}")

        self.wait.until(EC.invisibility_of_element_located(self.get_record_locator(name))
        )

        print("Payee Codedeleted successfully")

        return True
