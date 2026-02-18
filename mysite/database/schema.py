from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime


class CountryInputSchema(BaseModel):
    id: int
    country_name: str
    country_image: str


class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: str


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]

class UserLoginSchema(BaseModel):
    username: str
    password: str

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    country_id: Optional[int]
    user_role: str
    registered_date: datetime


class CityInputSchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country_id: Optional[int]


class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country_id: Optional[int]


class ServiceInputSchema(BaseModel):
    id: int
    service_name: str
    service_image: str


class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: str


class HotelInputSchema(BaseModel):
    id: int
    hotel_name: str
    country_id: int
    city_id: int
    street: str
    postal_code: int
    hotel_starts: int
    description: str
    owner_id: Optional[int]


class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    country_id: int
    city_id: int
    street: str
    postal_code: int
    hotel_starts: int
    description: str
    owner_id: Optional[int]


class HotelImageInputSchema(BaseModel):
    id: int
    hotel_id: int
    hotel_image: str


class HotelImageOutSchema(BaseModel):
    id: int
    hotel_id: int
    hotel_image: str

class HotelServiceInputSchema(BaseModel):
    service_id: str
    hotel_id: str


class HotelServiceOutSchema(BaseModel):
    service_id: str
    hotel_id: str

class RoomInputSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    price: int
    room_type: str
    room_status: str
    description: str


class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    price: int
    room_type: str
    room_status: str
    description: str


class RoomImageInputSchema(BaseModel):
    id: int
    room_id: int
    room_image: str


class RoomImageOutSchema(BaseModel):
    id: int
    room_id: int
    room_image: str


class ReviewInputSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    rating: int
    comment: str
    created_date: datetime


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    rating: int
    comment: str
    created_date: datetime


class BookingInputSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: date


class BookingOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: date
    created_date: datetime
