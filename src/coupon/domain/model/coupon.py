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

    def __eq__(self, other: object) -> bool:
        """券種コードで、クーポンの同一性を判定する。

        Args:
            other: 比較する相手

        Returns:
            券種コードが等しいクーポンであれば True
        """
        raise NotImplementedError

    def __hash__(self) -> int:
        """券種コードから、クーポンのハッシュ値を求める。

        Returns:
            券種コードに基づくハッシュ値
        """
        raise NotImplementedError
