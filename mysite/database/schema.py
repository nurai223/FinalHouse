from pydantic import BaseModel, EmailStr
from typing import Optional,List
from decimal import Decimal
from datetime import date, datetime
from mysite.database.models import UserRole,PropertyType,ConditionType

class UserProfileInputSchema(BaseModel):
    first_name:str
    last_name:str
    username:str
    email:EmailStr
    password:str
    age:Optional[int]
    phone_number:Optional[str]


class UserProfileOutSchema(BaseModel):
    id:int
    first_name:str
    last_name:str
    username:str
    email:EmailStr
    age:Optional[int]
    phone_number:Optional[str]
    date_registered:date


class UserProfileLoginSchema(BaseModel):
    username:str
    password:str


class RegionInputSchema(BaseModel):
    region_name:str

class RegionOutSchema(BaseModel):
    id:int
    region_name:str

class CityInputSchema(BaseModel):
    city_name:str
    region_id:int

class CityOutSchema(BaseModel):
    id:int
    city_name:str
    region_id:int

class DistrictInputSchema(BaseModel):
    district_name:str
    city_id:int

class DistrictOutSchema(BaseModel):
    id:int
    district_name:str
    city_id:int

class PropertyInputSchema(BaseModel):
    title: str
    description: Optional[str] = None
    property_type: PropertyType
    region_id: int
    city_id: int
    district_id: int
    address: Optional[str] = None
    ares: Decimal
    price: Decimal
    rooms: Optional[int] = None
    floor: Optional[int] = None
    total_floors: Optional[int] = None
    condition_type: ConditionType
    seller_id: int
    is_active: Optional[bool] = True


class PropertyOutSchema(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    property_type: PropertyType
    region_id: int
    city_id: int
    district_id: int
    address: Optional[str] = None
    ares: Decimal
    price: Decimal
    rooms: Optional[int] = None
    floor: Optional[int] = None
    total_floors: Optional[int] = None
    condition_type: ConditionType
    seller_id: int
    is_active: bool


class PropertyImageInputSchema(BaseModel):
    image: str
    property_id: int

class PropertyImageOutSchema(BaseModel):
    id: int
    image: str
    property_id: int

class ReviewInputSchema(BaseModel):
    author_id: int
    seller_id: int
    rating: int
    comment: str

class ReviewOutSchema(BaseModel):
    id: int
    author_id: int
    seller_id: int
    rating: int
    comment: str
    created_date: datetime



