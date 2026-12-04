from coupon.domain.model.membership_rank import MembershipRank
from coupon.domain.model.money import Money


class Cart:
    """買い物かご"""

    def __init__(self, total_amount: Money, membership_rank: MembershipRank) -> None:
        """買い物かごを生成する。

        Args:
            total_amount: 購入金額
            membership_rank: 会員ランク
        """
        self._total_amount = total_amount  # 購入金額
        self._membership_rank = membership_rank  # 会員ランク

    @property
    def total_amount(self) -> Money:
        """購入金額"""
        return self._total_amount

    @property
    def membership_rank(self) -> MembershipRank:
        """会員ランク"""
        return self._membership_rank
