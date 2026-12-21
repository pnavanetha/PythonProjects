
from pages.master_navigation_page import MasterNavigationPage
from pages.agent_of_record_page import AgentOfRecordPage
from utilities.dynamic_data import DynamicData


def test_add_agent_of_record(authenticated_driver):

    driver = authenticated_driver

    master_page = MasterNavigationPage(driver)
    master_page.open_master_screen("Agent of Record")

    page = AgentOfRecordPage(driver)

    # 1. GENERATE DYNAMIC DATA
    test_data = DynamicData.agent_of_record_data()

    print("\nGenerated Test Data:", test_data)

    # 2. ADD
    page.add_agent_of_record(test_data)

    print("\nAgent of Record Added")

    # 3. VERIFY ORIGINAL RECORD
    page.verify_agent_of_record(test_data["name"])

    print("\nAgent of Record Verification Completed")

    # 4. GENERATE UPDATED DATA
    updated_data = DynamicData.agent_of_record_data()

    print("\nUpdated Test Data:", updated_data)

    # 5. UPDATE EXISTING RECORD
    page.update_agent_of_record(
        test_data["name"],
        updated_data
    )

    print("\nAgent of Record Updated")

    # 6. VERIFY UPDATED RECORD
    page.verify_agent_of_record(updated_data["name"])

    print("\nUpdated Agent of Record Verified")
