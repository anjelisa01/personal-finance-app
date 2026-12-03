from fastapi import APIRouter,Depends

from services.dashboard import DashboardService
from dependencies.services import get_dashboard_service

router=APIRouter(tags=["dashboard"])

#RESOURCE:TRANSACTIONS
#Last 10 transactions of a user,
@router.get("/latest")#,response_model=list[AccountResponse])   
def get_10_last_transactions(
    service:DashboardService=Depends(get_dashboard_service)):
    return service.read_last_10_transactions()

from typing import Optional
from fastapi import Query

#RESOURCE:TRANSACTIONS
# Money flow at a glance.
@router.get("/flow")#,response_model=list[AccountResponse])   
def get_money_flow(
    month: Optional[str] = Query(
        None,
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$"
    ),
    service:DashboardService=Depends(get_dashboard_service)):
    return service.read_money_flow(month)

#RESOURCE:TRANSACTIONS
# Total (all accounts) expenses and income
@router.get("/total")#,response_model=list[AccountResponse])   
def get_total_all(
    month: Optional[str] = Query(
        None,
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$"
    ),
    service:DashboardService=Depends(get_dashboard_service)):
    return service.read_total_all(month)

#RESOURCE:CATEGORIES
# Transactions sum and count by categories
@router.get("/categories")#,response_model=list[AccountResponse])   
def get_categories_summary(
    month: Optional[str] = Query(
        None,
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$"
    ),
    service:DashboardService=Depends(get_dashboard_service)):
    return service.read_categories_summary(month)

#RESOURCE: BUDGET
# EXPENSE category: Budget spending tracking
@router.get("/budget_spending")#,response_model=list[AccountResponse])   
def get_budget_spending(
    month: Optional[str] = Query(
        None,
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$"
    ),
    service:DashboardService=Depends(get_dashboard_service)):
    return service.read_budget_spending(month)


# RESOURCE:ACCOUNTS
@router.get("/account_status")#,response_model=list[AccountResponse])   
def get_account_status(
    service:DashboardService=Depends(get_dashboard_service)):
    return service.read_account_status()








# #import
# from fastapi import APIRouter,Depends
# #schema and service and its dependency
# from services.account import AccountService
# from services.transaction import TransactionService
# from dependencies.services import get_account_service
# from dependencies.services import get_transaction_service

# from datetime import datetime, timedelta, timezone
# from typing import Literal

# router=APIRouter(tags=["dashboard"])

# '''
# i want to show every summary of interconnected resources

# 1. categories with its budget
# 2. recent transactions
# 3. account status:
#     total balance
    

# '''



# #maybe make period for this month, not last 30 days
# PERIODS = {
#     "30d": timedelta(days=30),
#     "90d": timedelta(days=90),
#     "6m": timedelta(days=180),
#     "1y": timedelta(days=365),
#     "all": None,
# }

# def calculate_total(transactions, period=None):
#     now = datetime.now(timezone.utc)

#     if period is None:
#         filtered = transactions
#     else:
#         start_date = now - period

#         filtered = [
#             t for t in transactions
#             if start_date <= t.created_at <= now
#         ]
#     sum_expe=sum(
#         t.amount for t in filtered
#         if t.transaction_type == "expense"
#     )
#     sum_inco=sum(
#         t.amount for t in filtered
#         if t.transaction_type == "income"
#     )
#     return sum_expe,sum_inco


# @router.get("/",)
# def get_summary(
#     accounts_serv:AccountService=Depends(get_account_service),
#     transactions_serv:TransactionService=Depends(get_transaction_service),
#     period: Literal["30d", "90d", "6m", "1y", "all"] = "all"

# ):
#     accounts=accounts_serv.read_all()
#     results={'period':period,
#              'accounts':[]}

#     duration = PERIODS[period]

#     for acc in accounts:
#         transactions=transactions_serv.read_all(acc.id)
#         total_expenses,total_incomes = calculate_total(transactions,duration)
    
#         summary={
#             "account_id": acc.id,
#             "total_expense":total_expenses,
#             "total_income":total_incomes,
#             # "account_balance":acc.current_balance,
#             "last_transactions":transactions[:5]
#         }
#         results["accounts"].append(summary)
#     return results     