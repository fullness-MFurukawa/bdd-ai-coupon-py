from dataclasses import dataclass

from coupon.domain.error.domain_error import DomainError


@dataclass(frozen=True)
class Money:
    """金額

    負の値を許さない。
    """

    amount: int  # 金額の値（円単位）

    def __post_init__(self) -> None:
        if self.amount < 0:
            raise DomainError(f"金額に負の値は指定できません: {self.amount}")

    def is_less_than(self, other: "Money") -> bool:
        """金額が他の金額より少ないか

        Args:
            other: 比較する金額

        Returns:
            この金額が other より少なければ True
        """
        return self.amount < other.amount
