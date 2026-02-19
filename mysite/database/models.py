from sqlalchemy.dialects.mysql import DECIMAL
from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer,String, Enum, Date, ForeignKey, Text, Boolean, DateTime
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime
from passlib.handlers.bcrypt import bcrypt


class UserRole(str, PyEnum):
    seller = 'seller'
    buyer =  'buyer'

class PropertyType(str, PyEnum):
    apartment = 'apartment'
    house = 'house'
    land = 'land'
    commercial = 'commercial'
    garage = 'garage'


class ConditionType(str,PyEnum):
    basic = 'basic'
    renovated = 'renovated'
    euro = 'euro'
    designer = 'designer'
    furniture = 'furniture'
    appliance = 'appliance'



class UserProfile(Base):
    __tablename__ = "user_profiles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    username: Mapped[str] = mapped_column(String(15), unique=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    photo: Mapped[Optional[str]]
    status:Mapped[UserRole] = mapped_column(Enum(UserRole),default=UserRole.buyer)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today)

    properties:Mapped[List['Property']] = relationship(back_populates='seller',cascade='all,delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                            cascade='all,delete-orphan')

    def set_passwords(self, password: str):
        self.password = bcrypt.hash(password)

    def __str__(self):
        return f'{self.first_name},{self.last_name}'

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id:Mapped[int] = mapped_column(ForeignKey('user_profiles.id'))
    token_user:Mapped[UserProfile] = relationship(back_populates='user_token')
    token:Mapped[str] = mapped_column(String)
    created_date:Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)


class Region(Base):
    __tablename__ = 'regions'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region_name:Mapped[str] = mapped_column(String(20),unique=True)

    cities:Mapped[List['City']] = relationship(back_populates='region',cascade='all,delete-orphan')
    properties:Mapped[List['Property']] = relationship(back_populates='region',cascade='all,delete-orphan')


class City(Base):
    __tablename__ = 'cities'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name:Mapped[int] = mapped_column(String(20))

    region_id:Mapped[int] = mapped_column(ForeignKey('regions.id'))
    region:Mapped['Region'] = relationship(back_populates='cities')
    district:Mapped[List['District']] = relationship(back_populates='city',cascade='all,delete-orphan')
    properties:Mapped[List['Property']] = relationship(back_populates='city',cascade='all,delete-orphan')


class District(Base):
    __tablename__ = 'districts'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    district_name:Mapped[str] = mapped_column(String(15))
    city_id:Mapped[int] = mapped_column(ForeignKey('cities.id'))

    city:Mapped['City'] = relationship(back_populates='district')
    properties:Mapped[List['Property']] = relationship(back_populates='district')


class Property(Base):
    __tablename__ = 'properties'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title:Mapped[str] = mapped_column(String(30))
    description: Mapped[Optional[str]] = mapped_column(Text)
    property_type: Mapped[PropertyType] = mapped_column(Enum(PropertyType,name='property_type_enum'))
    region_id:Mapped[int] = mapped_column(ForeignKey('regions.id'))
    city_id:Mapped[int] = mapped_column(ForeignKey('cities.id'))
    district_id:Mapped[int] = mapped_column(ForeignKey('districts.id'))
    address:Mapped[Optional[str]] = mapped_column(String(20))
    ares:Mapped[DECIMAL] = mapped_column(DECIMAL(10,2))
    price:Mapped[DECIMAL] = mapped_column(DECIMAL(15,2))
    rooms:Mapped[Optional[int]] = mapped_column()
    floor:Mapped[Optional[int]] = mapped_column()
    total_floors:Mapped[Optional[int]] = mapped_column()
    condition_type:Mapped[ConditionType] = mapped_column(Enum(ConditionType,name='condition_type_enum'))
    seller_id:Mapped[int] = mapped_column(ForeignKey('user_profiles.id'))
    is_active:Mapped[bool] = mapped_column(Boolean,default=True)

    seller:Mapped['UserProfile'] = relationship(back_populates='properties')
    region:Mapped['Region'] = relationship(back_populates='properties')
    city:Mapped['City'] = relationship(back_populates='properties')
    district:Mapped['District'] = relationship(back_populates='properties')
    property_images:Mapped[List['PropertyImage']] = relationship(back_populates='property',cascade='all,delete-orphan')


class PropertyImage(Base):
    __tablename__ = 'property_images'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    image: Mapped[str] = mapped_column(String)
    property_id:Mapped[int] = mapped_column(ForeignKey('properties.id'))

    property:Mapped['Property'] = relationship(back_populates='property_images')

class Review(Base):
    __tablename__ = 'reviews'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    author_id:Mapped[int] = mapped_column(ForeignKey('user_profiles.id'))
    seller_id:Mapped[int] = mapped_column(ForeignKey('user_profiles.id'))
    rating:Mapped[int] = mapped_column(Integer)
    comment:Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)















