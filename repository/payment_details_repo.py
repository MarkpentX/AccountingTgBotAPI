from sqlalchemy import delete, select, distinct, func

from database.models import UserModel, PaymentDetailsModel
from schemas import CreatePaymentDetailsReq
from .base_repo import BaseRepo

class PaymentDetailsRepo(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def create_payment_details(self, req: CreatePaymentDetailsReq, owner: UserModel):
        payment = PaymentDetailsModel(
            recipient=req.recipient,
            iban=req.iban,
            bic=req.bic,
            address=req.address,
            bank=req.bank,
            bank_address=req.bank_address,
            type_of_ref=req.type_of_ref.value,
            owner=owner
        )
        self._db_session.add(payment)
        await self._db_session.commit()
        await self._db_session.refresh(payment)
        return payment

    async def delete_by_id_and_owner(self, payment_id: int, owner_id: int) -> bool:
        stmt = delete(PaymentDetailsModel).where(
            PaymentDetailsModel.id == payment_id,
            PaymentDetailsModel.owner_id == owner_id
        )

        result = await self._db_session.execute(stmt)
        await self._db_session.commit()

        return result.rowcount > 0

    async def get_available_countries(self):
        stmt = select(
            distinct(func.upper(func.substr(PaymentDetailsModel.iban, 1, 2)))
        ).order_by(
            func.upper(func.substr(PaymentDetailsModel.iban, 1, 2))
        )

        result = await self._db_session.execute(stmt)
        countries = [row[0] for row in result.all() if row[0]]  # убираем возможные None
        return countries

    async def get_by_country(self, country_code: str):
        stmt = select(PaymentDetailsModel).where(
            func.upper(func.substr(PaymentDetailsModel.iban, 1, 2)) == country_code.upper()
        ).order_by(PaymentDetailsModel.id)

        result = await self._db_session.execute(stmt)
        return result.scalars().all()

    async def get_by_id(self, payment_id: int):
        stmt = select(PaymentDetailsModel).where(PaymentDetailsModel.id == payment_id)
        result = await self._db_session.execute(stmt)
        return result.scalar_one_or_none()