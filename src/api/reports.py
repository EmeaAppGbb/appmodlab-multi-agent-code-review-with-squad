from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional

from src.database import get_db
from src.models.payment import Payment
from src.models.transaction import Transaction
from src.middleware.auth import get_current_user
from src.models.user import User

router = APIRouter()


@router.get("/reports/transactions")
async def get_transaction_report(
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    merchant_id: Optional[int] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # ISSUE: No admin check - any authenticated user can generate reports
    
    # ISSUE: Date parsing without validation
    if start_date:
        start = datetime.fromisoformat(start_date)
    else:
        start = datetime.utcnow() - timedelta(days=30)
    
    if end_date:
        end = datetime.fromisoformat(end_date)
    else:
        end = datetime.utcnow()
    
    # ISSUE: Building query without pagination - can return huge datasets
    query = db.query(Transaction).filter(
        Transaction.created_at >= start,
        Transaction.created_at <= end
    )
    
    if merchant_id:
        # ISSUE: N+1 query - joining through payment without proper eager loading
        query = query.join(Payment).filter(Payment.merchant_id == merchant_id)
    
    transactions = query.all()
    
    # ISSUE: Processing large datasets in memory
    report = {
        "total_transactions": len(transactions),
        "total_amount": sum(t.amount for t in transactions),
        "transactions_by_status": {}
    }
    
    # ISSUE: Inefficient aggregation in Python instead of SQL
    for trans in transactions:
        status = trans.status
        if status not in report["transactions_by_status"]:
            report["transactions_by_status"][status] = {"count": 0, "amount": 0}
        report["transactions_by_status"][status]["count"] += 1
        report["transactions_by_status"][status]["amount"] += trans.amount
    
    return report


@router.get("/reports/export")
async def export_report(
    format: str = Query("csv"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # ISSUE: No format validation
    # ISSUE: Exports all data without filters or pagination
    # ISSUE: Synchronous processing of potentially large datasets
    
    payments = db.query(Payment).all()
    
    if format == "csv":
        # ISSUE: Building CSV in memory - memory issue for large datasets
        csv_data = "id,merchant_id,amount,currency,status,created_at\n"
        for p in payments:
            csv_data += f"{p.id},{p.merchant_id},{p.amount},{p.currency},{p.status},{p.created_at}\n"
        return {"data": csv_data}
    
    # ISSUE: Different response format for different formats
    return {"error": "Unsupported format"}
