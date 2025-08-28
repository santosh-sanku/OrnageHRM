import configparser
import os

def get_config():
    # Read TEST_ENV from command line or environment variable, default to 'stag'
    test_env = os.environ.get('TEST_ENV', 'stag').lower()

    config = configparser.ConfigParser()
    config.read('config.ini')

    if test_env not in config:
        raise Exception(f"Environment '{test_env}' not found in config.ini")

    return config[test_env]

