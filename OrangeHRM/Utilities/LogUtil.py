import logging
import time
import os

class Logger:

    def __init__(self, logger, file_level=logging.INFO):

        self.logger = logging.getLogger(logger)
        self.logger.setLevel(logging.DEBUG)

        fmt = logging.Formatter('%(asctime)s - %(filename)s:[%(lineno)s] - [%(levelname)s] - %(message)s')

        curr_time = time.strftime("%Y-%m-%d")

        log_dir = './Logs'
        os.makedirs(log_dir, exist_ok=True)

        # log_file = f'{log_dir}/log_{curr_time}.log'

        # self.LogFileName = '.\\Logs\\log' + curr_time + '.text'
        self.LogFileName = f'{log_dir}/log_{curr_time}.log'

        ### File Handler
        # "a" to append the logs in same file, "w" to generate new logs & delete old one
        fo = logging.FileHandler(self.LogFileName, mode="w")
        fo.setFormatter(fmt)
        fo.setLevel(file_level)
        self.logger.addHandler(fo)

        ### Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(fmt)
        console_handler.setLevel(logging.DEBUG)
        self.logger.addHandler(console_handler)

