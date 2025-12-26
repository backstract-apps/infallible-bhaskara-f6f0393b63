from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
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
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_user_profiles(db: Session):

    query = db.query(models.UserProfiles)

    user_profiles_all = query.all()
    user_profiles_all = (
        [new_data.to_dict() for new_data in user_profiles_all]
        if user_profiles_all
        else user_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_all": user_profiles_all},
    }
    return res


async def get_investments_id(db: Session, id: int):

    query = db.query(models.Investments)
    query = query.filter(and_(models.Investments.id == id))

    investments_one = query.first()

    investments_one = (
        (
            investments_one.to_dict()
            if hasattr(investments_one, "to_dict")
            else vars(investments_one)
        )
        if investments_one
        else investments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"investments_one": investments_one},
    }
    return res


async def post_investments(db: Session, raw_data: schemas.PostInvestments):
    user_id: int = raw_data.user_id
    property_id: int = raw_data.property_id
    tokens_owned: float = raw_data.tokens_owned
    purchase_price_per_token: float = raw_data.purchase_price_per_token
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "property_id": property_id,
        "tokens_owned": tokens_owned,
        "created_at_dt": created_at_dt,
        "purchase_price_per_token": purchase_price_per_token,
    }
    new_investments = models.Investments(**record_to_be_added)
    db.add(new_investments)
    db.commit()
    # db.refresh(new_investments)
    investments_inserted_record = new_investments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"investments_inserted_record": investments_inserted_record},
    }
    return res


async def get_investments(db: Session):

    query = db.query(models.Investments)

    investments_all = query.all()
    investments_all = (
        [new_data.to_dict() for new_data in investments_all]
        if investments_all
        else investments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"investments_all": investments_all},
    }
    return res


async def get_properties_id(db: Session, id: int):

    query = db.query(models.Properties)
    query = query.filter(and_(models.Properties.id == id))

    properties_one = query.first()

    properties_one = (
        (
            properties_one.to_dict()
            if hasattr(properties_one, "to_dict")
            else vars(properties_one)
        )
        if properties_one
        else properties_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_one": properties_one},
    }
    return res


async def get_yield_payouts(db: Session):

    query = db.query(models.YieldPayouts)

    yield_payouts_all = query.all()
    yield_payouts_all = (
        [new_data.to_dict() for new_data in yield_payouts_all]
        if yield_payouts_all
        else yield_payouts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"yield_payouts_all": yield_payouts_all},
    }
    return res


async def delete_user_profiles_id(db: Session, id: int):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_profiles_deleted = record_to_delete.to_dict()
    else:
        user_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_deleted": user_profiles_deleted},
    }
    return res


async def get_properties(db: Session):

    query = db.query(models.Properties)

    properties_all = query.all()
    properties_all = (
        [new_data.to_dict() for new_data in properties_all]
        if properties_all
        else properties_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_all": properties_all},
    }
    return res


async def get_user_profiles_id(db: Session, id: int):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    user_profiles_one = query.first()

    user_profiles_one = (
        (
            user_profiles_one.to_dict()
            if hasattr(user_profiles_one, "to_dict")
            else vars(user_profiles_one)
        )
        if user_profiles_one
        else user_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_one": user_profiles_one},
    }
    return res


async def get_yield_payouts_id(db: Session, id: int):

    query = db.query(models.YieldPayouts)
    query = query.filter(and_(models.YieldPayouts.id == id))

    yield_payouts_one = query.first()

    yield_payouts_one = (
        (
            yield_payouts_one.to_dict()
            if hasattr(yield_payouts_one, "to_dict")
            else vars(yield_payouts_one)
        )
        if yield_payouts_one
        else yield_payouts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"yield_payouts_one": yield_payouts_one},
    }
    return res


async def post_user_profiles(db: Session, raw_data: schemas.PostUserProfiles):
    solana_public_key: str = raw_data.solana_public_key
    email: str = raw_data.email
    kyc_status: str = raw_data.kyc_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "kyc_status": kyc_status,
        "created_at_dt": created_at_dt,
        "solana_public_key": solana_public_key,
    }
    new_user_profiles = models.UserProfiles(**record_to_be_added)
    db.add(new_user_profiles)
    db.commit()
    # db.refresh(new_user_profiles)
    user_profiles_inserted_record = new_user_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_inserted_record": user_profiles_inserted_record},
    }
    return res


async def put_properties_id(db: Session, raw_data: schemas.PutPropertiesId):
    id: int = raw_data.id
    title: str = raw_data.title
    solana_mint_address: str = raw_data.solana_mint_address
    total_token_supply: int = raw_data.total_token_supply
    total_valuation_usd: float = raw_data.total_valuation_usd
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Properties)
    query = query.filter(and_(models.Properties.id == id))
    properties_edited_record = query.first()

    if properties_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "created_at_dt": created_at_dt,
            "total_token_supply": total_token_supply,
            "solana_mint_address": solana_mint_address,
            "total_valuation_usd": total_valuation_usd,
        }.items():
            setattr(properties_edited_record, key, value)

        db.commit()

        # db.refresh(properties_edited_record)

        properties_edited_record = (
            properties_edited_record.to_dict()
            if hasattr(properties_edited_record, "to_dict")
            else vars(properties_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_edited_record": properties_edited_record},
    }
    return res


async def post_yield_payouts(db: Session, raw_data: schemas.PostYieldPayouts):
    user_id: int = raw_data.user_id
    property_id: int = raw_data.property_id
    amount_usd: float = raw_data.amount_usd
    transaction_signature: str = raw_data.transaction_signature
    payout_date_dt: str = convert_to_datetime(raw_data.payout_date_dt)

    record_to_be_added = {
        "user_id": user_id,
        "amount_usd": amount_usd,
        "property_id": property_id,
        "payout_date_dt": payout_date_dt,
        "transaction_signature": transaction_signature,
    }
    new_yield_payouts = models.YieldPayouts(**record_to_be_added)
    db.add(new_yield_payouts)
    db.commit()
    # db.refresh(new_yield_payouts)
    yield_payouts_inserted_record = new_yield_payouts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"yield_payouts_inserted_record": yield_payouts_inserted_record},
    }
    return res


async def post_properties(db: Session, raw_data: schemas.PostProperties):
    title: str = raw_data.title
    solana_mint_address: str = raw_data.solana_mint_address
    total_token_supply: int = raw_data.total_token_supply
    total_valuation_usd: float = raw_data.total_valuation_usd
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "created_at_dt": created_at_dt,
        "total_token_supply": total_token_supply,
        "solana_mint_address": solana_mint_address,
        "total_valuation_usd": total_valuation_usd,
    }
    new_properties = models.Properties(**record_to_be_added)
    db.add(new_properties)
    db.commit()
    # db.refresh(new_properties)
    properties_inserted_record = new_properties.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_inserted_record": properties_inserted_record},
    }
    return res


async def put_user_profiles_id(db: Session, raw_data: schemas.PutUserProfilesId):
    id: int = raw_data.id
    solana_public_key: str = raw_data.solana_public_key
    email: str = raw_data.email
    kyc_status: str = raw_data.kyc_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))
    user_profiles_edited_record = query.first()

    if user_profiles_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "kyc_status": kyc_status,
            "created_at_dt": created_at_dt,
            "solana_public_key": solana_public_key,
        }.items():
            setattr(user_profiles_edited_record, key, value)

        db.commit()

        # db.refresh(user_profiles_edited_record)

        user_profiles_edited_record = (
            user_profiles_edited_record.to_dict()
            if hasattr(user_profiles_edited_record, "to_dict")
            else vars(user_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_edited_record": user_profiles_edited_record},
    }
    return res


async def put_yield_payouts_id(db: Session, raw_data: schemas.PutYieldPayoutsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    property_id: int = raw_data.property_id
    amount_usd: float = raw_data.amount_usd
    transaction_signature: str = raw_data.transaction_signature
    payout_date_dt: str = convert_to_datetime(raw_data.payout_date_dt)

    query = db.query(models.YieldPayouts)
    query = query.filter(and_(models.YieldPayouts.id == id))
    yield_payouts_edited_record = query.first()

    if yield_payouts_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "amount_usd": amount_usd,
            "property_id": property_id,
            "payout_date_dt": payout_date_dt,
            "transaction_signature": transaction_signature,
        }.items():
            setattr(yield_payouts_edited_record, key, value)

        db.commit()

        # db.refresh(yield_payouts_edited_record)

        yield_payouts_edited_record = (
            yield_payouts_edited_record.to_dict()
            if hasattr(yield_payouts_edited_record, "to_dict")
            else vars(yield_payouts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"yield_payouts_edited_record": yield_payouts_edited_record},
    }
    return res


async def put_investments_id(db: Session, raw_data: schemas.PutInvestmentsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    property_id: int = raw_data.property_id
    tokens_owned: float = raw_data.tokens_owned
    purchase_price_per_token: float = raw_data.purchase_price_per_token
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Investments)
    query = query.filter(and_(models.Investments.id == id))
    investments_edited_record = query.first()

    if investments_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "property_id": property_id,
            "tokens_owned": tokens_owned,
            "created_at_dt": created_at_dt,
            "purchase_price_per_token": purchase_price_per_token,
        }.items():
            setattr(investments_edited_record, key, value)

        db.commit()

        # db.refresh(investments_edited_record)

        investments_edited_record = (
            investments_edited_record.to_dict()
            if hasattr(investments_edited_record, "to_dict")
            else vars(investments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"investments_edited_record": investments_edited_record},
    }
    return res


async def delete_yield_payouts_id(db: Session, id: int):

    query = db.query(models.YieldPayouts)
    query = query.filter(and_(models.YieldPayouts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        yield_payouts_deleted = record_to_delete.to_dict()
    else:
        yield_payouts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"yield_payouts_deleted": yield_payouts_deleted},
    }
    return res


async def delete_investments_id(db: Session, id: int):

    query = db.query(models.Investments)
    query = query.filter(and_(models.Investments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        investments_deleted = record_to_delete.to_dict()
    else:
        investments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"investments_deleted": investments_deleted},
    }
    return res


async def delete_properties_id(db: Session, id: int):

    query = db.query(models.Properties)
    query = query.filter(and_(models.Properties.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        properties_deleted = record_to_delete.to_dict()
    else:
        properties_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_deleted": properties_deleted},
    }
    return res
