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
        # 有効期限と最低購入金額の両方を満たさない場合は、有効期限切れを優先して伝える
        if not coupon.is_valid_on(now):
            return CouponApplicationResult.failure(
                "このクーポンは有効期限が切れています", cart.total_amount
            )
        if not coupon.is_satisfied_by(cart.total_amount):
            minimum = coupon.minimum_purchase_amount.amount
            return CouponApplicationResult.failure(
                f"{minimum:,} 円以上のお買い上げでご利用いただけます", cart.total_amount
            )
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
        return coupon.is_valid_on(now) and coupon.is_satisfied_by(cart.total_amount)
