import configparser
from config.settings import CONFIG_FILE


class ReadConfig:

    def __init__(self):
        self.config = configparser.ConfigParser()
        self.config.read(CONFIG_FILE)

    def get(self, section, key):
        return self.config.get(section, key)