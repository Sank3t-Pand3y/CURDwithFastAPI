from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:201810042@localhost:5432/sanket"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)