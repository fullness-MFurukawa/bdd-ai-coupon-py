from datetime import datetime

from coupon.domain.model.coupon_code import CouponCode
from coupon.domain.model.expiration_date import ExpirationDate
from coupon.domain.model.money import Money


class Coupon:
    """クーポン

    識別子は券種コード。同一性は券種コードで判定する。
    """

    def __init__(
        self,
        coupon_code: CouponCode,
        minimum_purchase_amount: Money,
        maximum_discount_amount: Money,
        expiration_date: ExpirationDate,
    ) -> None:
        """クーポンを生成する。

        Args:
            coupon_code: 券種コード
            minimum_purchase_amount: 最低購入金額
            maximum_discount_amount: 割引上限額
            expiration_date: 有効期限
        """
        self._coupon_code = coupon_code  # 券種コード
        self._minimum_purchase_amount = minimum_purchase_amount  # 最低購入金額
        self._maximum_discount_amount = maximum_discount_amount  # 割引上限額
        self._expiration_date = expiration_date  # 有効期限

    @property
    def coupon_code(self) -> CouponCode:
        """券種コード"""
        return self._coupon_code

    @property
    def minimum_purchase_amount(self) -> Money:
        """最低購入金額"""
        return self._minimum_purchase_amount

    @property
    def maximum_discount_amount(self) -> Money:
        """割引上限額"""
        return self._maximum_discount_amount

    @property
    def expiration_date(self) -> ExpirationDate:
        """有効期限"""
        return self._expiration_date

    def is_satisfied_by(self, total_amount: Money) -> bool:
        """最低購入金額を満たすか

        Args:
            total_amount: 購入金額

        Returns:
            購入金額が最低購入金額以上であれば True
        """
        return not total_amount.is_less_than(self._minimum_purchase_amount)

    def is_valid_on(self, now: datetime) -> bool:
        """クーポンが有効期限内か

        Args:
            now: 現在日時

        Returns:
            現在日時の日付が有効期限内であれば True
        """
        return self._expiration_date.is_valid_on(now.date())

    def __eq__(self, other: object) -> bool:
        """券種コードで、クーポンの同一性を判定する。

        Args:
            other: 比較する相手

        Returns:
            券種コードが等しいクーポンであれば True
        """
        if not isinstance(other, Coupon):
            return NotImplemented
        return self._coupon_code == other._coupon_code

    def __hash__(self) -> int:
        """券種コードから、クーポンのハッシュ値を求める。

        Returns:
            券種コードに基づくハッシュ値
        """
        return hash(self._coupon_code)
