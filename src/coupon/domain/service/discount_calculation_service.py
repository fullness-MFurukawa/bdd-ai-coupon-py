from datetime import datetime

from coupon.domain.model.cart import Cart
from coupon.domain.model.coupon import Coupon
from coupon.domain.model.coupon_application_result import CouponApplicationResult
from coupon.domain.model.money import Money
from coupon.domain.model.point_rate import PointRate
from coupon.domain.model.point_usage_result import PointUsageResult
from coupon.domain.model.points import Points


class DiscountCalculationService:
    """割引計算"""

    def apply(self, coupon: Coupon, cart: Cart, now: datetime) -> CouponApplicationResult:
        """クーポンを適用する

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
                "このクーポンは有効期限が切れています", cart.payment_amount
            )
        if not coupon.is_satisfied_by(cart.total_amount):
            minimum = coupon.minimum_purchase_amount.amount
            return CouponApplicationResult.failure(
                f"{minimum:,} 円以上のお買い上げでご利用いただけます", cart.payment_amount
            )
        discount_amount, maximum_discount_applied = self.calculate_discount(coupon, cart)
        point_usage_cancelled = cart.is_using_points()
        cart.apply_coupon(coupon, discount_amount)
        return CouponApplicationResult.success(
            discount_amount,
            cart.payment_amount,
            cart.membership_rank.discount_rate,
            maximum_discount_applied,
            point_usage_cancelled,
        )

    def calculate_discount(self, coupon: Coupon, cart: Cart) -> tuple[Money, bool]:
        """割引額を計算する

        Args:
            coupon: 適用するクーポン
            cart: 買い物かご

        Returns:
            割引額と、割引上限が適用されたかの組
        """
        # 「割引額の端数は切り捨てる」を割引率の適用に対して行うため、切り捨ててから上限と比較する
        discount_amount = cart.membership_rank.discount_rate.apply_to(cart.total_amount)
        if coupon.maximum_discount_amount.is_less_than(discount_amount):
            return coupon.maximum_discount_amount, True
        return discount_amount, False

    def can_apply(self, coupon: Coupon, cart: Cart, now: datetime) -> bool:
        """クーポンが使えるか

        Args:
            coupon: 判定するクーポン
            cart: 買い物かご
            now: 現在日時。有効期限の判定に用いる

        Returns:
            クーポンが使える場合は True
        """
        return coupon.is_valid_on(now) and coupon.is_satisfied_by(cart.total_amount)

    def cancel(self, cart: Cart) -> None:
        """クーポンを解除する

        Args:
            cart: 買い物かご
        """
        cart.cancel_coupon()

    def use_points(self, cart: Cart, points: Points, point_rate: PointRate) -> PointUsageResult:
        """ポイントを利用する

        Args:
            cart: 買い物かご
            points: 利用するポイント数
            point_rate: ポイントの換算率

        Returns:
            ポイントの利用結果
        """
        if cart.is_coupon_applied():
            return PointUsageResult.failure("クーポンとポイントは併用できません")
        cart.use_points(points, point_rate.to_money(points))
        return PointUsageResult.success()
