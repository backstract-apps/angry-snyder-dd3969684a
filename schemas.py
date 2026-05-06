from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Devices(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    category: Optional[str]=None
    price_usd: Optional[float]=None
    specs: Optional[str]=None


class ReadDevices(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    category: Optional[str]=None
    price_usd: Optional[float]=None
    specs: Optional[str]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    device_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    body: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    device_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    body: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Ratings(BaseModel):
    review_id: Optional[Union[int, float]]=None
    performance: Optional[Union[int, float]]=None
    camera: Optional[Union[int, float]]=None
    battery: Optional[Union[int, float]]=None
    value: Optional[Union[int, float]]=None


class ReadRatings(BaseModel):
    review_id: Optional[Union[int, float]]=None
    performance: Optional[Union[int, float]]=None
    camera: Optional[Union[int, float]]=None
    battery: Optional[Union[int, float]]=None
    value: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostRatings(BaseModel):
    review_id: Optional[Union[int, float]]=None
    performance: Optional[Union[int, float]]=None
    camera: Optional[Union[int, float]]=None
    battery: Optional[Union[int, float]]=None
    value: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutRatingsId(BaseModel):
    id: Union[int, float] = Field(...)
    review_id: Optional[Union[int, float]]=None
    performance: Optional[Union[int, float]]=None
    camera: Optional[Union[int, float]]=None
    battery: Optional[Union[int, float]]=None
    value: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    device_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    body: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    device_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    body: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDevices(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    category: Optional[str]=None
    price_usd: Optional[Any]=None
    specs: Optional[str]=None

    class Config:
        from_attributes = True



class PutDevicesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    brand: Optional[str]=None
    category: Optional[str]=None
    price_usd: Optional[Any]=None
    specs: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRatingsIdQueryParams(BaseModel):
    """Query parameter validation for get_ratings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDevicesIdQueryParams(BaseModel):
    """Query parameter validation for get_devices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDevicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_devices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRatingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ratings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
