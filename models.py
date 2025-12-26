from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class UserProfiles(Base):
    __tablename__ = 'user_profiles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    solana_public_key = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    kyc_status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Properties(Base):
    __tablename__ = 'properties'
    id = Column(Integer, primary_key=True, autoincrement=True )
    title = Column(String, primary_key=False )
    solana_mint_address = Column(String, primary_key=False )
    total_token_supply = Column(Integer, primary_key=False )
    total_valuation_usd = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Investments(Base):
    __tablename__ = 'investments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    property_id = Column(Integer, primary_key=False )
    tokens_owned = Column(Float, primary_key=False )
    purchase_price_per_token = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class YieldPayouts(Base):
    __tablename__ = 'yield_payouts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    property_id = Column(Integer, primary_key=False )
    amount_usd = Column(Float, primary_key=False )
    transaction_signature = Column(String, primary_key=False )
    payout_date_dt = Column(DateTime, primary_key=False )


