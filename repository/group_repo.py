from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.util import await_only

from database.models import GroupModel, UserModel
from .base_repo import BaseRepo

class GroupRepository(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def get_group_by_id(
        self,
        group_id: int
    ) -> GroupModel | None:

        stmt = (
            select(GroupModel)
            .options(
                selectinload(GroupModel.transactions),
                selectinload(GroupModel.currencies),
                selectinload(GroupModel.checks),
                selectinload(GroupModel.owner).selectinload(UserModel.workers)
            )
            .where(GroupModel.group_id == group_id)
        )

        result = await self._db_session.execute(stmt)

        return result.scalar_one_or_none()


    async def get_or_create_group(
        self,
        group_id: int,
        name: str,
        language: str,
        user: UserModel
    ) -> GroupModel:

        group = GroupModel(
            group_id=group_id,
            name=name,
            language=language,
            owner=user
        )

        self._db_session.add(group)

        await self._db_session.commit()
        await self._db_session.refresh(group)

        return group