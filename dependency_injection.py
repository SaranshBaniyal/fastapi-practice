# Goal of Dependency Injection to separate out the creation and usage of an object
# The object to be created somewhere and used somewhere else
# instead of typical approach where object is created where it is supposed to be used
# Example of dependency can be a class, function, singleton such as a database connection 

# Database can be an abstract class which is implemented by various subclasses such as MongoDatabase and PostgresDatabase
# And those subclass objects can be injected, with the time being Database
class Database:
    def connect(self):
        print("Connected to Database")

# Without Dependency Injection
class Service1:
    def __init__(self):
        self.db = Database()
    
    def get_data(self):
        return self.db.connect()
    
## Usage
service1 = Service1()
print(service1.get_data())

# With Dependency Injection
class Service2:
    def __init__(self, db: Database):
        self.db = db

    def get_data(self):
        return self.db.connect

## Usage
db = Database()
service2 = Service2(db) # This is dependency injection
print(service2.get_data())