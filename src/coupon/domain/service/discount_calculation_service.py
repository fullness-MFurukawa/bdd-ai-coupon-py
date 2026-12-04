from datetime import datetime

from coupon.domain.model.cart import Cart
from coupon.domain.model.coupon import Coupon
from coupon.domain.model.coupon_application_result import CouponApplicationResult


class DiscountCalculationService:
    """割引計算"""

    def apply(self, coupon: Coupon, cart: Cart, now: datetime) -> CouponApplicationResult:
        """クーポンを適用する。

        Args:
            coupon: 適用するクーポン
            cart: 買い物かご
            now: 現在日時。有効期限の判定に用いる

        Returns:
            適用結果
        """
        raise NotImplementedError

    def can_apply(self, coupon: Coupon, cart: Cart, now: datetime) -> bool:
        """クーポンが使えるか。

        Args:
            coupon: 判定するクーポン
            cart: 買い物かご
            now: 現在日時。有効期限の判定に用いる

        Returns:
            クーポンが使える場合は True
        """
        raise NotImplementedError
