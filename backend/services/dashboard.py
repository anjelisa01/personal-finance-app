from sqlalchemy.orm import Session
from repositories.dashboard import DashboardRepo

from core.logger import logger
class DashboardService:
    def __init__(self, db: Session, user_id: int):
        self.db = db
        self.user_id = user_id
        self.repository = DashboardRepo(db)
    def read_last_10_transactions(self):
        return self.repository.get_last_10_transactions(self.user_id)
    def read_money_flow(self,month):        
        return self.repository.money_flow(self.user_id,month)
    def read_total_all(self,month):
        return self.repository.total_all(self.user_id,month)
    def read_categories_summary(self,month):
        return self.repository.categories_summary(self.user_id,month)
    def read_budget_spending(self,month):
        return self.repository.budget_spending(self.user_id,month)
    def read_account_status(self):
        return self.repository.account_status(self.user_id)





# #service for dashboard endpoint

# #import
# from sqlalchemy.orm import Session

# #utils
# from core.logger import logger
# from core.exceptions import ResourceExistedError,ResourceNotFoundError

# #i need, table transaction, user, and account
# from models.user import User
# from models.transaction import Transaction
# from models.account import Account

# #i need read_all transactions, and read_all accounts
# from service.account_service import AccountService
# from service.transaction_service import TransactionService

# #schema i need is a response schema:
# from schemas.dashboard import DashboardSummary

# from fastapi import Depends
# from dependencies.services import get_account_service

# from repositories.dashboard import DashboardRepository


# class DashboardService:
#     def __init__(self, db: Session, user_id: int):
#         self.db = db
#         self.user_id = user_id
#         self.repository = DashboardRepository(db)

#     def get_summary(self, service: AccountService = Depends(get_account_service)):
#         '''
#         i want to view:
#         sum of each transactions by all accounts.

#         so:
#         user id
#         every accounts belong to user id
#         sum of expenses and incomes of each account
#         '''

#         #first, return list of accounts
#         service.read_all()
