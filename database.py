from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

encoded_password = "Cientra%40123"
DATABASE_URL = url = f"mysql+pymysql://root:{encoded_password}@127.0.0.1:3306/first_database"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)