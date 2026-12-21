
import pytest

from pages.master_navigation_page import MasterNavigationPage
from utilities.logger import get_logger

logger = get_logger(__name__)


MASTER_NAMES = [
    "Account Producer/Service Representative",
    "Agent of Record",
    "Agents",
    "BIC Timing Cycle",
    "Carrier",
    "Deficiency Cycle",
    "Document Type",
    "Dropdown Master",
    "Email Configuration",
    "Generic Collateral Codes",
    "Insurance Entry Order",
    "Insurance Types",
    "Item Timing Cycle",
    "Jobs Queue Department Mapping",
    "MoveToBucket",
    "Notice Template",
    "Payee Code",
    "Processor Alerts",
    "Property Types",
    "RatingBalanceCriteria",
    "Unmatched Processing",
    "User Code",
]


@pytest.mark.parametrize("master_name", MASTER_NAMES)
def test_master_navigation(authenticated_driver, master_name):

    driver = authenticated_driver

    logger.info(f"Opening master: {master_name}")

    master_page = MasterNavigationPage(driver)

    master_page.open_master_screen(master_name)

    assert driver.current_url, (
        f"Navigation failed for {master_name}"
    )

    logger.info(f"Successfully opened: {master_name}")
