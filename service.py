from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def put_contacts_id(db: Session, raw_data: schemas.PutContactsId):
    id: int = raw_data.id
    name: str = raw_data.name
    phone_number: str = raw_data.phone_number
    email_address: str = raw_data.email_address
    other_details: str = raw_data.other_details
    company_id: int = raw_data.company_id

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))
    contacts_edited_record = query.first()

    if contacts_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "company_id": company_id,
            "phone_number": phone_number,
            "email_address": email_address,
            "other_details": other_details,
        }.items():
            setattr(contacts_edited_record, key, value)

        db.commit()
        db.refresh(contacts_edited_record)

        contacts_edited_record = (
            contacts_edited_record.to_dict()
            if hasattr(contacts_edited_record, "to_dict")
            else vars(contacts_edited_record)
        )
    res = {
        "contacts_edited_record": contacts_edited_record,
    }
    return res


async def delete_contacts_id(db: Session, id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contacts_deleted = record_to_delete.to_dict()
    else:
        contacts_deleted = record_to_delete
    res = {
        "contacts_deleted": contacts_deleted,
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "users_one": users_one,
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name
    internal_details: str = raw_data.internal_details

    record_to_be_added = {"name": name, "internal_details": internal_details}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "users_inserted_record": users_inserted_record,
    }
    return res


async def get_companies(db: Session):

    query = db.query(models.Companies)

    companies_all = query.all()
    companies_all = (
        [new_data.to_dict() for new_data in companies_all]
        if companies_all
        else companies_all
    )
    res = {
        "companies_all": companies_all,
    }
    return res


async def get_companies_id(db: Session, id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))

    companies_one = query.first()

    companies_one = (
        (
            companies_one.to_dict()
            if hasattr(companies_one, "to_dict")
            else vars(companies_one)
        )
        if companies_one
        else companies_one
    )

    res = {
        "companies_one": companies_one,
    }
    return res


async def post_companies(db: Session, raw_data: schemas.PostCompanies):
    name: str = raw_data.name
    address: str = raw_data.address
    industry: str = raw_data.industry

    record_to_be_added = {"name": name, "address": address, "industry": industry}
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "companies_inserted_record": companies_inserted_record,
    }
    return res


async def put_companies_id(db: Session, raw_data: schemas.PutCompaniesId):
    id: int = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    industry: str = raw_data.industry

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "industry": industry,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()
        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )
    res = {
        "companies_edited_record": companies_edited_record,
    }
    return res


async def delete_companies_id(db: Session, id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        companies_deleted = record_to_delete.to_dict()
    else:
        companies_deleted = record_to_delete
    res = {
        "companies_deleted": companies_deleted,
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )
    res = {
        "activities_all": activities_all,
    }
    return res


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "activities_one": activities_one,
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    description: str = raw_data.description
    activity_date: str = raw_data.activity_date
    contact_id: int = raw_data.contact_id
    company_id: int = raw_data.company_id
    user_id: int = raw_data.user_id

    record_to_be_added = {
        "user_id": user_id,
        "company_id": company_id,
        "contact_id": contact_id,
        "description": description,
        "activity_date": activity_date,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "activities_inserted_record": activities_inserted_record,
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    description: str = raw_data.description
    activity_date: str = raw_data.activity_date
    contact_id: int = raw_data.contact_id
    company_id: int = raw_data.company_id
    user_id: int = raw_data.user_id

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "company_id": company_id,
            "contact_id": contact_id,
            "description": description,
            "activity_date": activity_date,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )
    res = {
        "activities_edited_record": activities_edited_record,
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete
    res = {
        "activities_deleted": activities_deleted,
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    name: str = raw_data.name
    internal_details: str = raw_data.internal_details

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "internal_details": internal_details,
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
        "users_edited_record": users_edited_record,
    }
    return res


async def delete_users_id(db: Session, id: int):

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
        "users_deleted": users_deleted,
    }
    return res


async def get_contacts_id(db: Session, id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))

    contacts_one = query.first()

    contacts_one = (
        (
            contacts_one.to_dict()
            if hasattr(contacts_one, "to_dict")
            else vars(contacts_one)
        )
        if contacts_one
        else contacts_one
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_contacts(db: Session):

    query = db.query(models.Contacts)

    contacts_all = query.all()
    contacts_all = (
        [new_data.to_dict() for new_data in contacts_all]
        if contacts_all
        else contacts_all
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_contacts(db: Session, raw_data: schemas.PostContacts):
    name: str = raw_data.name
    phone_number: str = raw_data.phone_number
    email_address: str = raw_data.email_address
    other_details: str = raw_data.other_details
    company_id: int = raw_data.company_id

    record_to_be_added = {
        "name": name,
        "company_id": company_id,
        "phone_number": phone_number,
        "email_address": email_address,
        "other_details": other_details,
    }
    new_contacts = models.Contacts(**record_to_be_added)
    db.add(new_contacts)
    db.commit()
    db.refresh(new_contacts)
    contacts_inserted_record = new_contacts.to_dict()

    bucket_name = "backstract-testing"
    region_name = "ap-south-1"
    file_path = "resources"

    s3_client = boto3.client(
        "s3",
        aws_access_key_id="AKIATET5D5CPSTHVVX25",
        aws_secret_access_key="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",
        aws_session_token=None,  # Optional, can be removed if not used
        region_name="ap-south-1",
    )

    # Read file content
    file_content = await file_upload.read()

    name = file_upload.filename
    file_path = file_path + "/" + name

    import mimetypes

    file_upload.file.seek(0)

    content_type = mimetypes.guess_type(name)[0] or "application/octet-stream"
    s3_client.upload_fileobj(
        file_upload.file, bucket_name, name, ExtraArgs={"ContentType": content_type}
    )

    file_type = Path(file_upload.filename).suffix
    file_size = 200

    file_url = f"https://{bucket_name}.s3.amazonaws.com/{name}"

    file_returks = file_url

    for loop_var in range(1, 10):

        # asdasd
        while name == phone_number:

            asdasd = aliased(models.Companies)
            query = db.query(models.Companies, asdasd)

            query = query.join(
                asdasd, and_(models.Companies.name != models.Companies.industry)
            )
            user_list = query.count() > 0

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res
