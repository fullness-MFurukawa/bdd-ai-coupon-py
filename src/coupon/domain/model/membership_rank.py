from enum import Enum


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
        raise NotImplementedError

    @property
    def display_name(self) -> str:
        """会員ランクの名称"""
        raise NotImplementedError
