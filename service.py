from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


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


async def get_weather_reports(request: Request, db: Session):

    query = db.query(models.WeatherReports)

    weather_reports_all = query.all()
    weather_reports_all = (
        [new_data.to_dict() for new_data in weather_reports_all]
        if weather_reports_all
        else weather_reports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weather_reports_all": weather_reports_all},
    }
    return res


async def get_weather_reports_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.WeatherReports)
    query = query.filter(and_(models.WeatherReports.id == id))

    weather_reports_one = query.first()

    weather_reports_one = (
        (
            weather_reports_one.to_dict()
            if hasattr(weather_reports_one, "to_dict")
            else vars(weather_reports_one)
        )
        if weather_reports_one
        else weather_reports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weather_reports_one": weather_reports_one},
    }
    return res


async def get_training_progress(request: Request, db: Session):

    query = db.query(models.TrainingProgress)

    training_progress_all = query.all()
    training_progress_all = (
        [new_data.to_dict() for new_data in training_progress_all]
        if training_progress_all
        else training_progress_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"training_progress_all": training_progress_all},
    }
    return res


async def get_training_progress_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.TrainingProgress)
    query = query.filter(and_(models.TrainingProgress.id == id))

    training_progress_one = query.first()

    training_progress_one = (
        (
            training_progress_one.to_dict()
            if hasattr(training_progress_one, "to_dict")
            else vars(training_progress_one)
        )
        if training_progress_one
        else training_progress_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"training_progress_one": training_progress_one},
    }
    return res


async def post_training_progress(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrainingProgress,
):
    student_id: Union[int, float] = raw_data.student_id
    instructor_id: Union[int, float] = raw_data.instructor_id
    level: str = raw_data.level
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "level": level,
        "status": status,
        "student_id": student_id,
        "created_at_dt": created_at_dt,
        "instructor_id": instructor_id,
    }
    new_training_progress = models.TrainingProgress(**record_to_be_added)
    db.add(new_training_progress)
    db.commit()
    # db.refresh(new_training_progress)
    training_progress_inserted_record = new_training_progress.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "training_progress_inserted_record": training_progress_inserted_record
        },
    }
    return res


async def put_training_progress_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTrainingProgressId,
):
    id: Union[int, float] = raw_data.id
    student_id: Union[int, float] = raw_data.student_id
    instructor_id: Union[int, float] = raw_data.instructor_id
    level: str = raw_data.level
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.TrainingProgress)
    query = query.filter(and_(models.TrainingProgress.id == id))
    training_progress_edited_record = query.first()

    if training_progress_edited_record:
        for key, value in {
            "id": id,
            "level": level,
            "status": status,
            "student_id": student_id,
            "created_at_dt": created_at_dt,
            "instructor_id": instructor_id,
        }.items():
            setattr(training_progress_edited_record, key, value)

        db.commit()

        # db.refresh(training_progress_edited_record)

        training_progress_edited_record = (
            training_progress_edited_record.to_dict()
            if hasattr(training_progress_edited_record, "to_dict")
            else vars(training_progress_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"training_progress_edited_record": training_progress_edited_record},
    }
    return res


async def delete_training_progress_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.TrainingProgress)
    query = query.filter(and_(models.TrainingProgress.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        training_progress_deleted = record_to_delete.to_dict()
    else:
        training_progress_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"training_progress_deleted": training_progress_deleted},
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
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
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
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    rating: float = raw_data.rating
    is_verified: Union[int, float] = raw_data.is_verified

    record_to_be_added = {
        "rating": rating,
        "user_id": user_id,
        "full_name": full_name,
        "is_verified": is_verified,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    rating: float = raw_data.rating
    is_verified: Union[int, float] = raw_data.is_verified

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "user_id": user_id,
            "full_name": full_name,
            "is_verified": is_verified,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def post_weather_reports(
    request: Request,
    db: Session,
    raw_data: schemas.PostWeatherReports,
):
    status_color: str = raw_data.status_color
    wind_speed: float = raw_data.wind_speed
    recorded_at_dt: str = convert_to_datetime(raw_data.recorded_at_dt)

    record_to_be_added = {
        "wind_speed": wind_speed,
        "status_color": status_color,
        "recorded_at_dt": recorded_at_dt,
    }
    new_weather_reports = models.WeatherReports(**record_to_be_added)
    db.add(new_weather_reports)
    db.commit()
    # db.refresh(new_weather_reports)
    weather_reports_inserted_record = new_weather_reports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weather_reports_inserted_record": weather_reports_inserted_record},
    }
    return res


async def put_weather_reports_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWeatherReportsId,
):
    id: Union[int, float] = raw_data.id
    status_color: str = raw_data.status_color
    wind_speed: float = raw_data.wind_speed
    recorded_at_dt: str = convert_to_datetime(raw_data.recorded_at_dt)

    query = db.query(models.WeatherReports)
    query = query.filter(and_(models.WeatherReports.id == id))
    weather_reports_edited_record = query.first()

    if weather_reports_edited_record:
        for key, value in {
            "id": id,
            "wind_speed": wind_speed,
            "status_color": status_color,
            "recorded_at_dt": recorded_at_dt,
        }.items():
            setattr(weather_reports_edited_record, key, value)

        db.commit()

        # db.refresh(weather_reports_edited_record)

        weather_reports_edited_record = (
            weather_reports_edited_record.to_dict()
            if hasattr(weather_reports_edited_record, "to_dict")
            else vars(weather_reports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weather_reports_edited_record": weather_reports_edited_record},
    }
    return res


async def delete_weather_reports_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.WeatherReports)
    query = query.filter(and_(models.WeatherReports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        weather_reports_deleted = record_to_delete.to_dict()
    else:
        weather_reports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"weather_reports_deleted": weather_reports_deleted},
    }
    return res


async def get_bookings(request: Request, db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def get_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def post_bookings(
    request: Request,
    db: Session,
    raw_data: schemas.PostBookings,
):
    customer_id: Union[int, float] = raw_data.customer_id
    pilot_id: Union[int, float] = raw_data.pilot_id
    driver_id: Union[int, float] = raw_data.driver_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "pilot_id": pilot_id,
        "driver_id": driver_id,
        "customer_id": customer_id,
        "created_at_dt": created_at_dt,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    # db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBookingsId,
):
    id: Union[int, float] = raw_data.id
    customer_id: Union[int, float] = raw_data.customer_id
    pilot_id: Union[int, float] = raw_data.pilot_id
    driver_id: Union[int, float] = raw_data.driver_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "pilot_id": pilot_id,
            "driver_id": driver_id,
            "customer_id": customer_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()

        # db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res
