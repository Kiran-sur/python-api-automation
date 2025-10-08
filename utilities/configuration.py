

import configparser

def getconfig():
        config = configparser.RawConfigParser()
        config.read("utilities\properties.ini")
        return config



