from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    rating: Optional[float]=None
    is_verified: Optional[Union[int, float]]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    rating: Optional[float]=None
    is_verified: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    pilot_id: Optional[Union[int, float]]=None
    driver_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBookings(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    pilot_id: Optional[Union[int, float]]=None
    driver_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TrainingProgress(BaseModel):
    student_id: Optional[Union[int, float]]=None
    instructor_id: Optional[Union[int, float]]=None
    level: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTrainingProgress(BaseModel):
    student_id: Optional[Union[int, float]]=None
    instructor_id: Optional[Union[int, float]]=None
    level: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WeatherReports(BaseModel):
    status_color: Optional[str]=None
    wind_speed: Optional[float]=None
    recorded_at_dt: Optional[Any]=None


class ReadWeatherReports(BaseModel):
    status_color: Optional[str]=None
    wind_speed: Optional[float]=None
    recorded_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTrainingProgress(BaseModel):
    student_id: Optional[Union[int, float]]=None
    instructor_id: Optional[Union[int, float]]=None
    level: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTrainingProgressId(BaseModel):
    id: Union[int, float] = Field(...)
    student_id: Optional[Union[int, float]]=None
    instructor_id: Optional[Union[int, float]]=None
    level: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    rating: Optional[Any]=None
    is_verified: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    rating: Optional[Any]=None
    is_verified: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostWeatherReports(BaseModel):
    status_color: Optional[str]=None
    wind_speed: Optional[Any]=None
    recorded_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWeatherReportsId(BaseModel):
    id: Union[int, float] = Field(...)
    status_color: Optional[str]=None
    wind_speed: Optional[Any]=None
    recorded_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    pilot_id: Optional[Union[int, float]]=None
    driver_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: Union[int, float] = Field(...)
    customer_id: Optional[Union[int, float]]=None
    pilot_id: Optional[Union[int, float]]=None
    driver_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWeatherReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_weather_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTrainingProgressIdQueryParams(BaseModel):
    """Query parameter validation for get_training_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTrainingProgressIdQueryParams(BaseModel):
    """Query parameter validation for delete_training_progress_id"""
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


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWeatherReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_weather_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
