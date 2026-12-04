import datetime
from dataclasses import dataclass


@dataclass(frozen=True)
class ExpirationDate:
    """有効期限

    当日まで有効。
    """

    date: datetime.date  # 有効期限の日付
