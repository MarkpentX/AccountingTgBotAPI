from datetime import datetime

from sqlalchemy import delete

from database.models import GroupModel, TransactionModel
from schemas import CreateTransactionRequest
from .base_repo import BaseRepo

class TransactionRepository(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def create_transaction(
        self,
        created_at: datetime,
        amount_in_usdt: float,
        amount_in_currency: float,
        currency_name: str,
        is_issued: bool,
        is_minus: bool,
        group: GroupModel
    ) -> TransactionModel:

        transaction = TransactionModel(
            created_at=created_at,
            amount_in_usdt=amount_in_usdt,
            amount_in_currency=amount_in_currency,
            currency_name=currency_name,
            is_issued=is_issued,
            is_minus=is_minus,
            group=group
        )

        self._db_session.add(transaction)

        await self._db_session.commit()
        await self._db_session.refresh(transaction)

        return transaction

    async def delete_group_transactions(self, group_id: int):
        await self._db_session.execute(
            delete(TransactionModel).where(TransactionModel.group_id == group_id)
        )
        await self._db_session.commit()
        return True

    async def delete_transaction(self, group_id: int, transaction_id: int):
        await self._db_session.execute(
            delete(TransactionModel).where(TransactionModel.group_id == group_id).where(TransactionModel.id == transaction_id)
        )
        await self._db_session.commit()
        return True
