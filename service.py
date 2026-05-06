from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_ratings(request: Request, db: Session):

    query = db.query(models.Ratings)

    ratings_all = query.all()
    ratings_all = (
        [new_data.to_dict() for new_data in ratings_all] if ratings_all else ratings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_all": ratings_all},
    }
    return res


async def get_ratings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Ratings)
    query = query.filter(and_(models.Ratings.id == id))

    ratings_one = query.first()

    ratings_one = (
        (
            ratings_one.to_dict()
            if hasattr(ratings_one, "to_dict")
            else vars(ratings_one)
        )
        if ratings_one
        else ratings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_one": ratings_one},
    }
    return res


async def post_ratings(
    request: Request,
    db: Session,
    raw_data: schemas.PostRatings,
):
    review_id: Union[int, float] = raw_data.review_id
    performance: Union[int, float] = raw_data.performance
    camera: Union[int, float] = raw_data.camera
    battery: Union[int, float] = raw_data.battery
    value: Union[int, float] = raw_data.value

    record_to_be_added = {
        "value": value,
        "camera": camera,
        "battery": battery,
        "review_id": review_id,
        "performance": performance,
    }
    new_ratings = models.Ratings(**record_to_be_added)
    db.add(new_ratings)
    db.commit()
    db.refresh(new_ratings)
    ratings_inserted_record = new_ratings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_inserted_record": ratings_inserted_record},
    }
    return res


async def put_ratings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRatingsId,
):
    id: Union[int, float] = raw_data.id
    review_id: Union[int, float] = raw_data.review_id
    performance: Union[int, float] = raw_data.performance
    camera: Union[int, float] = raw_data.camera
    battery: Union[int, float] = raw_data.battery
    value: Union[int, float] = raw_data.value

    query = db.query(models.Ratings)
    query = query.filter(and_(models.Ratings.id == id))
    ratings_edited_record = query.first()

    if ratings_edited_record:
        for key, value in {
            "id": id,
            "value": value,
            "camera": camera,
            "battery": battery,
            "review_id": review_id,
            "performance": performance,
        }.items():
            setattr(ratings_edited_record, key, value)

        db.commit()

        db.refresh(ratings_edited_record)

        ratings_edited_record = (
            ratings_edited_record.to_dict()
            if hasattr(ratings_edited_record, "to_dict")
            else vars(ratings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_edited_record": ratings_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_reviews(request: Request, db: Session):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_reviews_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def post_reviews(
    request: Request,
    db: Session,
    raw_data: schemas.PostReviews,
):
    user_id: Union[int, float] = raw_data.user_id
    device_id: Union[int, float] = raw_data.device_id
    title: str = raw_data.title
    body: str = raw_data.body
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "body": body,
        "title": title,
        "user_id": user_id,
        "device_id": device_id,
        "created_at_dt": created_at_dt,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReviewsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    device_id: Union[int, float] = raw_data.device_id
    title: str = raw_data.title
    body: str = raw_data.body
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "body": body,
            "title": title,
            "user_id": user_id,
            "device_id": device_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()

        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_reviews_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_devices(request: Request, db: Session):

    query = db.query(models.Devices)

    devices_all = query.all()
    devices_all = (
        [new_data.to_dict() for new_data in devices_all] if devices_all else devices_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_all": devices_all},
    }
    return res


async def get_devices_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Devices)
    query = query.filter(and_(models.Devices.id == id))

    devices_one = query.first()

    devices_one = (
        (
            devices_one.to_dict()
            if hasattr(devices_one, "to_dict")
            else vars(devices_one)
        )
        if devices_one
        else devices_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_one": devices_one},
    }
    return res


async def post_devices(
    request: Request,
    db: Session,
    raw_data: schemas.PostDevices,
):
    name: str = raw_data.name
    brand: str = raw_data.brand
    category: str = raw_data.category
    price_usd: float = raw_data.price_usd
    specs: str = raw_data.specs

    record_to_be_added = {
        "name": name,
        "brand": brand,
        "specs": specs,
        "category": category,
        "price_usd": price_usd,
    }
    new_devices = models.Devices(**record_to_be_added)
    db.add(new_devices)
    db.commit()
    db.refresh(new_devices)
    devices_inserted_record = new_devices.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_inserted_record": devices_inserted_record},
    }
    return res


async def put_devices_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDevicesId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    brand: str = raw_data.brand
    category: str = raw_data.category
    price_usd: float = raw_data.price_usd
    specs: str = raw_data.specs

    query = db.query(models.Devices)
    query = query.filter(and_(models.Devices.id == id))
    devices_edited_record = query.first()

    if devices_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "brand": brand,
            "specs": specs,
            "category": category,
            "price_usd": price_usd,
        }.items():
            setattr(devices_edited_record, key, value)

        db.commit()

        db.refresh(devices_edited_record)

        devices_edited_record = (
            devices_edited_record.to_dict()
            if hasattr(devices_edited_record, "to_dict")
            else vars(devices_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_edited_record": devices_edited_record},
    }
    return res


async def delete_devices_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Devices)
    query = query.filter(and_(models.Devices.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        devices_deleted = record_to_delete.to_dict()
    else:
        devices_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"devices_deleted": devices_deleted},
    }
    return res


async def delete_ratings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Ratings)
    query = query.filter(and_(models.Ratings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ratings_deleted = record_to_delete.to_dict()
    else:
        ratings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_deleted": ratings_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJtZG1laGVkeWhhc2Fucml5YWQ5NkBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICI2NmQyNmNlM2MyY2Y0YmFjODIwNGRiYjgyN2U4MGUzMCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTE0IiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJNZC5NZWhlZHkgSGFzYW5SaXlhZCIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3ODY5NjkxNiwgImV4cGlyeV90aW1lIjogMTc3ODY5NjkxNn1XSQ7kN6dquoVJ25MRA3dWkBn461WbRY2z51PHj0n4wGRdws5Pp_AGWG9GBWCDbv8ifngGgC_RyfUJAxv6Q1sK",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_aacb801dea3740c3a9b84d550cd12e53",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """mpnj0f9qvrTJlGKLrZUqFqadYoji2PbqcsaaItfbGag="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """mpnj0f9qvrTJlGKLrZUqFqadYoji2PbqcsaaItfbGag="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """mpnj0f9qvrTJlGKLrZUqFqadYoji2PbqcsaaItfbGag=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
