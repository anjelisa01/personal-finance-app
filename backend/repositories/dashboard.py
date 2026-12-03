from sqlalchemy import select,cast, Date, func,and_,Interval,case
from sqlalchemy.orm import Session

from models.account import Account
from models.transaction import Transaction
from models.category import Category
from models.budget import Budget

from core.logger import logger


class DashboardRepo:
    def __init__(self, db: Session):
        self.db = db

    def get_last_10_transactions(self,user_id:int):
        #join with account table
        stmt = (
            select(Account, Transaction)
            .outerjoin(Transaction, Transaction.account_id == Account.id)
            .where(Account.user_id == user_id,)
            .order_by(Transaction.created_at.desc())
            .limit(10)
        )
        result = self.db.execute(stmt).all()
        logger.info("REPO: Get last 10 Transaction account id=%s", user_id)

        return [
            {
                "account": {
                    #"id": account.id,
                    "name": account.account_name,
                },
                "transaction": {
                    "id": transaction.id if transaction else None,
                    "transaction_type":transaction.transaction_type if transaction else None,
                    "amount": transaction.amount if transaction else None,
                    "created_at": transaction.created_at if transaction else None,
                    "title":transaction.title if transaction else None,
                }
            }
            for account, transaction in result
        ]

    def money_flow(self,user_id:int,month: str = None):
        month_start = (
            cast(month + "-01", Date)
            if month
            else func.date_trunc("month", func.current_date())
        )

        month_end = month_start + cast("1 month", Interval)
        stmt = (
            select(
                Account.account_name,
                Transaction.transaction_type,
                func.sum(Transaction.amount).label("total_this_month"),
                func.count(Transaction.id).label("transactions_count"),)
            .join(
                Transaction, Transaction.account_id == Account.id)
            .where(
                Account.user_id == user_id,
                Transaction.created_at >= month_start,
                Transaction.created_at < month_end,
                )
            .group_by(
                Account.account_name,
                Transaction.transaction_type,
                )
        )
        result = self.db.execute(stmt).all()
        logger.info("REPO: Get MONEY flow: user id=%s", user_id)

        return [
            {
                "account_name": row.account_name,
                "transaction_type": row.transaction_type,
                "total_this_month": float(row.total_this_month or 0),
                "transactions_count": row.transactions_count,
            }
            for row in result
        ]
    
    def total_all(self,user_id:int,month: str = None):
        month_start = (
            cast(month + "-01", Date)
            if month
            else func.date_trunc("month", func.current_date())
        )

        month_end = month_start + cast("1 month", Interval)
        stmt=(
            select(
                Transaction.transaction_type,
                func.sum(Transaction.amount).label("total_this_month"),
                func.count(Transaction.id).label("transactions_count"),)
            .outerjoin(
                Account, Account.id == Transaction.account_id)
            .where(
                Account.user_id == user_id,
                Transaction.created_at >= month_start,
                Transaction.created_at < month_end,
                )
            .group_by(
                Transaction.transaction_type,
                )        
        )
        result = self.db.execute(stmt).all()
        return [
            {
                "transaction_type": row.transaction_type,
                "total_this_month": float(row.total_this_month or 0),
                "transactions_count": row.transactions_count,
            }
            for row in result
        ]
    def categories_summary(self,user_id:int,month: str = None):
        month_start = (
            cast(month + "-01", Date)
            if month
            else func.date_trunc("month", func.current_date())
        )

        month_end = month_start + cast("1 month", Interval)
        stmt=(
            select(
                Category.category_name,
                Category.category_type,
                func.sum(Transaction.amount).label("total_this_month"),
                func.count(Transaction.id).label("transactions_count"),
            )
            .outerjoin(
                Transaction, Transaction.category_id==Category.id
            )
            .where(
                Category.user_id==user_id,
                Transaction.created_at >= month_start,
                Transaction.created_at < month_end,
            )
            .group_by(
                Category.category_type,
                Category.category_name
            )
        )
        result = self.db.execute(stmt).all()
        return [
            {
                "category_name": row.category_name,
                "category_type": row.category_type,
                "total_this_month": float(row.total_this_month or 0),
                "transactions_count": row.transactions_count,
            }
            for row in result
        ]
    def budget_spending(self,user_id:int,month: str = None):
        month_start = (
            cast(month + "-01", Date)
            if month
            else func.date_trunc("month", func.current_date())
        )

        month_end = month_start + cast("1 month", Interval)
        stmt=(
            select(
                Category.category_name,
                Category.category_type,
                func.coalesce(Budget.amount, 0).label("limit_expense"),
                func.coalesce(func.sum(Transaction.amount), 0).label("total_this_month"),
                func.round(
                    Budget.amount - func.sum(Transaction.amount), 2
                ).label("budget_left"),
                func.count(Transaction.id).label("transactions_count"),
                func.coalesce(
                    func.round(
                        func.sum(Transaction.amount)
                        / func.nullif(Budget.amount, 0) * 100,
                        2,
                    ),
                    0,
                ).label("budget_used_percentage"),
            )
            .outerjoin(
                Transaction, Transaction.category_id==Category.id
            )
            .outerjoin(
                Budget, Budget.category_id==Category.id
            )
            .where(
                Category.user_id==user_id,
                Category.category_type=="expense",
                Transaction.created_at >= month_start,
                Transaction.created_at < month_end,
            )
            .group_by(
                Category.category_type,
                Category.category_name,
                Budget.amount
            )
        )
        result = self.db.execute(stmt).all()
        return [
            {
                "category_name": row.category_name,
                "category_type": row.category_type,
                "limit_expense": float(row.limit_expense),
                "total_this_month": float(row.total_this_month),
                "budget_left": float(row.budget_left or 0),
                "transactions_count": row.transactions_count,
                "budget_used_percentage": float(row.budget_used_percentage),
            }
            for row in result
        ]

    def account_status(self,user_id:int):
        stmt=(
            select(
                Account.account_name,
                Account.initial_balance,
                func.count(Transaction.id).label("transactions_count"),
                func.sum(Transaction.amount).filter(
                    Transaction.transaction_type=="income"
                ).label("income_sum"),
                func.sum(Transaction.amount).filter(
                    Transaction.transaction_type=="expense"
                ).label("expense_sum"),
                (Account.initial_balance + func.sum(
                    case(
                        (Transaction.transaction_type=="income", Transaction.amount),
                        (Transaction.transaction_type=="expense", -Transaction.amount),
                        else_=0
                        )
                    )
                ).label("remaining_balance")
            )
            .outerjoin(
                Transaction, Transaction.account_id==Account.id
            )
            .where(
                Account.user_id==user_id,
            )
            .group_by(
                Account.account_name,
                Account.initial_balance
            )
        )
        result = self.db.execute(stmt).all()
        return [
            {
                "account_name": row.account_name,
                "initial_balance": float(row.initial_balance or 0),
                "transactions_count": row.transactions_count,
                "income_sum": float(row.income_sum or 0),
                "expense_sum": float(row.expense_sum or 0),
                "remaining_balance": float(row.remaining_balance or 0),
            }
            for row in result
        ]