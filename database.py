

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e9a0bdecdd6148f3aa631b4473375726-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODEwNzM0MzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWViMDNmLWRjMDEtNzYzOS1hMmY2LTdjMzg3OWJmZmFhMSJdfSwicnciOnsibnMiOlsiMDE5ZWIwM2YtZGMwMS03NjM5LWEyZjYtN2MzODc5YmZmYWExIl19fSwicmlkIjoiM2YyZGVjNWYtMzMwYi00MjlhLWIzNzAtMGE5MjM2ZDhlZjI1In0.BnBrIbrAQyXoTAuQdPPCT2vs2YCEQkUQigb8le5oFU3pX9EgkiBLWlamIdopcSJpNur_yxjg31Hf8dBdriWcCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

