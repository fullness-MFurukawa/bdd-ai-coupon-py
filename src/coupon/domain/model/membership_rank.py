from enum import Enum

from coupon.domain.error.domain_error import DomainError


class MembershipRank(Enum):
    """会員ランク"""

    GENERAL = "一般"
    GOLD = "ゴールド"
    PLATINUM = "プラチナ"

    @classmethod
    def of(cls, display_name: str) -> "MembershipRank":
        """会員ランクの名称から会員ランクを得る。

        Args:
            display_name: 会員ランクの名称（一般・ゴールド・プラチナ）

        Returns:
            名称に対応する会員ランク
        """
        try:
            return cls(display_name)
        except ValueError as e:
            raise DomainError(f"該当する会員ランクがありません: {display_name}") from e

    @property
    def display_name(self) -> str:
        """会員ランクの名称"""
        return self.value
