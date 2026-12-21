
from pages.master_navigation_page import MasterNavigationPage
from pages.account_producer_page import AccountProducerPage
from utilities.dynamic_data import DynamicData


def test_account_producer_crud(authenticated_driver):

    driver = authenticated_driver

    # --------------------------------
    # 1. NAVIGATE TO ACCOUNT PRODUCER
    # --------------------------------

    master_page = MasterNavigationPage(driver)

    master_page.open_master_screen(
        "Account Producer/Service Representative"
    )

    page = AccountProducerPage(driver)

    # --------------------------------
    # 2. GENERATE DYNAMIC TEST DATA
    # --------------------------------

    test_data = DynamicData.account_producer_data()

    print("\nGenerated Account Producer Data:", test_data)

    # --------------------------------
    # 3. ADD ACCOUNT PRODUCER
    # --------------------------------

    page.add_account_producer(test_data)

    print("\nAccount Producer Added Successfully")

    # --------------------------------
    # 4. VERIFY CREATED RECORD
    # --------------------------------

    page.verify_account_producer(test_data["name"])

    print("\nAccount Producer Creation Verified")

    # --------------------------------
    # 5. GENERATE UPDATED DATA
    # --------------------------------

    updated_data = DynamicData.account_producer_data()

    print("\nUpdated Account Producer Data:", updated_data)

    # --------------------------------
    # 6. UPDATE EXISTING RECORD
    # --------------------------------

    page.update_account_producer(
        test_data["name"],
        updated_data
    )

    print("\nAccount Producer Updated Successfully")

    # --------------------------------
    # 7. VERIFY UPDATED RECORD
    # --------------------------------

    page.verify_account_producer(updated_data["name"])

    print("\nUpdated Account Producer Verified")

    # --------------------------------
    # 8. DELETE UPDATED RECORD
    # --------------------------------

    page.delete_account_producer(updated_data["name"])

    print("\nAccount Producer Deleted Successfully")

    # --------------------------------
    # 9. VERIFY DELETED RECORD
    # --------------------------------

    page.verify_account_producer_deleted(
        updated_data["name"]
    )

    print("\nAccount Producer Deletion Verified")

    print("\n================================")
    print("ACCOUNT PRODUCER CRUD COMPLETED")
    print("================================")
