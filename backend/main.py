from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from decimal import Decimal

from database import get_db, Account

app = FastAPI(
    title="Finance Assistant API",
    description="API for querying account information",
    version="1.0.0"
)

class AccountResponse(BaseModel):
    id: int
    name: str
    account_no: str
    balance: float
    
    class Config:
        from_attributes = True  # Allows conversion from SQLAlchemy models

class AccountCreate(BaseModel):
    name: str
    account_no: str
    balance: float

@app.get("/")
def read_root():
    return {
        "message": "Finance Assistant API is running",
        "version": "1.0.0",
        "docs": "/docs"
    }

# Endpoint 1: Get all accounts
@app.get("/api/accounts", response_model=List[AccountResponse])
def get_all_accounts(db: Session = Depends(get_db)):
    """
    Retrieve all accounts from database
    """
    accounts = db.query(Account).all()
    return accounts

# Endpoint 2: Get account by name
@app.get("/api/accounts/name/{name}", response_model=List[AccountResponse])
def get_account_by_name(name: str, db: Session = Depends(get_db)):
    """
    Reterieve account by customer name

    Args:
        name: Customer's full name (case-insensitive)
    
    Returns:
        Account details if found
    
    Raises:
        404: If account not found
    """
    account = db.query(Account).filter(Account.name.ilike(f"%{name}%")).all()

    if not account:
        raise HTTPException(
            status_code=404,
            detail=f"No account found for name: {name}"
        )
    return account

# Endpoint 3: Get balance by account number
@app.get("/api/balance/{account_num}")
def get_balance(account_no: str, db: Session = Depends(get_db)):
    """        
    Retrieve balance for specific account number
    
    Args:
        account_no: Account number (e.g., ACC001)
    Returns:
        Account number, name, and current balance
    Raises:
        404: If account number not found
    """
    account = db.query(Account).filter(Account.account_no == account_no).first()

    if not account:
        raise HTTPException(
            status_code=404,
            detail=f"Account number {account_no} not found"
        )
    
    return {
        "account_no": account.account_no,
        "name": account.name,
        "balance": float(account.balance)
    }

# Bonus Endpoint: Create new account (for testing)
@app.post("/api/accounts", response_model=AccountResponse)
def create_account(account: AccountCreate, db: Session = Depends(get_db)):
    """
    Create a new account
    Args:
        Account details(name, account_no, balance)
    Return:
        Create account details
    Error: 
        Error 400: account_no already exists 
    """
    existing = db.query(Account).filter(Account.account_no== account.account_no).first()
    
    if existing:
        raise HTTPException(
            status_code=400,
            detail=f"Account number {account.account_no} already exists",
        )

    db_account = Account(
        name= account.name,
        account_no=account.account_no,
        balance= account.balance
    )
    db.add(db_account)
    db.commit()
    db.refresh(db_account)

    return db_account


