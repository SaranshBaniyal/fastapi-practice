# Closure means that an inner function takes(bags) all the associated variables of the outer function with it
# For example, wrapper is inner function, it also bags func variable 
# (or any other variable of custom_logger outer function's namespace)

# This is how to create a decorator
def custom_logger(func):
    def wrapper(*args, **kwargs):
        print(f"Start {func.__name__}")
        result = func(*args, **kwargs)
        print(f"End {func.__name__}")
        return result
    
    return wrapper

@custom_logger
def func(*args):
    x =  ', '.join(str(arg) for arg in args)
    print(x)

func(1, 2, "a", "3")