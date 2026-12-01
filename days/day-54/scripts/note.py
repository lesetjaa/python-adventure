import time

def delay_decorator(function):
    def wrapper_function():
        # Do something before
        time.sleep(3)
        function()
        function() # Or modify function
        # Do something after
    return wrapper_function

def say_hello():
    print("Hello World!")

@delay_decorator
def say_bye():
    print("Goodbye World!")

say_hello() # no delay
say_bye() # delayed by 3 seconds [decorated]