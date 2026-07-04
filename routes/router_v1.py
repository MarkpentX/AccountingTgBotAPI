from fastapi import APIRouter

from .v1 import currency_router, shift_router, transaction_router, group_router, user_router, check_router, worker_router, account_router, payment_details_router

api_v1_router = APIRouter()

api_v1_router.include_router(user_router, prefix='/user', tags=['user'])
api_v1_router.include_router(group_router, prefix='/group', tags=['group'])
api_v1_router.include_router(transaction_router, prefix='/transaction', tags=['transaction'])
api_v1_router.include_router(currency_router, prefix='/currency', tags=['currency'])
api_v1_router.include_router(shift_router, prefix='/shift', tags=['shift'])
api_v1_router.include_router(check_router, prefix='/check_router', tags=['check_router'])
api_v1_router.include_router(worker_router, prefix='/worker_router', tags=['worker_router'])
api_v1_router.include_router(account_router, prefix='/account_router', tags=['account_router'])
api_v1_router.include_router(payment_details_router, prefix='/payment_details_router', tags=['payment_details_router'])