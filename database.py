

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-aacb801dea3740c3a9b84d550cd12e53-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgwOTIxMDAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmZThjLTJmMDEtNzBlMC1iYzlmLWYzZjIxZDcwZmVkNCJdfSwicnciOnsibnMiOlsiMDE5ZGZlOGMtMmYwMS03MGUwLWJjOWYtZjNmMjFkNzBmZWQ0Il19fSwicmlkIjoiNGQwNGViZGQtMmUyMi00Yjk5LWE4MmMtN2UwMjhhMmVhZWRjIn0.36d7ck1j9N73Ajw1ycUiSEo7aPHEgctGxSV9rFghC0cUXJY63Zsx68erc2ilVSWViNTpUG1-lQwv-G3bdhDTBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

