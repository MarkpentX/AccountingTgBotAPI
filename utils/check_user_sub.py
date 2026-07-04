from datetime import datetime, timezone
from database.models import UserModel

async def check_user_sub(user_id: int, user: UserModel) -> bool:
    end_date = user.sub_end
    workers_id = []
    for worker in user.workers:
        workers_id.append(worker.telegram_id)
    if end_date.tzinfo is None:
        end_date = end_date.replace(tzinfo=timezone.utc)

    if user.telegram_id == user_id or user_id in workers_id:
        return datetime.now(timezone.utc) < end_date
    return False