from sqlalchemy import delete

from database.models import CheckModel, GroupModel
from schemas import CreateCheckReq
from .base_repo import BaseRepo

class CheckRepository(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def create_check(self, req: CreateCheckReq, group: GroupModel):
        check = CheckModel(
            name=req.name,
            amount=req.amount,
            created_at=req.created_at,
            currency=req.currency,
            data=req.data,
            ref=req.ref,
            recipient=req.recipient,
            iban=req.iban,
            type=req.type,
        )
        check.group = group

        self._db_session.add(check)

        await self._db_session.commit()
        await self._db_session.refresh(check)
        return check

    async def edit_check_type(self, check_id: int, type: str):
        check = await self._db_session.get(
            CheckModel,
            check_id
        )
        check.type = type

        await self._db_session.commit()
        await self._db_session.refresh(check)

        return check

    async def delete_check(self, check_id: int):
        check = await self._db_session.get(CheckModel, check_id)
        await self._db_session.delete(check)
        await self._db_session.commit()
        return True

    async def delete_all_checks(self, group_id: int):
        await self._db_session.execute(
            delete(CheckModel).where(CheckModel.group_id == group_id)
        )
        await self._db_session.commit()
        return True

    async def edit_check_ref(self, check_id: int, ref: str):
        check = await self._db_session.get(CheckModel, check_id)
        if not check:
            raise ValueError("Check not found")

        check.ref = ref
        await self._db_session.commit()
        await self._db_session.refresh(check)
        return check