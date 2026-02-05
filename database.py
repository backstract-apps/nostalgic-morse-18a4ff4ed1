

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-76c2737ea1a841588fa0a6af2436be41-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAyNTkzOTYsInAiOnsicm9hIjp7Im5zIjpbIjllZWU4YWI3LWU5MzctNDQ0ZS1iZTY4LWVjMjU4ZjViNDFkYyJdfSwicnciOnsibnMiOlsiOWVlZThhYjctZTkzNy00NDRlLWJlNjgtZWMyNThmNWI0MWRjIl19fSwicmlkIjoiNWU0ZGI0YWYtODE0Yy00OGE4LThlMTgtYmE3MmE3ZWIxYmQyIn0.soy2JeoMi49CVTNqEiBdY3EKcupCtHuC3qrTnvzdEC60U6s8qH9azxt4AH3IENTllHMKhPR6JRDW5asxAn1ZCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

