
from pages.master_navigation_page import MasterNavigationPage
from pages.carrier_page import CarrierPage
from utilities.dynamic_data import DynamicData


def test_carrier_crud(authenticated_driver):

    driver = authenticated_driver

    # 1. NAVIGATE
    master_page = MasterNavigationPage(driver)
    master_page.open_master_screen("Carrier")
    page = CarrierPage(driver)

    # 2. GENERATE DYNAMIC DATA
    test_data = DynamicData.carrier_data()

    print("\nGenerated Payee Code Data:", test_data)

    # 3. ADD
    page.add_carrier(test_data)

    print("\nCarrier Added Successfully")

    # 4. VERIFY ORIGINAL RECORD
    page.verify_carrier(test_data["name"])

    print("\nCarrier Verified Successfully")

    # 5. GENERATE UPDATED DATA
    updated_data = DynamicData.carrier_data()

    print("\nUpdated Carrier Data:", updated_data)

    # 6. UPDATE
    page.update_carrier(
        test_data["name"],
        updated_data
    )

    print("\nCarrier Updated Successfully")

    # 7. VERIFY UPDATED RECORD
    page.verify_carrier(updated_data["name"])

    print("\nUpdated Carrier Verified")

    # 8. DELETE
    page.delete_carrier(updated_data["name"])

    print("\nCarrier Delete Action Completed")

    # 9. VERIFY DELETE
    page.verify_carrier_deleted(updated_data["name"])

    print("\nCarrier Deletion Verified Successfully")
