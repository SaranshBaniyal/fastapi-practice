from pydantic import BaseModel, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional

class Employee(BaseModel):
    id: int
    # Field is used to add extra condition checks to validation
    # ... means required field
    name: str = Field(...,
                      min_length=3,
                      max_length=50,
                      description="Employee Name",
                      example="Ab Cd")
    department: Optional[str] = None
    salary: float = Field(...,
                          ge=10000)


class SignUpData(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode='after')
    def password_match(cls, values):
        if values.password != values.confirm_password:
            raise ValueError("Password do not match")
        return values

class User(BaseModel):
    username: str

    @field_validator('username')
    def username_length(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be atleast 4 characters")
        return v

class Booking(BaseModel):
    user_id: int
    room_id: int
    nights: int = Field(..., ge=1)
    rate_per_night: float

    @computed_field
    @property
    def total_amount(self):
        return self.nights * self.rate_per_night


# Extra, nested Models
class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List['Comment']]
# Forward referencing for self nested model
Comment.model_rebuild()