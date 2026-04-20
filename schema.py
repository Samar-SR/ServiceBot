from typing import Dict
from pydantic import BaseModel




class Contact(BaseModel):
    name : str
    email : str
    mobile_number : str



class Category(BaseModel):
    category_name: str



class Category_Contact(BaseModel):
    category_name : Category
    category: Contact


class UserData(BaseModel):
    id : str
    name : str
    contact : str
    address :str


chat_message
complaints
conversation
users