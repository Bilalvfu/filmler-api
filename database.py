import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

# Ortam değişkeni verilmezse yerelde SQLite veritabanı kullanılır
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./films.db")

# check_same_thread yalnızca SQLite bağlantıları için geçerlidir
connect_args = (
    {"check_same_thread": False}
    if SQLALCHEMY_DATABASE_URL.startswith("sqlite")
    else {}
)

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args=connect_args)

# Her istek (request) için veritabanı oturumu açacak sınıf
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Modellerimizin miras alacağı temel sınıf (Base)
Base = declarative_base()

# FastAPI bağımlılığı (Dependency Injection) için veritabanı oturumu sağlayan fonksiyon
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
