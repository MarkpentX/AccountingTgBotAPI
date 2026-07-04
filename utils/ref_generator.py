import random
from datetime import datetime

from schemas import RefType


def get_prefix_from_recipient(recipient: str) -> str:
    """Извлекает первые 3 буквы из recipient"""
    if not recipient:
        return "ABC"
    # Оставляем только буквы и берём первые 3
    letters = ''.join(filter(str.isalpha, recipient))
    prefix = letters[:3].upper()
    return prefix if len(prefix) == 3 else prefix.ljust(3, 'X')  # если меньше 3 — дополняем X


def generate_ref(
    ref_type: RefType,
    recipient: str,      # теперь передаём recipient
    team: str,
    payment_id: int
) -> str:
    today = datetime.now()
    rand4 = f"{random.randint(1000, 9999)}"
    rand3 = f"{random.randint(100, 999)}"
    rand7 = f"{random.randint(1000000, 9999999)}"
    date_str = today.strftime("%d%m%Y")

    prefix = get_prefix_from_recipient(recipient)

    match ref_type:
        case RefType.PRIVATE_TRANSFER:
            return "Private transfer"
        case RefType.PREFIX_NUM_TEAM:
            # (3 бук)7цифр(команда) → ABC1234567TEAM
            return f"{prefix}{rand7}{team.upper()}"

        case RefType.PREFIX_TEAM_NUM:
            # (3 бук)(команда)7цифр → ABCTEAM1234567
            return f"{prefix}{team.upper()}{rand7}"

        case RefType.INV_NUM_TEAM_NUM:
            # inv-(4цифр)(команда)(3цифри) → inv-1243team123
            return f"inv-{rand4}{team.lower()}{rand3}"

        case RefType.INV_LONG:
            # inv-(4цифр)(команда)(3цифри)(3 букви) → inv-1243team123ABC
            return f"inv-{rand4}{team.lower()}{rand3}{prefix.lower()}"

        case RefType.INV_PREFIX_NUM_TEAM:
            # Inv-(3 букви)7цифр(команда) → Inv-ABC1234567TEAM
            return f"Inv-{prefix}{rand7}{team.upper()}"

        case RefType.INV_NUM_TEAM:
            # Inv-7цифр(команда) → Inv-1234567TEAM
            return f"Inv-{rand7}{team.upper()}"

        case RefType.INV_DATE:
            # Inv-(дата)(номер) → Inv-30062026-01
            seq = f"{payment_id % 100:02d}"
            return f"Inv-{date_str}-{seq}"

        case _:
            return f"REF-{payment_id}"