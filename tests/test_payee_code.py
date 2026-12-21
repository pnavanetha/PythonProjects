
from pages.master_navigation_page import MasterNavigationPage
from pages.payee_code_page import PayeeCodePage
from utilities.dynamic_data import DynamicData


def test_payee_code_crud(authenticated_driver):

    driver = authenticated_driver

    # 1. NAVIGATE
    master_page = MasterNavigationPage(driver)

    master_page.open_master_screen("Payee Code")

    page = PayeeCodePage(driver)

    # 2. GENERATE DYNAMIC DATA
    test_data = DynamicData.payee_code_data()

    print("\nGenerated Payee Code Data:", test_data)

    # 3. ADD
    page.add_payee_code(test_data)

    print("\nPayee Code Added Successfully")

    # 4. VERIFY ORIGINAL RECORD
    page.verify_payee_code(test_data["name"])

    print("\nPayee Code Verified Successfully")

    # 5. GENERATE UPDATED DATA
    updated_data = DynamicData.payee_code_data()

    print("\nUpdated Payee Code Data:", updated_data)

    # 6. UPDATE
    page.update_payee_code(
        test_data["name"],
        updated_data
    )

    print("\nPayee Code Updated Successfully")

    # 7. VERIFY UPDATED RECORD
    page.verify_payee_code(updated_data["name"])

    print("\nUpdated Payee Code Verified")

    # 8. DELETE
    page.delete_payee_code(updated_data["name"])

    print("\nPayee Code Delete Action Completed")

    # 9. VERIFY DELETE
    page.verify_payee_code_deleted(updated_data["name"])

    print("\nPayee Code Deletion Verified Successfully")
