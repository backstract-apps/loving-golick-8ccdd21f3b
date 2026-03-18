

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-66827b9ffb8c4e1b8c2ac2884988780a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM4MjI1ODksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQwMDEwLTljMDEtNzU0Yy04ZGE0LTc1MzQ1MzE0ZGJlNyJdfSwicnciOnsibnMiOlsiMDE5ZDAwMTAtOWMwMS03NTRjLThkYTQtNzUzNDUzMTRkYmU3Il19fSwicmlkIjoiZjVmMTk5MDAtYjljZC00MWU3LWExYmEtMjJhZDAyZjFjYzBkIn0.HLethAOpNEDSKfzC7hNJngwPP2nWees7wz5N0oGcH-j5oNE7Y84ZQtlnrtPsEqBTRWuRpn9UxZrVfKZUSE3iAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

