from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Contacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    other_details: Optional[str]=None
    company_id: Optional[int]=None


class ReadContacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    other_details: Optional[str]=None
    company_id: Optional[int]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    description: Optional[str]=None
    activity_date: Optional[Any]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    user_id: Optional[int]=None


class ReadActivities(BaseModel):
    description: Optional[str]=None
    activity_date: Optional[Any]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    internal_details: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    internal_details: Optional[str]=None
    class Config:
        from_attributes = True




class PutContactsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    other_details: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None
    internal_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    industry: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    description: Optional[str]=None
    activity_date: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    description: Optional[str]=None
    activity_date: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    internal_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    other_details: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True

