from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Employees(BaseModel):
    user_id: int
    name: str
    phone: Optional[str]=None
    department: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadEmployees(BaseModel):
    user_id: int
    name: str
    phone: Optional[str]=None
    department: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    shift_id: int
    employee_id: int
    message: str
    status: str
    sent_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    shift_id: int
    employee_id: int
    message: str
    status: str
    sent_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Shifts(BaseModel):
    employee_id: Optional[Union[int, float]]=None
    title: str
    shift_date: str
    start_time_dt: Any
    end_time_dt: Any
    location: str
    role: str
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadShifts(BaseModel):
    employee_id: Optional[Union[int, float]]=None
    title: str
    shift_date: str
    start_time_dt: Any
    end_time_dt: Any
    location: str
    role: str
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostEmployees(BaseModel):
    user_id: int = Field(...)
    name: str = Field(..., max_length=100)
    phone: Optional[str]=None
    department: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    name: str = Field(..., max_length=100)
    phone: Optional[str]=None
    department: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostShifts(BaseModel):
    employee_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=150)
    shift_date: str = Field(..., max_length=100)
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    location: str = Field(..., max_length=200)
    role: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutShiftsId(BaseModel):
    id: str = Field(..., max_length=100)
    employee_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=150)
    shift_date: str = Field(..., max_length=100)
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    location: str = Field(..., max_length=200)
    role: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    shift_id: Union[int, float] = Field(...)
    employee_id: Union[int, float] = Field(...)
    message: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    shift_id: Union[int, float] = Field(...)
    employee_id: Union[int, float] = Field(...)
    message: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShiftsIdQueryParams(BaseModel):
    """Query parameter validation for get_shifts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShiftsIdQueryParams(BaseModel):
    """Query parameter validation for delete_shifts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
