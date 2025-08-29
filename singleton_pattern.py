class SingletonLazy:
    _instance = None  # class variable

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)  # create instance only once
        return cls._instance

# Usage
obj1 = SingletonLazy()
obj2 = SingletonLazy()
print(obj1 is obj2)  # True
