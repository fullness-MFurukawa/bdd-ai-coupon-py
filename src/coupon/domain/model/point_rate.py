from dataclasses import dataclass

from coupon.domain.error.domain_error import DomainError
from coupon.domain.model.money import Money
from coupon.domain.model.points import Points


@dataclass(frozen=True)
class PointRate:
    """ポイントの換算率

    points ポイントを yen 円として換算する。
    """

    points: int  # ポイントの換算率のポイント数
    yen: int  # ポイントの換算率の金額（円単位）

    def __post_init__(self) -> None:
        if self.points < 1:
            raise DomainError(f"換算率のポイント数は 1 以上を指定してください: {self.points}")
        if self.yen < 0:
            raise DomainError(f"換算率の金額は 0 以上を指定してください: {self.yen}")

    def to_money(self, points: Points) -> Money:
        """ポイントを金額に換算する

        Args:
            points: 換算するポイント数

        Returns:
            換算した金額。1 円未満は切り捨てる
        """
        # 現在の換算率では端数は出ないが、換算率を変えた場合に備えて切り捨てを定めている
        return Money(points.value * self.yen // self.points)
