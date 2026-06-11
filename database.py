

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5bef4e7d523c4bfda3f204b98678fbf4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODExNjM1MDUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWViNTllLTJjMDEtN2IzNS04MDRiLWYwMWQzMGIyYWMxNSJdfSwicnciOnsibnMiOlsiMDE5ZWI1OWUtMmMwMS03YjM1LTgwNGItZjAxZDMwYjJhYzE1Il19fSwicmlkIjoiMzA5Mzk5MmUtNWZhNi00YmIwLWFmMDgtMmFlY2I0ZmFlYmU0In0.IM9fWq-YEImzJjW9ctHVitCardmskIoTkJkVO5nLTvmr_ho1eMgGTOReTV-aUBOouAuiKaG2A40n1IvJC2nSDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

