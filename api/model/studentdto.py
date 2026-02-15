from pydantic import BaseModel,Field,EmailStr, ValidationError, field_validator
from datetime import date,datetime
import enum

class Category(str, enum.Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

class Student(BaseModel):
    id:int
    first_name:str=Field(..., min_length=2)
    last_name:str=Field(..., min_length=4)
    date_of_birth:date
    email:EmailStr
    living_hotel:bool
    fee:float
    category:Category
    created_at:datetime

    @field_validator('date_of_birth')
    @classmethod
    def validate_date_of_birth(cls, value: date):
        if(date.today().year-value.year)<18:
            raise ValueError('Student must be at least 18 years old')
        if value > date.today():
            raise ValueError('Date of birth cannot be in the future')
        return value