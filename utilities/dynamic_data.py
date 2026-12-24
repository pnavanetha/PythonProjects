
from faker import Faker
from datetime import date, timedelta
import uuid

fake = Faker()


class DynamicData:

    # --------------------------------
    # COMMON DYNAMIC DATA
    # --------------------------------

    @staticmethod
    def generate_unique_name(prefix="Automation"):
        return f"{prefix}_{fake.first_name()}_{uuid.uuid4().hex[:6]}"

    @staticmethod
    def generate_email():
        unique_id = uuid.uuid4().hex[:8]
        return f"automation_{unique_id}@testmail.com"

    @staticmethod
    def generate_phone():
        return fake.numerify(text="9#########")

    @staticmethod
    def generate_fax():
        return fake.numerify(text="9#########")
    @staticmethod
    def generate_statedomicile():
        return fake.sentence(nb_words=2)
    @staticmethod
    def generate_groupcode():
        return fake.numerify(text="51###")
    @staticmethod
    def generate_feinnumber():
        return fake.numerify(text="6#########")
    @staticmethod
    def generate_website():
        return fake.url()

    @staticmethod
    def generate_ext():
        return fake.numerify(text="5####")

    @staticmethod
    def generate_company():
        return fake.company()

    @staticmethod
    def generate_address():
        return fake.street_address()

    @staticmethod
    def generate_city():
        return fake.city()

    @staticmethod
    def generate_state():
        return fake.state()

    @staticmethod
    def generate_zip():
        return fake.zipcode()

    @staticmethod
    def generate_notes():
        return fake.sentence(nb_words=15)

    # --------------------------------
    # DATE GENERATION
    # --------------------------------

    @staticmethod
    def active_dates():

        today = date.today()

        effective = fake.date_between(
            start_date=today - timedelta(days=5 * 365),
            end_date=today - timedelta(days=1)
        )

        expired = fake.date_between(
            start_date=today + timedelta(days=365),
            end_date=today + timedelta(days=5 * 365)
        )

        return {
            "effective_date": effective.strftime("%m-%d-%Y"),
            "expired_date": expired.strftime("%m-%d-%Y")
        }

    @staticmethod
    def expired_dates():

        today = date.today()

        expired = fake.date_between(
            start_date=today - timedelta(days=5 * 365),
            end_date=today - timedelta(days=1)
        )

        effective = fake.date_between(
            start_date=expired - timedelta(days=5 * 365),
            end_date=expired - timedelta(days=30)
        )

        return {
            "effective_date": effective.strftime("%m-%d-%Y"),
            "expired_date": expired.strftime("%m-%d-%Y")
        }


    # --------------------------------
    # ACCOUNT PRODUCER DATA
    # --------------------------------

    @staticmethod
    def account_producer_data():

        return {
            "name": DynamicData.generate_unique_name("AccountProducer"),
            "email": DynamicData.generate_email(),
            "phone": DynamicData.generate_phone(),
            "company": DynamicData.generate_company(),
            "address": DynamicData.generate_address(),
            "city": DynamicData.generate_city(),
            "state": DynamicData.generate_state(),
            "zip": DynamicData.generate_zip(),
            "fax": DynamicData.generate_fax(),
            "notes": DynamicData.generate_notes(),
        }

    # --------------------------------
    # AGENT OF RECORD DATA
    # --------------------------------

    @staticmethod
    def agent_of_record_data():

        return {
            "name": DynamicData.generate_unique_name("AgentOfRecord"),
            "email": DynamicData.generate_email(),
            "phone": DynamicData.generate_phone(),
            "ext": DynamicData.generate_ext(),
            "mobile": DynamicData.generate_phone(),
            "notes": DynamicData.generate_notes(),
        }

    # --------------------------------
    # PAYEE CODE DATA
    # --------------------------------

    @staticmethod
    def payee_code_data():

        return {
            "name": DynamicData.generate_unique_name("PayeeCode"),
            "address": DynamicData.generate_address(),
            "city": DynamicData.generate_city(),
            "state": DynamicData.generate_state(),
            "zip": DynamicData.generate_zip(),
            "notes": DynamicData.generate_notes(),
        }
    @staticmethod
    def agent_data():
        return {
            "phone": DynamicData.generate_phone(),
            "secondaryphone": DynamicData.generate_phone(),
            "name": DynamicData.generate_unique_name("Agent"),
            "contactname": DynamicData.generate_unique_name("Contact"),
            "email": DynamicData.generate_email(),
            "fax": DynamicData.generate_fax(),
            "insurancecompany":DynamicData.generate_unique_name("InsuranceCompany"),
            "primaryaddress1": DynamicData.generate_address(),
            "primaryaddress2": DynamicData.generate_address(),
            "city": DynamicData.generate_city(),
            "state": DynamicData.generate_state(),
            "zip": DynamicData.generate_zip(),
            "secondaryaddress1": DynamicData.generate_address(),
            "secondaryaddress2": DynamicData.generate_address(),
            "secondarycity": DynamicData.generate_city(),
            "secondarystate": DynamicData.generate_state(),
            "secondaryzip": DynamicData.generate_zip(),
        }
    @staticmethod
    def carrier_data():
        return {
            "name": DynamicData.generate_unique_name("Carrier"),
            "statedomicile": DynamicData.generate_statedomicile(),
            "groupcode": DynamicData.generate_groupcode(),
            "websiteaddress": DynamicData.generate_website(),
            "phone": DynamicData.generate_phone(),
            "address": DynamicData.generate_address(),
            "city": DynamicData.generate_city(),
            "state": DynamicData.generate_state(),
            "zip": DynamicData.generate_zip(),
            "note": DynamicData.generate_notes(),
        }
