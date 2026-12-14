from pydantic import BaseModel, field_validator
from pydantic_core.core_schema import FieldValidationInfo

class User(BaseModel):
    id: int
    name: str
    age: int
    email: str

    @field_validator('age')
    def age_must_be_positive(cls, v, info: FieldValidationInfo):
        if v <= 0:
            raise ValueError('Age must be positive')
        return v

try:
    user = User(id=1, name='john Doe', age=1, email='john@gmail.com')
except ValueError as e:
    print(e)

class Address(BaseModel):
    street: str
    city: str