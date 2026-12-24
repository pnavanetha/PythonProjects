from operator import contains

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class AgentPage(BasePage):

    ADD_BUTTON = (By.ID, "btnAdd")
    PHONE_FIELD = (By.ID, "Phone")
    SECONDARYPHONE_FIELD = (By.ID, "SecondaryPhone")
    AGENCY_NAME_FIELD = (By.ID, "Name")
    CONTACT_NAME_FIELD = (By.ID, "ContactName")
    EMAIL_FIELD = (By.ID, "Email")
    FAX_FIELD = (By.ID, "Fax")
    DBA_FIELD = (By.ID, "InsuranceCompany")
    ISDEFAULT_CHECKBOX = (By.ID, "IsDefault")
    PRIMARY_ADDRESS1_FIELD = (By.ID, "Address")
    PRIMARY_ADDRESS2_FIELD = (By.ID, "Address1")
    PRIMARY_CITY_FIELD = (By.ID, "City")
    ADDRESS_STATE_FIELD = (By.ID, "bindstatedrop")
    ADDRESS_ZIP_FIELD = (By.ID, "Zip")
    SECONDARY_ADDRESS1_FIELD = (By.ID, "SecondaryAddress")
    SECONDARY_ADDRESS2_FIELD = (By.ID, "SecondaryAddress1")
    SECONDARY_CITY_FIELD = (By.ID, "SecondaryCity")
    SECONDARY_STATE_FIELD = (By.ID, "MailingSecondaryAddressState")
    SECONDARY_ZIP_FIELD = (By.ID, "SecondaryZip")
    SAVE_BUTTON = (By.ID, "SubmitAgentform")
    NOTE_FIELD = (By.ID, "Note")
    UPDATE_BUTTON = (By.ID, "UpdateAgentForm")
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

    def click_add(self):
        print("\nClicking Add button")
        self.click_element(self.ADD_BUTTON)
        self.wait.until(
            EC.visibility_of_element_located(self.PHONE_FIELD)
        )
        print("Agent form opened")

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

    def enter_agent_details(self, data):

        print("\nEntering Payee Code details")

        self.enter_text(self.PHONE_FIELD, data["phone"])
        self.enter_text(self.SECONDARYPHONE_FIELD, data["secondaryphone"])
        self.enter_text(self.AGENCY_NAME_FIELD, data["name"])
        self.enter_text(self.CONTACT_NAME_FIELD, data["contactname"])
        self.enter_text(self.EMAIL_FIELD, data["email"])
        self.enter_text(self.FAX_FIELD, data["fax"])
        self.enter_text(self.DBA_FIELD, data["insurancecompany"])
        self.enter_text(self.PRIMARY_ADDRESS1_FIELD, data["primaryaddress1"])
        self.enter_text(self.PRIMARY_ADDRESS2_FIELD, data["primaryaddress2"])
        self.enter_text(self.PRIMARY_CITY_FIELD, data["city"])
        self.select_state(data["state"])
        self.enter_text(self.ADDRESS_ZIP_FIELD, data["zip"])
        self.enter_text(self.SECONDARY_ADDRESS1_FIELD, data["secondaryaddress1"])
        self.enter_text(self.SECONDARY_ADDRESS2_FIELD, data["secondaryaddress2"])
        self.enter_text(self.SECONDARY_CITY_FIELD, data["secondarycity"])
        self.select_state(data["secondarystate"])
        self.enter_text(self.SECONDARY_ZIP_FIELD, data["secondaryzip"])

        print("Agent details entered successfully")

    def enter_notes(self, notes):

        print("\nEntering Notes")
        self.enter_text(self.NOTE_FIELD, notes)
        print("Notes entered successfully")

    def click_save(self):
        print("\nClicking Save button")
        self.click_element(self.SAVE_BUTTON)
        print("Save button clicked")

    def add_agent(self, data):
        print("\n========== ADD Agent ==========")
        self.click_add()
        self.enter_agent_details(data)
        # Enter notes when supplied and available on the form.
        if data.get("notes"):
            note_elements = self.driver.find_elements(
                *self.NOTE_FIELD
            )

            if note_elements and note_elements[0].is_displayed():
                self.enter_notes(data["notes"])

        self.click_save()

        print("Agent added successfully")

    def verify_agent(self, agent_name):

        print(f"\nVerifying Agent: {agent_name}")

        record_locator = self.get_record_name_locator(agent_name)

        record = self.wait.until(
            EC.visibility_of_element_located(record_locator)
        )

        actual_name = record.text.strip()

        assert actual_name.upper() == agent_name.upper(), (
            f"Payee Code verification failed. "
            f"Expected: {agent_name.upper()}, "
            f"Actual: {actual_name}"
        )

        print(f"Agent verified successfully: {actual_name}")

        return True

    def open_agent(self, name):

        print(f"\nOpening Agent: {name}")

        self.click_element(
            self.get_record_name_locator(name)
        )

        self.wait.until(
            EC.visibility_of_element_located(self.PHONE_FIELD)
        )

        print("Agent edit popup opened")

    def click_update(self):

        print("\nClicking Update button")

        self.click_element(self.UPDATE_BUTTON)

        print("Update button clicked")

    def update_agent(self, old_name, updated_data):

        print("\n========== UPDATE Agent==========")

        self.open_agent(old_name)
        # Update Notes
        if updated_data.get("notes"):
            self.enter_notes(updated_data["notes"])

        # Update remaining fields
        self.enter_agent_details(updated_data)

        # Save changes
        self.click_update()

        print("Agent updated successfully")

    def delete_agent(self, name):

        print("\n========== DELETE Agent ==========")

        print(f"Deleting Agent: {name}")

        row = self.wait.until(EC.visibility_of_element_located(self.get_record_locator(name))
        )
        delete_cell = row.find_element(By.XPATH,"./td[1]")

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",delete_cell
        )
        delete_cell.click()
        print("Delete action clicked")

        self.click_element(self.DELETE_BUTTON)

        print("Delete confirmation clicked")


    def verify_agent_deleted(self, name):

        print(f"\nVerifying deleted Agent: {name}")

        self.wait.until(EC.invisibility_of_element_located(self.get_record_locator(name))
        )

        print("Agent deleted successfully")

        return True
