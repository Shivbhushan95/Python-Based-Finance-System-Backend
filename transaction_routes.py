from fastapi import APIRouter, Depends, Query, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
import csv
import io

from ..dependencies import get_db, get_current_user
from ..models import Transaction
from ..schemas import TransactionCreate, TransactionUpdate

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.post("/")
def create(tx: TransactionCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if tx.type not in ["income", "expense"]:
        raise HTTPException(status_code=400, detail="type must be income or expense")
    new_tx = Transaction(**tx.dict(), user_id=user.id)
    db.add(new_tx)
    db.commit()
    db.refresh(new_tx)
    return new_tx

@router.get("/")
def get_all(
    type: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    date_filter: Optional[date] = Query(None, alias="date"),
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    query = db.query(Transaction).filter(Transaction.user_id == user.id)
    if type:
        query = query.filter(Transaction.type == type)
    if category:
        query = query.filter(Transaction.category == category)
    if date_filter:
        query = query.filter(Transaction.date == date_filter)
    return query.all()

@router.put("/{transaction_id}")
def update(transaction_id: int, tx: TransactionUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    db_tx = db.query(Transaction).filter(Transaction.id == transaction_id, Transaction.user_id == user.id).first()
    if not db_tx:
        raise HTTPException(status_code=404, detail="Transaction not found")
    for key, value in tx.dict(exclude_unset=True).items():
        setattr(db_tx, key, value)
    db.commit()
    db.refresh(db_tx)
    return db_tx

@router.delete("/{transaction_id}")
def delete(transaction_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    db_tx = db.query(Transaction).filter(Transaction.id == transaction_id, Transaction.user_id == user.id).first()
    if not db_tx:
        raise HTTPException(status_code=404, detail="Transaction not found")
    db.delete(db_tx)
    db.commit()
    return {"message": "Transaction deleted successfully"}

@router.get("/export/csv")
def export_transactions_csv(db: Session = Depends(get_db), user=Depends(get_current_user)):
    transactions = db.query(Transaction).filter(Transaction.user_id == user.id).all()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "amount", "type", "category", "date", "notes"])
    for tx in transactions:
        writer.writerow([tx.id, tx.amount, tx.type, tx.category, tx.date, tx.notes])
    output.seek(0)
    return StreamingResponse(output, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=transactions.csv"})
