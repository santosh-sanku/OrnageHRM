import configparser

confi_path = "Config/config.ini"
config = configparser.RawConfigParser()
config.read(confi_path)

print(config.sections())

class ReadConfig:

    @staticmethod
    def geturl():
        baseURL = config.get("common-info", "baseURL")
        return baseURL

    @staticmethod
    def getusername():
        username = config.get("common-info","username")
        return username

    @staticmethod
    def getpassword():
        password = config.get("common-info","password")
        return password


if "__main__" == __name__:
    ReadConfig.geturl()
