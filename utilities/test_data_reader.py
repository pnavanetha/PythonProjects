
import json
import os


class TestDataReader:

    @staticmethod
    def read_login_data():

        file_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "test_data",
            "login_data.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
