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