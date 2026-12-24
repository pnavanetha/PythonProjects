
from pages.master_navigation_page import MasterNavigationPage
from pages.agent_page import AgentPage
from utilities.dynamic_data import DynamicData


def test_agent_crud(authenticated_driver):

    driver = authenticated_driver

    # 1. NAVIGATE
    master_page = MasterNavigationPage(driver)

    master_page.open_master_screen("Agents")

    page = AgentPage(driver)

    # 2. GENERATE DYNAMIC DATA
    test_data = DynamicData.agent_data()

    print("\nGenerated Agent Data:", test_data)

    # 3. ADD
    page.add_agent(test_data)

    print("\nAgent Added Successfully")

    # 4. VERIFY ORIGINAL RECORD
    page.verify_agent(test_data["name"])

    print("\nAgent Verified Successfully")

    # 5. GENERATE UPDATED DATA
    updated_data = DynamicData.agent_data()

    print("\nUpdated Agent Data:", updated_data)

    # 6. UPDATE
    page.update_agent(
        test_data["name"],
        updated_data
    )

    print("\nAgent Updated Successfully")

    # 7. VERIFY UPDATED RECORD
    page.verify_agent(updated_data["name"])

    print("\nUpdated Agent Verified")

    # 8. DELETE
    page.delete_agent(updated_data["name"])

    print("\nAgent Delete Action Completed")

    # 9. VERIFY DELETE
    page.verify_agent_deleted(updated_data["name"])

    print("\nAgent Deletion Verified Successfully")
