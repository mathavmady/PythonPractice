#Exception re-raising

#re-raising the same exception using raise
try:
    10/0
except ZeroDivisionError:
    print("Zero division not possible")
    raise

#re-raising with raise e
try:
    10/0
except ZeroDivisionError as e:
    print("Zero division not possible")
    raise e

#re-raising with nested exception
def divide():
    try:
        10/0
    except ZeroDivisionError as e:
        print("Exception")
        raise e
try:
    divide()
except ZeroDivisionError as e:
    print(e)