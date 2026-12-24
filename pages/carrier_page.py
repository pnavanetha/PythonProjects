from operator import contains

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class CarrierPage(BasePage):
    # LOCATORS
    ADD_BUTTON = (By.ID, "btnAddpcode")
    NAME_FIELD = (By.ID, "CompanyName")
    STATEOFDOMICILE = (By.ID, "StateOfDomicile")
    GROUPCODE = (By.ID, "GroupCode")
    FEINNUMBER = (By.ID, "FEINNumber")
    WEBSITEADDRESS = (By.ID, "divwebsiteAdd")
    PHONE = (By.ID, "Phone")
    ADDRESS_FIELD = (By.ID, "Address")
    ADDRESS_CITY_FIELD = (By.ID, "City")
    ADDRESS_STATE_FIELD = (By.ID, "State")
    ADDRESS_STATE_DROPDOWN = (
        By.XPATH,
        "//div[@id='ddlStateCarrier']//button[contains(@class,'dropdown-toggle')]"
    )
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
            f"//tr[.//span[contains(@class,'carrier') "
            f"and translate(normalize-space(.), "
            f"'abcdefghijklmnopqrstuvwxyz', "
            f"'ABCDEFGHIJKLMNOPQRSTUVWXYZ')='{name.upper()}']]"
        )

    def get_record_name_locator(self, name):

        return (
            By.XPATH,
            f"//span[contains(@class,'carrier') "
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

        print("Carrier form opened")

    def select_state(self, state_value):

        print(f"\nSelecting Address State: {state_value}")

        # Convert full state name to abbreviation
        selected_value = self.STATE_MAPPING.get(
            state_value, state_value
        )

        dropdown = self.wait.until(
            EC.presence_of_element_located(
                self.ADDRESS_STATE_FIELD
            )
        )

        # Verify that the required option exists
        option_exists = self.driver.execute_script(
            """
            const select = arguments[0];
            const value = arguments[1];

            return Array.from(select.options)
                .some(option => option.value === value);
            """,
            dropdown,
            selected_value
        )

        assert option_exists, (
            f"State option not found: {selected_value}"
        )

        # Select state and notify Bootstrap Select
        self.driver.execute_script(
            """
            const select = arguments[0];
            const value = arguments[1];

            select.value = value;

            if (window.jQuery &&
                window.jQuery.fn.selectpicker) {

                window.jQuery(select).selectpicker('val', value);

            } else {

                select.dispatchEvent(
                    new Event('change', { bubbles: true })
                );
            }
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

        print(
            f"Address State selected successfully: {actual_value}"
        )

    def enter_carrier_details(self, data):

        print("\nEntering Carrier Details")

        self.enter_text(self.NAME_FIELD, data["name"])
        self.enter_text(self.STATEOFDOMICILE, data["statedomicile"])
        self.enter_text(self.GROUPCODE, data["groupcode"])
        self.enter_text(self.WEBSITEADDRESS, data["websiteaddress"])
        self.enter_text(self.PHONE, data["phone"])

        self.enter_text(self.ADDRESS_FIELD, data["address"])
        self.enter_text(self.ADDRESS_CITY_FIELD, data["city"])

        # Select state abbreviation
        self.select_state(data["state"])

        self.enter_text(self.ADDRESS_ZIP_FIELD, data["zip"])

        print("Carrier details entered successfully")

    def enter_notes(self, notes):

        print("\nEntering Notes")
        self.enter_text(self.NOTE_FIELD, notes)
        print("Notes entered successfully")

    def click_save(self):
        print("\nClicking Save button")
        self.click_element(self.SAVE_BUTTON)
        print("Save button clicked")

    def add_carrier(self, data):

        print("\n========== ADD Carrier ==========")

        self.click_add()
        self.enter_carrier_details(data)
        # Enter notes when supplied and available on the form.
        if data.get("notes"):
            note_elements = self.driver.find_elements(
                *self.NOTE_FIELD
            )

            if note_elements and note_elements[0].is_displayed():
                self.enter_notes(data["notes"])

        self.click_save()

        print("Carrier added successfully")

    def verify_carrier(self, carrier_name):

        print(f"\nVerifying Carrier: {carrier_name}")

        record_locator = self.get_record_name_locator(carrier_name)

        record = self.wait.until(
            EC.visibility_of_element_located(record_locator)
        )

        actual_name = record.text.strip()

        assert actual_name.upper() == carrier_name.upper(), (
            f"Carrier Code verification failed. "
            f"Expected: {carrier_name.upper()}, "
            f"Actual: {actual_name}"
        )

        print(f"Carrier verified successfully: {actual_name}")

        return True

    def open_carrier(self, name):

        print(f"\nOpening Carrier: {name}")

        self.click_element(
            self.get_record_name_locator(name)
        )

        self.wait.until(
            EC.visibility_of_element_located(self.NAME_FIELD)
        )

        print("Carrier edit popup opened")

    def click_update(self):

        print("\nClicking Update button")

        self.click_element(self.UPDATE_BUTTON)

        print("Update button clicked")

    def update_carrier(self, old_name, updated_data):

        print("\n========== UPDATE Carrier==========")

        self.open_carrier(old_name)
        # Update Notes
        if updated_data.get("notes"):
            self.enter_notes(updated_data["notes"])

        # Update remaining fields
        self.enter_carrier_details(updated_data)

        # Save changes
        self.click_update()

        print("Carrier updated successfully")

    def delete_carrier(self, name):

        print("\n========== DELETE Carrier ==========")

        print(f"Deleting Carrier: {name}")

        row = self.wait.until(EC.visibility_of_element_located(self.get_record_locator(name))
        )
        delete_cell = row.find_element(By.XPATH,"./td[1]")

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",delete_cell
        )
        delete_cell.click()
        print("Delete action clicked")

        self.click_element(self.DELETE_BUTTON)

        print("Delete confirmation clicked")

    # VERIFY DELETED RECORD

    def verify_carrier_deleted(self, name):

        print(f"\nVerifying deleted Carrier: {name}")

        self.wait.until(EC.invisibility_of_element_located(self.get_record_locator(name))
        )

        print("Carrier deleted successfully")

        return True
