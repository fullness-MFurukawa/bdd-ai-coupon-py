import datetime
from dataclasses import dataclass


@dataclass(frozen=True)
class ExpirationDate:
    """有効期限

    当日まで有効。
    """

    date: datetime.date  # 有効期限の日付

    def is_valid_on(self, target_date: datetime.date) -> bool:
        """指定した日が有効期限内か

        Args:
            target_date: 判定する日付

        Returns:
            判定する日付が有効期限の日付以前であれば True
        """
        return target_date <= self.date
