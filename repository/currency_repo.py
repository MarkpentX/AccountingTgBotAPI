from typing import Optional

from sqlalchemy import delete, select

from database.models import CurrencyModel, GroupModel
from schemas import CreateCurrencyRequest, currency_req
from .base_repo import BaseRepo

class CurrencyRepository(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def create_currency(self, name: str, commission: float, to_usdt: Optional[float], group: GroupModel):
        existing_currency = await self._db_session.scalar(
            select(CurrencyModel).where(
                CurrencyModel.group_id == group.group_id,
                CurrencyModel.name == name
            )
        )

        if existing_currency:
            existing_currency.commission = commission

            if to_usdt is not None:
                existing_currency.to_usdt = to_usdt

            await self._db_session.commit()
            await self._db_session.refresh(existing_currency)

            return existing_currency

        currency = CurrencyModel(
            name=name,
            commission=commission,
            to_usdt=to_usdt,
            group=group,
        )

        self._db_session.add(currency)

        await self._db_session.commit()
        await self._db_session.refresh(currency)

        return currency

    async def delete_currency(self, group_id: int, currency_id: int):
        await self._db_session.execute(
            delete(CurrencyModel).where(CurrencyModel.group_id == group_id).where(CurrencyModel.id == currency_id)
        )
        await self._db_session.commit()
        return True
