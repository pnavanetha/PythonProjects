from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage



class AgentPage(BasePage):

    # --------------------------------
    # LOCATORS
    # --------------------------------

    ADD_BUTTON = (By.ID, "btnAdd")

    PHONE_FIELD = (By.ID, "Phone")
    SECONDARYPHONE_FIELD = (By.ID, "SecondaryPhone")

    AGENCY_NAME_FIELD = (By.ID, "Name")
    CONTACT_NAME_FIELD = (By.ID, "ContactName")

    EMAIL_FIELD = (By.ID, "Email")
    FAX_FIELD = (By.ID, "Fax")
    DBA_FIELD = (By.ID, "InsuranceCompany")

    ISDEFAULT_CHECKBOX = (By.ID, "IsDefault")

    # Primary Address
    PRIMARY_ADDRESS1_FIELD = (By.ID, "Address")
    PRIMARY_ADDRESS2_FIELD = (By.ID, "Address1")
    PRIMARY_CITY_FIELD = (By.ID, "City")

    ADDRESS_STATE_FIELD = (
        By.ID, "MailingAddressState"
    )

    ADDRESS_ZIP_FIELD = (By.ID, "Zip")

    # Secondary Address
    SECONDARY_ADDRESS1_FIELD = (
        By.ID, "SecondaryAddress"
    )

    SECONDARY_ADDRESS2_FIELD = (
        By.ID, "SecondaryAddress1"
    )

    SECONDARY_CITY_FIELD = (
        By.ID, "SecondaryCity"
    )

    SECONDARY_STATE_FIELD = (
        By.ID, "MailingSecondaryAddressState"
    )

    SECONDARY_ZIP_FIELD = (
        By.ID, "SecondaryZip"
    )

    SAVE_BUTTON = (By.ID, "SubmitAgentform")
    UPDATE_BUTTON = (By.ID, "UpdateAgentForm")

    NOTE_FIELD = (By.ID, "Note")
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
            f"//tr[.//span[contains(@class,'agent') "
            f"and translate(normalize-space(.), "
            f"'abcdefghijklmnopqrstuvwxyz', "
            f"'ABCDEFGHIJKLMNOPQRSTUVWXYZ')='{name.upper()}']]"
        )

    def get_record_name_locator(self, name):

        return (
            By.XPATH,
            f"//span[contains(@class,'agent') "
            f"and translate(normalize-space(.), "
            f"'abcdefghijklmnopqrstuvwxyz', "
            f"'ABCDEFGHIJKLMNOPQRSTUVWXYZ')='{name.upper()}']"
        )

    # --------------------------------
    # ADD BUTTON
    # --------------------------------

    def click_add(self):

        print("\nClicking Add button")

        self.click_element(self.ADD_BUTTON)

        self.wait.until(
            EC.visibility_of_element_located(
                self.PHONE_FIELD
            )
        )

        print("Agent form opened")

    # --------------------------------
    # STATE DROPDOWN SELECTION
    # --------------------------------

    def select_state(self, locator, state_value):

        print(f"\nSelecting State: {state_value}")

        selected_value = self.STATE_MAPPING.get(
            state_value.strip(),
            state_value.strip()
        )

        # Locate the original select element
        dropdown = self.wait.until(
            EC.presence_of_element_located(locator)
        )

        # Find the Bootstrap selectpicker wrapper
        wrapper = dropdown.find_element(
            By.XPATH,
            "./ancestor::div[contains(@class,'bootstrap-select')]"
        )

        # Open the visible dropdown
        dropdown_button = wrapper.find_element(
            By.XPATH,
            ".//button[contains(@class,'dropdown-toggle')]"
        )

        self.wait.until(
            EC.element_to_be_clickable(dropdown_button)
        )

        dropdown_button.click()

        # Locate the required state option
        option_locator = (
            By.XPATH,
            f".//li[.//span[normalize-space()='{selected_value}']]//a"
        )

        state_option = self.wait.until(
            lambda driver: wrapper.find_element(*option_locator)
        )

        self.wait.until(
            EC.element_to_be_clickable(state_option)
        )

        state_option.click()

        # Verify the original select element was updated
        self.wait.until(
            lambda driver: dropdown.get_attribute("value") == selected_value
        )

        actual_value = dropdown.get_attribute("value")

        print("Selected State:", selected_value)
        print("Selected Value:", actual_value)

        assert actual_value == selected_value, (
            f"State selection failed. "
            f"Expected: {selected_value}, Actual: {actual_value}"
        )

        print(f"State selected successfully: {state_value}")

    # --------------------------------
    # ENTER AGENT DETAILS
    # --------------------------------

    def enter_agent_details(self, data):

        print("\nEntering Agent Details")

        self.enter_text(
            self.PHONE_FIELD, data["phone"]
        )

        self.enter_text(
            self.SECONDARYPHONE_FIELD,
            data["secondaryphone"]
        )

        self.enter_text(
            self.AGENCY_NAME_FIELD, data["name"]
        )

        self.enter_text(
            self.CONTACT_NAME_FIELD,
            data["contactname"]
        )

        self.enter_text(
            self.EMAIL_FIELD, data["email"]
        )

        self.enter_text(
            self.FAX_FIELD, data["fax"]
        )

        self.enter_text(
            self.DBA_FIELD,
            data["insurancecompany"]
        )

        # PRIMARY ADDRESS

        self.enter_text(
            self.PRIMARY_ADDRESS1_FIELD,
            data["primaryaddress1"]
        )

        self.enter_text(
            self.PRIMARY_ADDRESS2_FIELD,
            data["primaryaddress2"]
        )

        self.enter_text(
            self.PRIMARY_CITY_FIELD,
            data["city"]
        )

        self.select_state(
            self.ADDRESS_STATE_FIELD,
            data["state"]
        )

        self.enter_text(
            self.ADDRESS_ZIP_FIELD,
            data["zip"]
        )

        # SECONDARY ADDRESS

        self.enter_text(
            self.SECONDARY_ADDRESS1_FIELD,
            data["secondaryaddress1"]
        )

        self.enter_text(
            self.SECONDARY_ADDRESS2_FIELD,
            data["secondaryaddress2"]
        )

        self.enter_text(
            self.SECONDARY_CITY_FIELD,
            data["secondarycity"]
        )

        self.select_state(
            self.SECONDARY_STATE_FIELD,
            data["secondarystate"]
        )

        self.enter_text(
            self.SECONDARY_ZIP_FIELD,
            data["secondaryzip"]
        )

        print("Agent details entered successfully")

    # --------------------------------
    # NOTES
    # --------------------------------

    def enter_notes(self, notes):

        print("\nEntering Notes")

        self.enter_text(
            self.NOTE_FIELD, notes
        )

        print("Notes entered successfully")

    # --------------------------------
    # SAVE
    # --------------------------------

    def click_save(self):

        print("\nClicking Save button")

        self.click_element(self.SAVE_BUTTON)

        print("Save button clicked")

    # --------------------------------
    # ADD AGENT
    # --------------------------------

    def add_agent(self, data):

        print("\n========== ADD AGENT ==========")

        self.click_add()

        self.enter_agent_details(data)

        if data.get("notes"):

            note_elements = self.driver.find_elements(
                *self.NOTE_FIELD
            )

            if (
                note_elements and
                note_elements[0].is_displayed()
            ):
                self.enter_notes(data["notes"])

        self.click_save()

        print("Agent added successfully")

    # --------------------------------
    # VERIFY AGENT
    # --------------------------------

    def verify_agent(self, agent_name):

        print(f"\nVerifying Agent: {agent_name}")

        try:
            self.wait.until(
                lambda driver: any(
                    agent_name.lower() in row.text.lower()
                    for row in driver.find_elements(
                        By.XPATH, "//table//tr"
                    )
                )
            )

            print(f"Agent verified successfully: {agent_name}")
            return True

        except Exception:

            print("\nAgent not found in the current table.")

            rows = self.driver.find_elements(
                By.XPATH, "//table//tr"
            )

            print("\n========== TABLE DEBUG ==========")

            for row in rows:
                if row.text.strip():
                    print(row.text)

            print("=================================")

            raise AssertionError(
                f"Agent not found in table: {agent_name}. "
                "Check save validation, application messages, "
                "and table refresh."
            )

    # --------------------------------
    # OPEN AGENT
    # --------------------------------

    def open_agent(self, name):

        print(f"\nOpening Agent: {name}")

        self.click_element(
            self.get_record_name_locator(name)
        )

        self.wait.until(
            EC.visibility_of_element_located(
                self.PHONE_FIELD
            )
        )

        print("Agent edit popup opened")

    # --------------------------------
    # UPDATE BUTTON
    # --------------------------------

    def click_update(self):

        print("\nClicking Update button")

        self.click_element(self.UPDATE_BUTTON)

        print("Update button clicked")

    # --------------------------------
    # UPDATE AGENT
    # --------------------------------

    def update_agent(self, old_name, updated_data):

        print("\n========== UPDATE AGENT ==========")

        self.open_agent(old_name)

        if updated_data.get("notes"):

            self.enter_notes(
                updated_data["notes"]
            )

        self.enter_agent_details(updated_data)

        self.click_update()

        print("Agent updated successfully")

    # --------------------------------
    # DELETE AGENT
    # --------------------------------

    def delete_agent(self, name):

        print("\n========== DELETE AGENT ==========")

        print(f"Deleting Agent: {name}")

        row = self.wait.until(
            EC.visibility_of_element_located(
                self.get_record_locator(name)
            )
        )

        delete_cell = row.find_element(
            By.XPATH, "./td[1]"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            delete_cell
        )

        delete_cell.click()

        print("Delete action clicked")

        self.click_element(self.DELETE_BUTTON)

        print("Delete confirmation clicked")

    # --------------------------------
    # VERIFY DELETED AGENT
    # --------------------------------

    def verify_agent_deleted(self, name):

        print(f"\nVerifying deleted Agent: {name}")

        self.wait.until(
            EC.invisibility_of_element_located(
                self.get_record_locator(name)
            )
        )

        print("Agent deleted successfully")

        return True
