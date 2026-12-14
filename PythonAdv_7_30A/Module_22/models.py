from typing import Optional

from pydantic import BaseModel, FieldValidationInfo, field_validator, constr, conint

# class User(BaseModel):
#     id: int
#     name: str
#     age: int
#     email: str

class User(BaseModel):
    id: int
    name: str
    age: Optional[int] = None
    email: Optional[str] = None

user = User(id=1, name='John Doe', age=30, email='john@gmail.com')
print(user)

user1 = User(id=1, name='John Doe', email='john@gmail.com')
print(user1)

class another_user(BaseModel):
    id: conint(gt=0)
    name:constr(min_length=2, max_length=50)

valid_user = (another_user(id=1, name='Alice'))
print(valid_user)

# invalid_user1 = another_user(id=0, name='Alice')
# print(invalid_user1)

