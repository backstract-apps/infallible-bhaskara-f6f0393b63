

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-166c65d7121b48fa9e016d0651a3466c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3NjI0MDgsInAiOnsicm9hIjp7Im5zIjpbImVjZGM0NDRmLWZhZGItNDU3MC1iMDNkLTM1OTA1MmQ5MjBiNSJdfSwicnciOnsibnMiOlsiZWNkYzQ0NGYtZmFkYi00NTcwLWIwM2QtMzU5MDUyZDkyMGI1Il19fSwicmlkIjoiMDk0MDZmNzctOGFjNy00YTUxLTllMjUtOWY2NDVkZGY3YWQ2In0.7H0RdoU_b1eVilWvmplSKEU7rtQjg-V-MvaYftbruhttNUZWFshNh34SthhRtmGGB9gEz8Vgro9mSy31n2lrDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

