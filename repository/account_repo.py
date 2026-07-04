from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from database.models import UserModel, AccountModel
from .base_repo import BaseRepo

class AccountRepository(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def create_account(self, accounts: dict[str, float], is_start_of_day: bool, created_at: datetime, user: UserModel):
        accounts = AccountModel(
            accounts=accounts,
            created_at=created_at,
            is_start_of_day=is_start_of_day,
            owner=user
        )
        self._db_session.add(
            accounts
        )
        await self._db_session.commit()
        return accounts

    async def day_start(self, account: AccountModel):
        account.is_start_of_day = True
        await self._db_session.commit()
        return True

    async def edit_last_account(self, account: AccountModel, updates: dict[str, float]):
        account.accounts = {
            **account.accounts,
            **updates,
        }

        await self._db_session.commit()
        return account

    async def get_accounts_by_period(
            self,
            owner: UserModel,
            start_date: datetime,
            end_date: datetime
    ):
        stmt = (
            select(AccountModel)
            .where(
                AccountModel.owner_id == owner.telegram_id,
                AccountModel.created_at >= start_date,
                AccountModel.created_at < end_date
            )
            .order_by(AccountModel.created_at.asc())  # сортируем по времени создания
            .options(selectinload(AccountModel.owner))
        )

        result = await self._db_session.execute(stmt)
        return result.scalars().all()