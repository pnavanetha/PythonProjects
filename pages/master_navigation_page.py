
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


from pages.base_page import BasePage


class MasterNavigationPage(BasePage):

    # Hamburger menu clickable anchor
    MENU_ICON = (By.ID, "main_icon")

    # Master Data parent menu
    MASTER_DATA_MENU = (By.ID, "liMaster_Data")

    # Master Data submenu
    MASTER_SUBMENU = (By.ID, "ulMaster_Data")

    def open_side_menu(self):

        print("\nChecking side navigation...")

        master_menu = self.driver.find_element(
            *self.MASTER_DATA_MENU
        )

        if not master_menu.is_displayed():

            print("Sidebar is collapsed. Clicking menu icon")

            menu = self.wait.until(
                EC.element_to_be_clickable(self.MENU_ICON)
            )

            menu.click()

            self.wait.until(
                lambda driver:
                driver.find_element(
                    *self.MASTER_DATA_MENU
                ).is_displayed()
            )

            print("Sidebar expanded successfully")

        else:

            print("Sidebar already expanded")

    def open_master_data(self):

        print("\nChecking Master Data menu...")

        master_menu = self.wait.until(
            EC.element_to_be_clickable(
                self.MASTER_DATA_MENU
            )
        )

        submenu = self.driver.find_element(
            *self.MASTER_SUBMENU
        )

        if not submenu.is_displayed():

            print("Clicking Master Data menu")

            master_menu.click()

            self.wait.until(
                EC.visibility_of_element_located(
                    self.MASTER_SUBMENU
                )
            )

            print("Master Data expanded successfully")

        else:

            print("Master Data already expanded")

    def open_master(self, master_name):

        print(f"\nOpening Master: {master_name}")

        locator = (
            By.XPATH,
            f"//ul[@id='ulMaster_Data']//a"
            f"[normalize-space(.)='{master_name}']"
        )

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )

        element.click()

        self.wait.until(
            lambda driver:
            driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        print(f"Successfully opened: {master_name}")

        print(
            f"Current URL: {self.driver.current_url}"
        )

    def open_master_screen(self, master_name):

        print("\n================================")
        print("MASTER PAGE NAVIGATION STARTED")
        print("================================")

        # Step 1: Open sidebar
        self.open_side_menu()

        # Step 2: Expand Master Data
        self.open_master_data()

        # Step 3: Open selected master
        self.open_master(master_name)

        print("\nMaster page navigation completed")
        print("Current URL:", self.driver.current_url)

        return True

