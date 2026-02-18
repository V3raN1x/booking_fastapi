from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Date, ForeignKey, Text, DateTime, Table
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime





class RoleChoices(str, PyEnum):
    client = "client"
    owner = "owner"





class RoomTypeChoices(str, PyEnum):
    lux = "Люкс"
    semi_lux = "Полулюкс"
    family = "Семейный"
    economy = "Эконом"
    single = "Одноместный"
    triple = "Трехместный"
    quad = "Четырехместный"





class RoomStatusChoices(str, PyEnum):
    busy = "Занят"
    booked = "Забронирован"
    free = "Свободный"





class HotelService(Base):
    __tablename__ = "hotel_service"
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"), primary_key=True)
    service_id: Mapped[int] = mapped_column(ForeignKey("service.id"), primary_key=True)
    hotel: Mapped["Hotel"] = relationship("Hotel")
    service: Mapped["Service"] = relationship("Service")






class Country(Base):
    __tablename__ = "country"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_image: Mapped[str] = mapped_column(String)
    country_name: Mapped[str] = mapped_column(String(30), unique=True)
    cities: Mapped[List["City"]] = relationship("City", back_populates="country")
    users: Mapped[List["UserProfile"]] = relationship("UserProfile", back_populates="country")
    hotels: Mapped[List["Hotel"]] = relationship("Hotel", back_populates="country")





class UserProfile(Base):
    __tablename__ = "profile"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(50))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    user_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey("country.id"), nullable=True)
    country: Mapped[Optional[Country]] = relationship("Country", back_populates="users")
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    user_role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    registered_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    reviews: Mapped[List["Review"]] = relationship("Review", back_populates="user")
    owned_hotels: Mapped[List["Hotel"]] = relationship("Hotel", back_populates="owner")
    bookings: Mapped[List["Booking"]] = relationship("Booking", back_populates="user")





class City(Base):
    __tablename__ = "city"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(30), unique=True)
    city_image: Mapped[str] = mapped_column(String)
    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey("country.id"), nullable=True)
    country: Mapped[Optional[Country]] = relationship("Country", back_populates="cities")
    hotels: Mapped[List["Hotel"]] = relationship("Hotel", back_populates="city")


class Service(Base):
    __tablename__ = "service"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    service_image: Mapped[str] = mapped_column(String)
    service_name: Mapped[str] = mapped_column(String(50))

    hotels: Mapped[List["Hotel"]] = relationship(
        "Hotel",
        secondary="hotel_service",
        back_populates="services"
    )


class Hotel(Base):
    __tablename__ = "hotel"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(50))
    country_id: Mapped[int] = mapped_column(ForeignKey("country.id"))
    country: Mapped[Country] = relationship("Country", back_populates="hotels")
    city_id: Mapped[int] = mapped_column(ForeignKey("city.id"))
    city: Mapped[City] = relationship("City", back_populates="hotels")
    street: Mapped[str] = mapped_column(String(100))
    postal_code: Mapped[int] = mapped_column(Integer)
    hotel_stars: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text)
    owner_id: Mapped[Optional[int]] = mapped_column(ForeignKey("profile.id"), nullable=True)
    owner: Mapped[Optional[UserProfile]] = relationship("UserProfile", back_populates="owned_hotels")
    services: Mapped[List[Service]] = relationship(
        "Service",
        secondary="hotel_service",
        back_populates="hotels"
    )
    images: Mapped[List["HotelImage"]] = relationship("HotelImage", back_populates="hotel")
    rooms: Mapped[List["Room"]] = relationship("Room", back_populates="hotel")
    reviews: Mapped[List["Review"]] = relationship("Review", back_populates="hotel")





class HotelImage(Base):
    __tablename__ = "hotel_image"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    hotel: Mapped[Hotel] = relationship("Hotel", back_populates="images")
    hotel_image: Mapped[str] = mapped_column(String)





class Room(Base):
    __tablename__ = "room"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    hotel: Mapped[Hotel] = relationship("Hotel", back_populates="rooms")
    room_number: Mapped[int] = mapped_column(Integer)
    price: Mapped[int] = mapped_column(Integer)
    room_type: Mapped[RoomTypeChoices] = mapped_column(Enum(RoomTypeChoices))
    room_status: Mapped[RoomStatusChoices] = mapped_column(Enum(RoomStatusChoices))
    description: Mapped[str] = mapped_column(Text)
    photos: Mapped[List["RoomImage"]] = relationship("RoomImage", back_populates="room")
    bookings: Mapped[List["Booking"]] = relationship("Booking", back_populates="room")





class RoomImage(Base):
    __tablename__ = "room_image"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_id: Mapped[int] = mapped_column(ForeignKey("room.id"))
    room: Mapped[Room] = relationship("Room", back_populates="photos")
    room_image: Mapped[str] = mapped_column(String)





class Review(Base):
    __tablename__ = "review"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("profile.id"))
    user: Mapped[UserProfile] = relationship("UserProfile", back_populates="reviews")
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    hotel: Mapped[Hotel] = relationship("Hotel", back_populates="reviews")
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)





class Booking(Base):
    __tablename__ = "booking"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("profile.id"))
    user: Mapped[UserProfile] = relationship("UserProfile", back_populates="bookings")
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"))
    room_id: Mapped[int] = mapped_column(ForeignKey("room.id"))
    room: Mapped[Room] = relationship("Room", back_populates="bookings")
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
