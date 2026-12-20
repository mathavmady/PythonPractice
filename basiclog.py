#basic configuration of log

import logging
logging.basicConfig(
    level=logging.DEBUG,
    filename="app.log",
    filemode="a",
    format=("%(asctime)s - %(levelname)s - %(message)s"),
)

try:
    result=(10/0)
    logging.info(result)
except ZeroDivisionError:
    logging.error("Divisible by any other whole number")