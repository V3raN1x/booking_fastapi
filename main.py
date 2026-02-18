from fastapi import FastAPI
from mysite.api import users
from mysite.api import users, booking, auth, city, country, hotel, review, room, hotelimage, hotelservice, roomimage, service
import uvicorn
from mysite.api.auth import auth_router



shop_app = FastAPI(title='TIMER')



shop_app.include_router(users.user_router)
shop_app.include_router(users.user_router)
shop_app.include_router(auth.auth_router)
shop_app.include_router(booking.booking_router)
shop_app.include_router(city.city_router)
shop_app.include_router(country.country_router)
shop_app.include_router(hotel.hotel_router)
shop_app.include_router(review.review_router)
shop_app.include_router(room.room_router)
shop_app.include_router(hotelimage.hotel_image_router)
shop_app.include_router(hotelservice.HotelService_router)
shop_app.include_router(roomimage.room_image_router)
shop_app.include_router(service.service_router)



if __name__ == '__main__':
    uvicorn.run(shop_app, host='127.0.0.1', port=8000)
