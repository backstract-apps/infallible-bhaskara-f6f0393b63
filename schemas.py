from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class UserProfiles(BaseModel):
    solana_public_key: Optional[str]=None
    email: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    solana_public_key: Optional[str]=None
    email: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Properties(BaseModel):
    title: Optional[str]=None
    solana_mint_address: Optional[str]=None
    total_token_supply: Optional[int]=None
    total_valuation_usd: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadProperties(BaseModel):
    title: Optional[str]=None
    solana_mint_address: Optional[str]=None
    total_token_supply: Optional[int]=None
    total_valuation_usd: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Investments(BaseModel):
    user_id: Optional[int]=None
    property_id: Optional[int]=None
    tokens_owned: Optional[float]=None
    purchase_price_per_token: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadInvestments(BaseModel):
    user_id: Optional[int]=None
    property_id: Optional[int]=None
    tokens_owned: Optional[float]=None
    purchase_price_per_token: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class YieldPayouts(BaseModel):
    user_id: Optional[int]=None
    property_id: Optional[int]=None
    amount_usd: Optional[float]=None
    transaction_signature: Optional[str]=None
    payout_date_dt: Optional[Any]=None


class ReadYieldPayouts(BaseModel):
    user_id: Optional[int]=None
    property_id: Optional[int]=None
    amount_usd: Optional[float]=None
    transaction_signature: Optional[str]=None
    payout_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostInvestments(BaseModel):
    user_id: Optional[int]=None
    property_id: Optional[int]=None
    tokens_owned: Optional[Any]=None
    purchase_price_per_token: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    solana_public_key: Optional[str]=None
    email: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPropertiesId(BaseModel):
    id: int = Field(...)
    title: Optional[str]=None
    solana_mint_address: Optional[str]=None
    total_token_supply: Optional[int]=None
    total_valuation_usd: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostYieldPayouts(BaseModel):
    user_id: Optional[int]=None
    property_id: Optional[int]=None
    amount_usd: Optional[Any]=None
    transaction_signature: Optional[str]=None
    payout_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProperties(BaseModel):
    title: Optional[str]=None
    solana_mint_address: Optional[str]=None
    total_token_supply: Optional[int]=None
    total_valuation_usd: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: int = Field(...)
    solana_public_key: Optional[str]=None
    email: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutYieldPayoutsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    property_id: Optional[int]=None
    amount_usd: Optional[Any]=None
    transaction_signature: Optional[str]=None
    payout_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInvestmentsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    property_id: Optional[int]=None
    tokens_owned: Optional[Any]=None
    purchase_price_per_token: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetInvestmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_investments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPropertiesIdQueryParams(BaseModel):
    """Query parameter validation for get_properties_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetYieldPayoutsIdQueryParams(BaseModel):
    """Query parameter validation for get_yield_payouts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteYieldPayoutsIdQueryParams(BaseModel):
    """Query parameter validation for delete_yield_payouts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInvestmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_investments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePropertiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_properties_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
