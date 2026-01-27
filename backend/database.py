from sqlalchemy import create_engine, Column, Integer, String, DECIMAL, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Database URL
DATABASE_URL="postgresql://satyamsolanki@localhost:5432/finance_assistant"

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL, echo=True)  # echo=True shows SQL queries in terminal

# Create SessionLocal class - each instance will be a database session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class for models
Base = declarative_base()

# Define Account model (maps to accounts table)
class Account(Base):
    __tablename__ = "accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    account_no = Column(String(20), unique=True, nullable=False, index=True)
    balance = Column(DECIMAL(12, 2), nullable=False, default=0.00)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)

# Dependency to get database session
def get_db():
    db = SessionLocal() #creates new session for every request
    try:
        yield db #provides session to the request
    finally:
        db.close() # session closes after use

    