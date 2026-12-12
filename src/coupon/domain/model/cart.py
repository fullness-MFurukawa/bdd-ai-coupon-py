from coupon.domain.error.domain_error import DomainError
from coupon.domain.model.coupon import Coupon
from coupon.domain.model.membership_rank import MembershipRank
from coupon.domain.model.money import Money
from coupon.domain.model.points import Points


class Cart:
    """買い物かご

    クーポンの適用とポイントの利用状態を持つ。生成した時点では、クーポンを適用せず、
    ポイントを利用していない。
    """

    def __init__(self, total_amount: Money, membership_rank: MembershipRank) -> None:
        """買い物かごを生成する。

        Args:
            total_amount: 購入金額
            membership_rank: 会員ランク
        """
        self._total_amount = total_amount  # 購入金額
        self._membership_rank = membership_rank  # 会員ランク
        self._applied_coupon: Coupon | None = None  # 適用中のクーポン
        self._discount_amount = Money(0)  # 割引額
        self._used_points = Points(0)  # 利用ポイント
        self._point_discount_amount = Money(0)  # ポイントによる値引き額

    @property
    def total_amount(self) -> Money:
        """購入金額"""
        return self._total_amount

    @property
    def membership_rank(self) -> MembershipRank:
        """会員ランク"""
        return self._membership_rank

    @property
    def applied_coupon(self) -> Coupon | None:
        """適用中のクーポン"""
        return self._applied_coupon

    @property
    def discount_amount(self) -> Money:
        """割引額"""
        return self._discount_amount

    @property
    def used_points(self) -> Points:
        """利用ポイント"""
        return self._used_points

    @property
    def point_discount_amount(self) -> Money:
        """ポイントによる値引き額"""
        return self._point_discount_amount

    @property
    def payment_amount(self) -> Money:
        """支払金額"""
        return self._total_amount.subtract(self._discount_amount).subtract(
            self._point_discount_amount
        )

    def is_coupon_applied(self) -> bool:
        """クーポンを適用中か

        Returns:
            クーポンを適用していれば True
        """
        return self._applied_coupon is not None

    def is_using_points(self) -> bool:
        """ポイントを利用中か

        Returns:
            利用ポイントが 1 ポイント以上であれば True
        """
        return self._used_points.value > 0

    def apply_coupon(self, coupon: Coupon, discount_amount: Money) -> None:
        """クーポンを適用する

        Args:
            coupon: 適用するクーポン
            discount_amount: 割引額
        """
        # クーポンとポイントは併用できないため、ポイントの利用を解除する
        self._applied_coupon = coupon
        self._discount_amount = discount_amount
        self._used_points = Points(0)
        self._point_discount_amount = Money(0)

    def cancel_coupon(self) -> None:
        """クーポンを解除する"""
        if self._applied_coupon is None:
            raise DomainError("クーポンを適用していない買い物かごでは、クーポンを解除できません")
        self._applied_coupon = None
        self._discount_amount = Money(0)

    def use_points(self, points: Points, point_discount_amount: Money) -> None:
        """ポイントを利用する

        Args:
            points: 利用するポイント数
            point_discount_amount: ポイントによる値引き額
        """
        # 併用できるかの判断はドメインサービスが行う。ここでは、ドメインサービスを通さずに
        # 呼び出された場合でも、クーポンとポイントが併用された状態にならないようにする
        if self._applied_coupon is not None:
            raise DomainError("クーポンを適用中の買い物かごでは、ポイントを利用できません")
        if self._total_amount.is_less_than(point_discount_amount):
            raise DomainError(
                "ポイントによる値引き額が購入金額を超えています: "
                f"値引き額 {point_discount_amount.amount} 円、"
                f"購入金額 {self._total_amount.amount} 円"
            )
        self._used_points = points
        self._point_discount_amount = point_discount_amount
