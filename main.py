from fastapi import FastAPI
import uvicorn
from mysite.api import user,review,city,district,property,property_image,region,auth,predict


house_app = FastAPI(title='HouseProject')
house_app.include_router(user.user_router)
house_app.include_router(review.review_router)
house_app.include_router(city.city_router)
house_app.include_router(district.district_router)
house_app.include_router(property.property_router)
house_app.include_router(property_image.property_image_router)
house_app.include_router(region.region_router)
house_app.include_router(auth.auth_router)
house_app.include_router(predict.predict_router)


if __name__ == '__main__':
    uvicorn.run(house_app, host='127.0.0.1', port=8000)
