from dataclasses import dataclass

from coupon.domain.error.domain_error import DomainError
from coupon.domain.model.money import Money


@dataclass(frozen=True)
class DiscountRate:
    """割引率"""

    percent: int  # 割引率の値（パーセント）

    def __post_init__(self) -> None:
        if not 0 <= self.percent <= 100:
            raise DomainError(f"割引率は 0 から 100 の範囲で指定してください: {self.percent}")

    def apply_to(self, amount: Money) -> Money:
        """割引率を適用する

        Args:
            amount: 割引率を掛ける金額

        Returns:
            金額に割引率を掛けて、1 円未満を切り捨てた金額
        """
        return Money(amount.amount * self.percent // 100)
