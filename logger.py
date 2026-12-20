import logging

#logger
logger=logging.getLogger("my_application")
logger.setLevel(logging.DEBUG)

#handler
handler=logging.StreamHandler()
formatter=logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

result=lambda n:n*3
print(result(3))
logger.info(result(3))