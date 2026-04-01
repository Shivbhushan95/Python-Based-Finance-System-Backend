from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from ..dependencies import get_db, get_current_user
from ..models import Transaction

router = APIRouter(prefix="/summary", tags=["Summary"])

@router.get("/")
def summary(db: Session = Depends(get_db), user=Depends(get_current_user)):
    income = db.query(func.sum(Transaction.amount)).filter(Transaction.type=="income", Transaction.user_id == user.id).scalar() or 0
    expense = db.query(func.sum(Transaction.amount)).filter(Transaction.type=="expense", Transaction.user_id == user.id).scalar() or 0
    return {"income": income, "expense": expense, "balance": income - expense}

@router.get("/category-breakdown")
def category_breakdown(db: Session = Depends(get_db), user=Depends(get_current_user)):
    data = db.query(Transaction.category, func.sum(Transaction.amount)).filter(Transaction.user_id == user.id).group_by(Transaction.category).all()
    return [{"category": row[0], "total": row[1]} for row in data]

@router.get("/monthly")
def monthly_summary(db: Session = Depends(get_db), user=Depends(get_current_user)):
    data = db.query(extract("month", Transaction.date), Transaction.type, func.sum(Transaction.amount)).filter(Transaction.user_id == user.id).group_by(extract("month", Transaction.date), Transaction.type).all()
    return [{"month": int(row[0]), "type": row[1], "total": row[2]} for row in data]
