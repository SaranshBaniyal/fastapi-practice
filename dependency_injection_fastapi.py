from fastapi import FastAPI, Depends

app = FastAPI()

class Database():
    def connect(self):
        print("Connected to Database")
    
    def disconnect(self):
        print("Disconnected from Database")

def get_database():
    db = Database()
    try:
        yield db
    finally:
        db.disconnect()

@app.get("/items")
def read_items(db=Depends(get_database)):
    return {"message": "Hello World"}